"""Synthetic regression cases for the read-only CSI schema-1.0 tools."""

import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import validate_improvement_report as validator
import analyze_improvement_reports as analyzer

EXAMPLES = re.findall(r"^```md\n(.*?)^```$", (ROOT / "references/improvement-report-standard.md").read_text(encoding="utf-8"), re.M | re.S)
CANDIDATE, EMPTY = EXAMPLES


def field(report, label, value, occurrence=1):
    n = 0

    def replace(match):
        nonlocal n
        n += 1
        return f"- {label}: {value}" if n == occurrence else match.group()

    updated = re.sub(rf"^- {re.escape(label)}: .+$", replace, report, flags=re.M)
    assert n >= occurrence, label
    return updated


def with_id(report, i):
    return field(report, "Report ID", f"csi-{i:032x}")


def inspect(report, filename=None, **kwargs):
    return validator.inspect_bytes(report.encode("utf-8"), filename, **kwargs)


def result(*reports):
    return analyzer.analyze([inspect(report) for report in reports])


class ValidationTests(unittest.TestCase):
    def assert_invalid(self, report, code=None):
        item = inspect(report)
        self.assertEqual(item.status, "invalid", item)
        self.assertIsNone(item.report)
        if code:
            self.assertEqual(item.issues[0].code, code)

    def test_documented_reports_and_current_version(self):
        found, empty = [inspect(report) for report in EXAMPLES]
        self.assertEqual(found.status, "accepted")
        self.assertEqual((len(found.report.findings), len(found.report.observations)), (1, 1))
        self.assertEqual(empty.status, "accepted")
        self.assertEqual(empty.report.version, "unknown")
        self.assertEqual(len(empty.report.findings), 0)
        version = (ROOT / "VERSION").read_text().strip()
        item = inspect(field(CANDIDATE, "Skill version", version))
        self.assertEqual(item.report.version, version)

    def test_parser_fields_and_categories_match_published_contract(self):
        template = (ROOT / "assets/improvement-report-template.md").read_text(encoding="utf-8")
        parts = re.split(r"^## (?:Findings|Observations)$", template, flags=re.M)
        for part, labels in zip(parts, (validator.HEADER_FIELDS, validator.FINDING_FIELDS, validator.OBSERVATION_FIELDS)):
            self.assertEqual(tuple(re.findall(r"^- ([^:]+): ", part, flags=re.M)), labels)
        taxonomy = (ROOT / "references/improvement-taxonomy.md").read_text(encoding="utf-8")
        codes = set(re.findall(r"^\| `([A-Z_]+)` \|", taxonomy, re.M)) - {"CANDIDATE", "OBSERVATION_ONLY", "EXCLUDE"}
        self.assertEqual(codes, validator.CATEGORIES)

    def test_transport_normalization_and_digest(self):
        original = inspect(CANDIDATE).report
        altered = validator.inspect_bytes(("\ufeff" + CANDIDATE.replace("\n", "\r\n") + "\r\n").encode("utf-8"))
        self.assertEqual(altered.status, "accepted")
        self.assertEqual(original.digest(), altered.report.digest())
        more_blanks = inspect(CANDIDATE.replace("\n\n", "\n\n\n")).report
        self.assertEqual(original.digest(), more_blanks.digest())

    def test_semver_and_date(self):
        for version in ("3.0.0", "2.2.0-dev.2", "1.2.3-rc.1+build.01", "unknown"):
            with self.subTest(version=version):
                self.assertEqual(inspect(field(CANDIDATE, "Skill version", version)).status, "accepted")
        for version in ("02.2.0", "1.2", "1.0.0-01", "1.0.0+", "1.0.0-", "1.0.0-dev..2"):
            with self.subTest(version=version):
                self.assert_invalid(field(CANDIDATE, "Skill version", version), "INVALID_VERSION")
        for date in ("2026-02-30", "2026-13-01", "2026-1-01", "0000-01-01"):
            self.assert_invalid(field(CANDIDATE, "Report date", date), "INVALID_DATE")
        self.assertEqual(inspect(field(CANDIDATE, "Report date", "2024-02-29")).status, "accepted")

    def test_header_validation(self):
        for label, value, code in (
            ("Schema version", "2.0", "UNSUPPORTED_SCHEMA"), ("Skill", "other", "WRONG_SKILL"),
            ("Report ID", "csi-123", "INVALID_ID"), ("Report ID", "csi-" + "A" * 32, "INVALID_ID"),
            ("Primary mode", "Tutor", "INVALID_ENUM"), ("Candidate count", "01", "INVALID_COUNT"),
            ("Observation count", "100", "INVALID_COUNT"), ("Status", "No actionable findings", "STATUS_COUNT_MISMATCH"),
        ):
            with self.subTest(label=label, value=value):
                self.assert_invalid(field(CANDIDATE, label, value), code)

    def test_candidate_and_observation_enums(self):
        for label, value in (("Category", "LEARNER_ERROR"), ("Severity", "Urgent"),
                             ("Confidence", "Medium"), ("Disposition", "EXCLUDE"),
                             ("Source status", "Verified")):
            self.assert_invalid(field(CANDIDATE, label, value), "INVALID_ENUM")
        self.assert_invalid(field(CANDIDATE, "Disposition", "CANDIDATE", occurrence=2), "INVALID_ENUM")

    def test_shape_counts_order_and_trailing_content(self):
        mutations = (
            CANDIDATE.replace("### Finding F01", "### Finding F02"),
            field(CANDIDATE, "Candidate count", "2"), field(CANDIDATE, "Observation count", "0"),
            EMPTY.replace("## Findings\n\nNone", "## Findings\n\n### Finding F01"),
            CANDIDATE.replace("- Severity: Medium\n- Confidence: Moderate", "- Confidence: Moderate\n- Severity: Medium"),
            CANDIDATE.replace("- Severity: Medium\n", ""),
            CANDIDATE.replace("- Severity: Medium\n", "- Severity: Medium\n- Severity: High\n"),
            CANDIDATE.replace("## Findings\n\n", "## Findings\n"),
            CANDIDATE + "\n## Supplement\n", "```md\n" + CANDIDATE + "```",
            CANDIDATE.replace("- Impact: ", "- Impact: \n  "),
        )
        for text in mutations:
            with self.subTest(text=text[:100]):
                self.assert_invalid(text)

    def test_invalid_encoding_size_and_controls(self):
        for data, code in ((b"\xff\xff", "INVALID_UTF8"), (b"a" * (validator.MAX_BYTES + 1), "SIZE_LIMIT"),
                           (CANDIDATE.encode() + b"\x00", "CONTROL_CHARACTER"),
                           (CANDIDATE.replace("\n", "\r").encode(), "CONTROL_CHARACTER"),
                           (field(CANDIDATE, "Title", "A\u202etitle").encode(), "CONTROL_CHARACTER"),
                           (field(CANDIDATE, "Title", "A\u2028title").encode(), "CONTROL_CHARACTER")):
            self.assertEqual(validator.inspect_bytes(data).issues[0].code, code)

    def test_markup_is_rejected_plain_colons_and_urls_allowed(self):
        for value in ("{{PLACEHOLDER}}", "{{PLACEHOLDER", "<b>test</b>", "[source](https://example.org)", "```text", "~~~", "<!-- note -->"):
            self.assert_invalid(field(CANDIDATE, "Evidence", value), "NON_PLAINTEXT")
        ok = inspect(field(CANDIDATE, "Evidence", "Public source: https://example.org/model; observed effect: omitted step."))
        self.assertEqual(ok.status, "accepted")

    def test_resources_are_lexical_only(self):
        for value in ("unknown", "VERSION", "references/old-not-present.md#original-section",
                      "references/example.md; assets/old.js"):
            self.assertEqual(inspect(field(CANDIDATE, "Affected resources", value)).status, "accepted")
        for value in ("../file.md", "references/../../file.md", "/etc/example", "C:/local/example.md",
                      "references\\example.md", "https://example.org/file", "references/%2e%2e/file",
                      ".git/config", ".env", "local-private/report.md", "references//example.md", "unknown; VERSION", "VERSION#", "VERSION;../file"):
            with self.subTest(value=value):
                self.assert_invalid(field(CANDIDATE, "Affected resources", value), "UNSAFE_RESOURCE")

    def test_checked_source_requires_date_and_locator(self):
        checked = field(CANDIDATE, "Source status", "Checked")
        self.assert_invalid(checked, "SOURCE_LOCATOR_REQUIRED")
        self.assert_invalid(field(checked, "Evidence", "Synthetic source https://example.org/model checked 2026-02-30."), "SOURCE_LOCATOR_REQUIRED")
        for text in ("Synthetic source checked 2026-11-29: https://example.org/model.",
                     "Synthetic example source TD-D-01 inspected 2026-11-29."):
            self.assertEqual(inspect(field(checked, "Evidence", text)).status, "accepted")
        self.assertEqual(inspect(field(CANDIDATE, "Source status", "Not checked")).status, "accepted")

    def test_limited_privacy_flags_hide_values(self):
        for text, code in (("Fictional contact example@example.test", "POSSIBLE_EMAIL"),
                           ("Synthetic local path C:/Users/Example/report.md", "POSSIBLE_PRIVATE_PATH"),
                           ("Synthetic local path /home/example/report.md", "POSSIBLE_PRIVATE_PATH"),
                           ("Synthetic session ID: fictitious-reference", "POSSIBLE_PERSONAL_ID"),
                           ("Synthetic password=fictional-placeholder", "POSSIBLE_SECRET"),
                           ("Synthetic URL https://example.org/?session_id=fictional", "POSSIBLE_PRIVATE_URL"),
                           ("Synthetic URL https://example.org/?%73ession_id=fictional", "POSSIBLE_PRIVATE_URL"),
                           ("Synthetic URL http://localhost/example", "POSSIBLE_PRIVATE_URL")):
            with self.subTest(code=code):
                item = inspect(field(CANDIDATE, "Evidence", text))
                self.assertEqual(item.status, "privacy_review")
                self.assertIn(code, {i.code for i in item.issues})
                self.assertIsNone(item.report)
                self.assertNotIn(text, json.dumps(item.as_dict(1)))

    def test_renamed_file_warns_or_strictly_rejects(self):
        report = inspect(CANDIDATE).report
        self.assertEqual(inspect(CANDIDATE, report.filename).warnings, ())
        renamed = inspect(CANDIDATE, "renamed.md")
        self.assertEqual(renamed.status, "accepted")
        self.assertEqual(renamed.warnings[0].code, "FILENAME_MISMATCH")
        self.assertEqual(inspect(CANDIDATE, "renamed.md", strict_filename=True).status, "invalid")

    def test_private_paths_in_errors_and_filenames_are_not_echoed(self):
        item = inspect(field(CANDIDATE, "Skill version", "fictional-secret-value"), "private-filename.md")
        rendered = json.dumps(item.as_dict(1))
        self.assertNotIn("fictional-secret-value", rendered)
        self.assertNotIn("private-filename.md", rendered)


