"""Boundary tests for recorded-result arithmetic, not language grading."""

import copy
import datetime as dt
import importlib.util
import io
import json
import pathlib
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch


ROOT = pathlib.Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("check_testdaf_results", ROOT / "scripts/check_testdaf_results.py")
checker = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(checker)
AS_OF = dt.date(2026, 10, 12)


def regular(results=None, *, format="digital", kind="tdn"):
    return {"format": format, "evidence": "official_certificate", "score_kind": kind,
            "results": [4, 4, 4, 4] if results is None else results,
            "provenance": {"record_kind": "single_sitting", "source": "synthetic-certificate.pdf",
                           "sitting_date": "2026-09-01"}}


def combined(first="2026-01-31", last="2026-07-31"):
    data = regular()
    data["provenance"] = {
        "record_kind": "combined_digital", "source": "synthetic-issued-combined.pdf",
        "sittings": [{"date": first, "format": "digital", "participant_ref": "same-alias",
                      "source": "synthetic-source-A.pdf"},
                     {"date": last, "format": "digital", "participant_ref": "same-alias",
                      "source": "synthetic-source-B.pdf"}],
        "section_sitting_dates": {"reading": first, "listening": first, "writing": last, "speaking": last}}
    return data


class TestDaFResultTests(unittest.TestCase):
    def check(self, data):
        return checker.check_results(data, as_of=AS_OF)

    def test_default_four_by_four_and_higher(self):
        for values in ([4, 4, 4, 4], [5, 5, 5, 5], [4, 5, 4, 5]):
            with self.subTest(values=values):
                result = self.check(regular(values))
                self.assertTrue(result["target_met"])
                self.assertTrue(result["default_4x4_met"])
                self.assertFalse(result["provenance"]["authenticated"])
                self.assertEqual(result["provenance"]["institution_acceptance"], "not_checked")
                self.assertNotIn("readiness", result)
                self.assertNotIn("admission", result)

    def test_high_sections_do_not_compensate_for_each_lower_section(self):
        for index in range(4):
            values = [5] * 4
            values[index] = 3
            result = self.check(regular(values))
            self.assertFalse(result["target_met"])
            self.assertEqual(result["sections"][checker.SECTIONS[index]]["ordinal_gap"], 1)

    def test_all_digital_published_band_boundaries(self):
        for points, tdn in ((0, "<3"), (4, "<3"), (5, 3), (9, 3), (10, 4), (15, 4), (16, 5), (20, 5)):
            for section in checker.SECTIONS:
                with self.subTest(points=points, section=section):
                    values = {s: 20 for s in checker.SECTIONS}
                    values[section] = points
                    result = self.check(regular(values, kind="transformed"))
                    self.assertEqual(result["sections"][section]["tdn"], tdn)
                    self.assertEqual(result["target_met"], points >= 10)

    def test_official_below_three_is_categorical_not_numeric_two(self):
        for format in ("paper", "digital"):
            result = self.check(regular(["<3", 5, 5, 5], format=format))
            self.assertFalse(result["target_met"])
            self.assertEqual(result["sections"]["reading"]["tdn"], "<3")
            self.assertIsNone(result["sections"]["reading"]["ordinal_gap"])
        for number in (0, 1, 2):
            with self.assertRaises(ValueError):
                self.check(regular([number, 5, 5, 5]))

    def test_missing_sections_and_known_failure_remain_separate(self):
        result = self.check(regular({"reading": 5, "listening": 5, "writing": 4}))
        self.assertEqual(result["status"], "incomplete_result")
        self.assertIsNone(result["target_met"])
        self.assertIsNone(result["sections"]["speaking"]["met"])
        result = self.check(regular([5, 5, 3, None]))
        self.assertEqual(result["status"], "incomplete_result")
        self.assertFalse(result["target_met"])
        self.assertIsNone(self.check(regular({}))["target_met"])

    def test_legitimate_partial_official_is_incomplete_not_zero(self):
        data = regular([4, 4, 4, None])
        data["provenance"]["record_kind"] = "partial_official"
        result = self.check(data)
        self.assertEqual(result["status"], "incomplete_result")
        self.assertIsNone(result["target_met"])
        self.assertIsNone(result["sections"]["speaking"]["tdn"])
        data["results"][3] = 4
        with self.assertRaises(ValueError):
            self.check(data)

    def test_named_higher_targets_and_lower_explicit_targets(self):
        data = regular([4, 5, 4, 4])
        data["targets"] = [5, 4, 4, 4]
        self.assertFalse(self.check(data)["target_met"])
        data["results"][0] = 5
        self.assertTrue(self.check(data)["target_met"])
        data = regular([4, 4, 3, 3], format="paper")
        data["targets"] = [4, 4, 3, 3]
        self.assertTrue(self.check(data)["target_met"])
        self.assertFalse(self.check(data)["default_4x4_met"])

    def test_unordered_two_fives_does_not_invent_named_sections(self):
        for first in range(4):
            for second in range(first + 1, 4):
                values = [4] * 4
                values[first] = values[second] = 5
                data = regular(values)
                data["minimum_tdn5_sections"] = 2
                self.assertTrue(self.check(data)["target_met"])
        data = regular([5, 4, 4, 4])
        data["minimum_tdn5_sections"] = 2
        self.assertFalse(self.check(data)["target_met"])
        data["results"][3] = None
        self.assertIsNone(self.check(data)["additional_constraint"]["met"])
        data["minimum_tdn5_sections"] = 3
        self.assertFalse(self.check(data)["target_met"])

    def test_numeric_domains_reject_bool_float_strings_and_nonfinite(self):
        for kind, invalid in (("tdn", (True, False, 4.0, "4", 2, 6, {}, [], float("nan"))),
                              ("transformed", (True, -1, 21, 10.0, "10", 9.5, float("inf")))):
            for value in invalid:
                with self.subTest(kind=kind, value=value), self.assertRaises(ValueError):
                    self.check(regular([value, 4, 4, 4], kind=kind))

    def test_paper_raw_practice_estimates_and_format_mixing_rejected(self):
        for change in ({"format": "paper", "score_kind": "transformed"}, {"score_kind": "raw"},
                       {"evidence": "practice"}, {"evidence": "formative_estimate"}, {"format": "mixed"}):
            data = regular()
            data.update(change)
            with self.assertRaises(ValueError):
                self.check(data)

    def test_bad_shapes_enums_targets_and_unknown_fields_are_value_errors(self):
        for data in ([], None, {}, {**regular(), "raw_scores": {}}, {**regular(), "format": []},
                     {**regular(), "evidence": {}}, {**regular(), "score_kind": []},
                     {**regular(), "results": {"reading": 4, "other": 4}},
                     {**regular(), "results": [4, 4, 4]}, {**regular(), "targets": {"reading": 4}},
                     {**regular(), "targets": [4, True, 4, 4]}, {**regular(), "minimum_tdn5_sections": 5},
                     {**regular(), "minimum_tdn5_sections": True}):
            with self.subTest(data=data), self.assertRaises(ValueError):
                self.check(data)

    def test_learner_report_and_missing_provenance_are_conditional(self):
        data = regular()
        data["evidence"] = "learner_report"
        result = self.check(data)
        self.assertTrue(result["target_met"])
        self.assertEqual(result["comparison_scope"], "conditional_numeric_comparison")
        self.assertEqual(result["provenance"]["status"], "learner_report_only")
        del data["provenance"]
        self.assertEqual(self.check(data)["provenance"]["status"], "missing")

    def test_combined_artifact_records_dates_without_constructing_best_scores(self):
        data = combined("2026-01-20", "2026-04-21")
        result = self.check(data)
        self.assertTrue(result["target_met"])
        self.assertEqual(result["comparison_scope"], "conditional_numeric_comparison")
        self.assertFalse(result["provenance"]["authenticated"])
        self.assertEqual(result["provenance"]["section_sitting_dates"], data["provenance"]["section_sitting_dates"])
        self.assertEqual(result["provenance"]["six_month_span"]["eligibility"], "issuer_confirmation_required")
        self.assertNotIn("same-alias", json.dumps(result))

    def test_combined_mixed_formats_old_dates_participants_and_dates_rejected(self):
        mutations = [lambda d: d.update(format="paper"), lambda d: d.update(evidence="learner_report"),
                     lambda d: d["provenance"].update(source=""),
                     lambda d: d["provenance"]["sittings"][0].update(format="paper"),
                     lambda d: d["provenance"]["sittings"][0].update(date="2025-10-31"),
                     lambda d: d["provenance"]["sittings"][0].update(participant_ref="other"),
                     lambda d: d["provenance"]["section_sitting_dates"].update(reading="2026-02-02"),
                     lambda d: d["provenance"]["sittings"][0].update(date="2026-10-13"),
                     lambda d: d["provenance"].update(sitting_date="2026-01-31"),
                     lambda d: d["provenance"]["sittings"][0].update(results=[5, 5, 5, 5])]
        for mutate in mutations:
            data = combined()
            mutate(data)
            with self.subTest(data=data), self.assertRaises(ValueError):
                self.check(data)

    def test_public_rules_and_specimen_images_are_not_result_artifacts(self):
        sources = (
            "https://www.testdaf.de/de/teilnehmende/der-digitale-testdaf/auswertung-des-digitalen-testdaf/",
            "https://www.testdaf.de/de/teilnehmende/mein-testdaf/faq/faq-ergebnisse-und-zertifikat/",
            "https://www.testdaf.de/de/teilnehmende/mein-testdaf/faq/",
            "https://www.testdaf.de/fileadmin/testdaf/Hochschule/Kombiniertes_Zertifikat_ausgefuellt_Muster.png",
        )
        for source in sources:
            data = regular()
            data["provenance"]["source"] = source
            with self.subTest(source=source), self.assertRaises(ValueError):
                self.check(data)
        data = combined()
        data["provenance"]["sittings"][0]["source"] = sources[0]
        with self.assertRaises(ValueError):
            self.check(data)

    def test_clearly_excessive_combined_span_is_unsupported(self):
        for first, last in (("2025-11-01", "2026-10-12"), ("2026-01-31", "2026-08-31")):
            with self.subTest(first=first, last=last), self.assertRaises(ValueError):
                self.check(combined(first, last))

    def test_six_month_boundary_and_beyond_are_disclosed_not_issuer_eligibility(self):
        for last, expected in (("2026-07-30", "before_calendar_boundary"),
                               ("2026-07-31", "on_calendar_boundary"),
                               ("2026-08-01", "beyond_calendar_boundary")):
            result = self.check(combined(last=last))
            span = result["provenance"]["six_month_span"]
            self.assertEqual(span["calendar_limit"], "2026-07-31")
            self.assertEqual(span["comparison"], expected)
            self.assertEqual(span["eligibility"], "issuer_confirmation_required")
            self.assertEqual(result["provenance"]["institution_acceptance"], "not_checked")

    def test_calendar_month_end_convention_is_not_180_days(self):
        result = checker.check_results(combined("2026-05-31", "2026-11-30"), as_of=dt.date(2026, 12, 1))
        span = result["provenance"]["six_month_span"]
        self.assertEqual(span["calendar_limit"], "2026-11-30")
        self.assertEqual(span["comparison"], "on_calendar_boundary")

    def test_provenance_bad_calendar_future_or_mixed_single_fields_rejected(self):
        for field, value in (("sitting_date", "2026-02-30"), ("sitting_date", "20260901"),
                             ("sitting_date", "2026-10-13"), ("source", False), ("record_kind", []),
                             ("sittings", [])):
            data = regular()
            data["provenance"][field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                self.check(data)

    def test_stale_rules_and_as_of_domain_do_not_claim_freshness(self):
        result = checker.check_results(regular(), as_of=dt.date(2027, 1, 13))
        self.assertEqual(result["rule_freshness"], "review_due")
        self.assertEqual(result["comparison_scope"], "historical_rule_comparison_requires_refresh")
        for value in (False, "2026-10-12", dt.date(2026, 10, 11), dt.datetime(2026, 10, 12)):
            with self.assertRaises(ValueError):
                checker.check_results(regular(), as_of=value)

    def test_input_is_not_mutated(self):
        data = combined()
        before = copy.deepcopy(data)
        self.check(data)
        self.assertEqual(data, before)

    def test_cli_stdin_outputs_scoped_json(self):
        stdout, stderr = io.StringIO(), io.StringIO()
        with patch("sys.stdin", io.StringIO(json.dumps(regular()))), redirect_stdout(stdout), redirect_stderr(stderr):
            code = checker.main(["-", "--as-of", AS_OF.isoformat()])
        self.assertEqual(code, 0)
        self.assertEqual(stderr.getvalue(), "")
        self.assertTrue(json.loads(stdout.getvalue())["target_met"])

    def test_cli_bad_json_duplicate_keys_and_types_fail_without_partial_result(self):
        for text in ('{"results":', '{"format":"paper","format":"digital"}', '[]',
                     json.dumps({**regular(), "format": []})):
            stdout, stderr = io.StringIO(), io.StringIO()
            with patch("sys.stdin", io.StringIO(text)), redirect_stdout(stdout), redirect_stderr(stderr):
                code = checker.main(["-", "--as-of", AS_OF.isoformat()])
            self.assertEqual(code, 2)
            self.assertEqual(stdout.getvalue(), "")
            self.assertIn("Unsupported or malformed", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