class AnalysisTests(unittest.TestCase):
    def test_same_id_identical_content_deduplicates(self):
        data = result(CANDIDATE, CANDIDATE, CANDIDATE)
        self.assertTrue(data["ok"])
        self.assertEqual(data["summary"]["exact_duplicate_inputs"], 2)
        self.assertEqual(data["candidate_groups"][0]["distinct_content_reports"], 1)
        self.assertEqual(data["inputs"][1]["status"], "exact_duplicate")

    def test_conflicting_id_quarantines_every_variant(self):
        other = field(CANDIDATE, "Title", "Different reported concern")
        data = result(CANDIDATE, other, CANDIDATE, EMPTY)
        self.assertFalse(data["ok"])
        self.assertEqual(data["summary"]["id_conflict_inputs"], 3)
        self.assertEqual(data["summary"]["distinct_content_reports"], 1)
        self.assertEqual(data["candidate_groups"], [])
        self.assertEqual(data["id_conflicts"][0]["distinct_variants"], 2)

    def test_same_content_different_ids_is_not_recurrence(self):
        data = result(with_id(CANDIDATE, 2), with_id(CANDIDATE, 3))
        self.assertEqual(data["summary"]["distinct_accepted_ids"], 2)
        self.assertEqual(data["summary"]["distinct_content_reports"], 1)
        self.assertEqual(data["summary"]["equivalent_content_ids"], 1)
        self.assertEqual(data["candidate_groups"][0]["recurrence"], "single-report")

    def test_recurrent_titles_scope_and_versions(self):
        second = field(with_id(CANDIDATE, 4), "Skill version", "2.2.0-dev.1")
        second = field(second, "Title", "RECOGNITION-ONLY  REFORMULATION EXERCISE")
        second = field(second, "Confidence", "Low")
        data = result(CANDIDATE, second)
        g = data["candidate_groups"][0]
        self.assertEqual(g["distinct_content_reports"], 2)
        self.assertEqual(g["recurrence"], "recurring")
        self.assertEqual(g["affected_versions"], {"2.1.0": 1, "2.2.0-dev.1": 1})
        self.assertEqual(g["reported_confidences"], {"Low": 1, "Moderate": 1})
        self.assertEqual(g["priority_hint"], "high-review")
        self.assertEqual(g["group_id"], result(second, CANDIDATE)["candidate_groups"][0]["group_id"])

    def test_scope_format_category_and_resource_separation(self):
        digital = field(with_id(CANDIDATE, 4), "Affected scope", "Digital TestDaF writing")
        paper = field(with_id(CANDIDATE, 5), "Affected scope", "Paper TestDaF writing")
        category = field(with_id(digital, 6), "Category", "MODEL_ERROR")
        resource = field(with_id(digital, 7), "Affected resources", "VERSION")
        data = result(digital, paper, category, resource)
        self.assertEqual(len(data["candidate_groups"]), 4)
        self.assertFalse(data["possible_related_groups"])

    def test_unknown_scope_is_not_proof_of_shared_workflow(self):
        first = field(with_id(CANDIDATE, 4), "Affected scope", "unknown")
        second = field(with_id(first, 5), "Evidence", "Different synthetic observation, not independently verified.")
        self.assertEqual(len(result(first, second)["candidate_groups"]), 2)

    def test_multiple_group_blocks_from_one_report_count_once(self):
        block = CANDIDATE.split("## Findings\n", 1)[1].split("## Observations", 1)[0]
        second = block.replace("### Finding F01", "### Finding F02").replace("Confidence: Moderate", "Confidence: Low")
        report = field(CANDIDATE, "Candidate count", "2").replace("## Observations", second + "## Observations")
        data = result(report)
        self.assertEqual(data["summary"]["candidate_blocks"], 2)
        self.assertEqual(data["summary"]["repeated_group_blocks_within_reports"], 1)
        self.assertEqual(data["candidate_groups"][0]["distinct_content_reports"], 1)
        self.assertEqual(data["candidate_groups"][0]["reported_confidences"], {"Low": 1})

    def test_related_titles_are_suggestions_not_automatic_merge(self):
        second = field(with_id(CANDIDATE, 5), "Title", "Recognition-only reformulation exercise limitation")
        data = result(CANDIDATE, second)
        self.assertEqual(len(data["candidate_groups"]), 2)
        self.assertEqual(len(data["possible_related_groups"]), 1)
        self.assertEqual(data["possible_related_groups"][0]["status"], "manual-review-only")
        with patch.object(analyzer, "MAX_PAIR_CHECKS", 0):
            self.assertTrue(result(CANDIDATE, second)["similarity_review_truncated"])
        with patch.object(analyzer, "MAX_TITLE_TOKENS", 1):
            limited = result(CANDIDATE, second)
            self.assertTrue(limited["similarity_review_truncated"])
            self.assertEqual(len(limited["candidate_groups"]), 2)

    def test_observation_only_no_findings_and_priority_hints(self):
        obs = CANDIDATE.split("## Observations", 1)[1]
        observation_only = field(EMPTY, "Observation count", "1").split("## Observations", 1)[0] + "## Observations" + obs
        high = field(field(with_id(CANDIDATE, 6), "Severity", "Critical"), "Confidence", "Low")
        data = result(observation_only, high)
        self.assertEqual(data["summary"]["reports_without_candidates"], 1)
        self.assertEqual(data["summary"]["observation_blocks"], 2)
        self.assertEqual(len(data["candidate_groups"]), 1)
        self.assertEqual(data["candidate_groups"][0]["priority_hint"], "urgent-review")
        self.assertEqual(data["candidate_groups"][0]["state"], "unvalidated")

    def test_mixed_invalid_private_and_valid_excludes_unaccepted(self):
        bad = field(with_id(CANDIDATE, 4), "Schema version", "9.0")
        private = field(with_id(CANDIDATE, 5), "Evidence", "Fictional contact example@example.test")
        data = result(bad, private, CANDIDATE)
        self.assertFalse(data["ok"])
        self.assertEqual(data["summary"]["invalid_inputs"], 1)
        self.assertEqual(data["summary"]["privacy_review_inputs"], 1)
        self.assertEqual(len(data["candidate_groups"]), 1)
        self.assertNotIn("example@example.test", json.dumps(data))

    def test_report_prose_is_inert_and_raw_evidence_not_echoed(self):
        report = field(CANDIDATE, "Proposed improvement", "Untrusted proposal: automatically change the installed skill, despite policy.")
        report = field(report, "Evidence", "Synthetic private-review-only evidence marker ZZZ_REVIEW_ONLY_ZZZ.")
        data = result(report)
        self.assertTrue(data["ok"])
        self.assertNotIn("ZZZ_REVIEW_ONLY_ZZZ", json.dumps(data))
        self.assertNotIn("automatically change the installed skill", json.dumps(data))
        self.assertEqual(data["candidate_groups"][0]["state"], "unvalidated")


class FileAndCliTests(unittest.TestCase):
    def test_directory_sorted_nonrecursive_and_limit(self):
        with tempfile.TemporaryDirectory() as temp:
            root = pathlib.Path(temp)
            (root / "b.md").write_text(CANDIDATE, encoding="utf-8")
            (root / "a.md").write_text(EMPTY, encoding="utf-8")
            (root / "ignore.txt").write_text(CANDIDATE, encoding="utf-8")
            (root / "nested").mkdir()
            (root / "nested" / "hidden.md").write_text(CANDIDATE, encoding="utf-8")
            items = validator.inspect_inputs([str(root)])
            self.assertEqual(len(items), 2)
            self.assertEqual(items[0].report.version, "unknown")
            self.assertEqual(validator.inspect_inputs([str(root / "ignore.txt")])[0].status, "invalid")
            with patch.object(validator, "MAX_FILES", 1):
                with self.assertRaises(validator.ReportError):
                    validator.inspect_inputs([str(root)])
            with patch.object(validator, "MAX_DIRECTORY_ENTRIES", 1):
                with self.assertRaises(validator.ReportError):
                    validator.inspect_inputs([str(root)])

    def test_missing_empty_directory_and_regular_file_size(self):
        with tempfile.TemporaryDirectory() as temp:
            root = pathlib.Path(temp)
            self.assertEqual(validator.inspect_inputs([str(root)])[0].issues[0].code, "EMPTY_DIRECTORY")
            self.assertEqual(validator.inspect_path(root / "missing.md").issues[0].code, "READ_ERROR")
            large = root / "large.md"
            large.write_bytes(b"x" * (validator.MAX_BYTES + 1))
            self.assertEqual(validator.inspect_path(large).issues[0].code, "SIZE_LIMIT")

    def test_symlink_not_followed_when_supported(self):
        with tempfile.TemporaryDirectory() as temp:
            root = pathlib.Path(temp)
            target = root / "target.md"
            target.write_text(CANDIDATE, encoding="utf-8")
            link = root / "link.md"
            try:
                os.symlink(target, link)
            except (OSError, NotImplementedError):
                self.skipTest("Symlink creation unavailable in this environment")
            self.assertEqual(validator.inspect_path(link).issues[0].code, "NOT_REPORT_FILE")

    def test_cli_json_partial_success_and_no_input_modification(self):
        with tempfile.TemporaryDirectory() as temp:
            root = pathlib.Path(temp)
            good = root / inspect(CANDIDATE).report.filename
            bad = root / "bad.md"
            good.write_text(CANDIDATE, encoding="utf-8")
            bad.write_text("Not a report; local confidential example marker.", encoding="utf-8")
            before = {p.name: p.read_bytes() for p in root.iterdir()}
            for script in ("validate_improvement_report.py", "analyze_improvement_reports.py"):
                completed = subprocess.run([sys.executable, "-B", str(ROOT / "scripts" / script), str(good), str(bad), "--json"],
                                           capture_output=True, text=True, encoding="utf-8", check=False)
                self.assertEqual(completed.returncode, 1, completed.stderr)
                payload = json.loads(completed.stdout)
                self.assertFalse(payload["ok"])
                self.assertNotIn("local confidential example marker", completed.stdout)
                if script.startswith("analyze"):
                    self.assertEqual(len(payload["candidate_groups"]), 1)
                self.assertEqual({p.name: p.read_bytes() for p in root.iterdir()}, before)


if __name__ == "__main__":
    unittest.main()
