"""Synthetic lifecycle and privacy-boundary tests for CSI PR 5."""

import json
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import manage_improvement_backlog as backlog
from analyze_improvement_reports import analyze
from validate_improvement_report import ReportError
from test_improvement_reports import CANDIDATE, EMPTY, field, inspect, with_id

DAY = "2026-11-29"
CASE_ID = "CSI-" + "a" * 24
GROUP = analyze([inspect(CANDIDATE)])["candidate_groups"][0]
ORIGINAL = backlog.draft_case(GROUP, DAY, CASE_ID)


def append_event(doc, state, *, date=DAY, **overrides):
    index = len(re.findall(r"^#### Event E\d\d$", doc, re.M)) + 1
    values = {
        "Under review": {"Review plan": "Synthetic fixture: compare original task with documented objective.",
                         "Review reference": "Private reviewed case record"},
        "Validated": {"Validation method": "Reproduction", "Verified versions": "2.1.0",
                      "Confirmed scope": GROUP["affected_scope"], "Confirmed resources": "; ".join(GROUP["affected_resources"]),
                      "Supporting evidence": "Synthetic fixture reproduction with original and independent transfer task.",
                      "Evidence reference": "Reviewed synthetic reproduction record", "Limits": "Only the selected fictional task."},
        "Rejected": {"Reason": "Synthetic review found no supported defect.", "Evidence reference": "Synthetic review record"},
        "Planned": {"Approval": "Maintainer approved", "Proposed improvement": "Synthetic plan to repair one original task.",
                    "Acceptance criteria": "A new task elicits independent production before feedback.",
                    "Regression plan": "Repeat a matched synthetic task and check the unrevealed key.", "Target version": "2.1.0"},
        "Implemented": {"Implementation reference": "commit:" + "b" * 40,
                        "Changed resources": "references/academic-language-functions.md", "Implementation summary": "Fictional change for schema test."},
        "Tested": {"Test result": "Passed", "Acceptance evidence": "Synthetic acceptance fixture passed in this scenario.",
                   "Regression evidence": "Synthetic matched regression fixture passed in this scenario.",
                   "Test reference": "Synthetic test record", "Limits": "No actual learner outcome claimed."},
        "Released": {"Released version": "2.1.0", "Release evidence": "references/release-evidence-2.1.0.md"},
    }[state]
    common = {"Date": date, "State": state, "Decision": "Synthetic maintainer decision for lifecycle test."}
    values = {**common, **values, **overrides}
    doc = re.sub(r"^- Current state: .+$", f"- Current state: {state}", doc, flags=re.M)
    lines = [f"#### Event E{index:02}", "", *(f"- {label}: {values[label]}" for label in backlog.EVENT_FIELDS + backlog.STAGE_FIELDS[state])]
    return doc.rstrip() + "\n\n" + "\n".join(lines) + "\n"


def through(state, *, date=DAY):
    doc = ORIGINAL if date == DAY else field(ORIGINAL, "Date", date)
    if state == "Reported":
        return doc
    for step in ("Under review", "Validated", "Planned", "Implemented", "Tested", "Released"):
        doc = append_event(doc, step, date=date)
        if step == state:
            return doc
    raise ValueError(state)


def public_copy(doc, date=DAY):
    return field(field(field(doc, "Visibility", "Public sanitized"), "Intake trace", "Withheld"),
                 "Publication approval", f"Approved {date}")


class LifecycleTests(unittest.TestCase):
    def check(self, doc, **kwargs):
        return backlog.parse_backlog(doc.encode("utf-8"), **kwargs)

    def assert_invalid(self, doc, code=None, **kwargs):
        with self.assertRaises(ReportError) as ctx:
            self.check(doc, **kwargs)
        if code:
            self.assertEqual(ctx.exception.issue.code, code)

    def test_public_tracker_has_no_unapproved_cases(self):
        checked = backlog.inspect_backlog(backlog.BACKLOG, require_public=True)
        self.assertTrue(checked["ok"], checked)
        self.assertEqual(checked["visibility"], "Public sanitized")

    def test_template_matches_schema_order(self):
        doc = (ROOT / "assets/improvement-case-template.md").read_text(encoding="utf-8")
        header, item = doc.split("## Items", 1)
        meta, event = item.split("#### Event E01", 1)
        for part, fields in ((header, backlog.HEADER_FIELDS), (meta, backlog.ITEM_FIELDS),
                             (event, backlog.EVENT_FIELDS + backlog.STAGE_FIELDS["Reported"])):
            self.assertEqual(tuple(re.findall(r"^- ([^:]+): ", part, re.M)), fields)

    def test_draft_is_private_reported_not_approved(self):
        data = self.check(ORIGINAL)
        item = data.items[0]
        self.assertEqual(data.visibility, "Private working")
        self.assertEqual(item.id, CASE_ID)
        self.assertEqual(item.fields["Current state"], "Reported")
        self.assertEqual(item.fields["Publication approval"], "Not approved")
        self.assertIn(GROUP["group_id"], item.fields["Intake trace"])
        self.assertIn(inspect(CANDIDATE).report.report_id + "#F01", item.fields["Intake trace"])
        self.assertNotIn(inspect(CANDIDATE).report.findings[0].fields["Evidence"], ORIGINAL)
        self.assertNotIn(inspect(CANDIDATE).report.findings[0].fields["Proposed improvement"], ORIGINAL)
        self.assertNotIn("Maintainer approved", ORIGINAL)

    def test_complete_fixture_lifecycle_and_public_copy(self):
        # These are synthetic event assertions; the real public tracker is not altered.
        doc = through("Released")
        item = self.check(doc).items[0]
        self.assertEqual([e.fields["State"] for e in item.events],
                         ["Reported", "Under review", "Validated", "Planned", "Implemented", "Tested", "Released"])
        self.assertEqual(item.events[-1].fields["Released version"], "2.1.0")
        pub = self.check(public_copy(doc), require_public=True)
        self.assertEqual(pub.items[0].id, CASE_ID)
        self.assertEqual(pub.items[0].fields["Intake trace"], "Withheld")

    def test_no_skipping_validation_approval_implementation_or_tests(self):
        for old, new in (("Reported", "Validated"), ("Under review", "Planned"), ("Validated", "Implemented"),
                         ("Planned", "Tested"), ("Implemented", "Released")):
            with self.subTest(old=old, new=new):
                self.assert_invalid(append_event(through(old), new), "ILLEGAL_TRANSITION")

    def test_current_state_first_event_sequential_dates_and_ids(self):
        self.assert_invalid(field(ORIGINAL, "Current state", "Planned"), "CURRENT_STATE_MISMATCH")
        self.assert_invalid(field(ORIGINAL, "State", "Planned"))
        self.assert_invalid(append_event(ORIGINAL, "Under review", date="2026-11-28"), "EVENT_DATE_ORDER")
        self.assert_invalid(append_event(ORIGINAL, "Under review", date="2026-02-30"), "INVALID_DATE")
        self.assert_invalid(through("Under review").replace("#### Event E02", "#### Event E03"))
        self.assert_invalid(ORIGINAL.replace(CASE_ID, "CSI-not-opaque"), "INVALID_ITEM_ID")
        duplicate = ORIGINAL + "\n" + ORIGINAL.split("## Items\n\n", 1)[1]
        self.assert_invalid(duplicate, "INVALID_ITEM_ID")

    def test_validated_requires_method_known_versions_resources_and_evidence(self):
        prior = through("Under review")
        for overrides, code in (({"Validation method": "Model self-report"}, "INVALID_VALIDATION_METHOD"),
                                ({"Verified versions": "unknown"}, "MISSING_GATE_EVIDENCE"),
                                ({"Verified versions": "2.1.0; unknown"}, "INVALID_VERSION_LIST"),
                                ({"Confirmed scope": "unknown"}, "MISSING_GATE_EVIDENCE"),
                                ({"Confirmed resources": "unknown"}, "MISSING_GATE_EVIDENCE"),
                                ({"Supporting evidence": "None"}, "MISSING_GATE_EVIDENCE")):
            self.assert_invalid(append_event(prior, "Validated", **overrides), code)
        self.assert_invalid(append_event(field(prior, "Affected resources", "unknown"), "Validated"), "VALIDATED_SCOPE_MISMATCH")
        self.assert_invalid(append_event(field(prior, "Affected scope", "unknown"), "Validated"), "VALIDATED_SCOPE_MISMATCH")
        self.assertEqual(self.check(field(ORIGINAL, "Affected scope", "unknown")).items[0].fields["Current state"], "Reported")
        self.assert_invalid(append_event(prior, "Validated", **{"Validation method": "Source review"}), "SOURCE_REVIEW_RECORD")
        source = append_event(prior, "Validated", **{"Validation method": "Source review",
                              "Supporting evidence": "Synthetic source review fixture dated 2026-11-29.",
                              "Evidence reference": "Synthetic locator https://example.org/rule"})
        self.assertEqual(self.check(source).items[0].fields["Current state"], "Validated")

    def test_confirmed_scope_is_preserved_and_scope_changes_require_new_review(self):
        prior = through("Planned")
        changed = field(prior, "Affected scope", "Different fictional scope")
        self.assert_invalid(changed, "VALIDATED_SCOPE_MISMATCH")
        reopened = append_event(changed, "Under review", Decision="Synthetic new evidence changes the scope; reopen review.")
        self.assertEqual(self.check(reopened).items[0].fields["Current state"], "Under review")
        confirmed = append_event(reopened, "Validated", **{"Confirmed scope": "Different fictional scope"})
        events = self.check(confirmed).items[0].events
        validation = [e.fields["Confirmed scope"] for e in events if e.fields["State"] == "Validated"]
        self.assertEqual(validation, [GROUP["affected_scope"], "Different fictional scope"])
        self.assertEqual(self.check(append_event(confirmed, "Planned")).items[0].fields["Current state"], "Planned")

    def test_planning_requires_approval_and_acceptance_regression_plan(self):
        prior = through("Validated")
        for overrides, code in (({"Approval": "Model approved"}, "PLAN_NOT_APPROVED"),
                                ({"Acceptance criteria": "TBD"}, "MISSING_GATE_EVIDENCE"),
                                ({"Regression plan": "None"}, "MISSING_GATE_EVIDENCE"),
                                ({"Target version": "2.2"}, "INVALID_TARGET")):
            self.assert_invalid(append_event(prior, "Planned", **overrides), code)

    def test_implementation_requires_actual_reference_and_changed_resource_shapes(self):
        prior = through("Planned")
        self.assert_invalid(append_event(prior, "Implemented", **{"Implementation reference": "Just proposed"}), "INVALID_IMPLEMENTATION_REF")
        self.assert_invalid(append_event(prior, "Implemented", **{"Changed resources": "../outside.md"}), "UNSAFE_RESOURCE")
        for ref in ("PR #7", "https://github.com/MrEshrati/German-Skill/pull/7"):
            self.assertEqual(self.check(append_event(prior, "Implemented", **{"Implementation reference": ref})).items[0].fields["Current state"], "Implemented")

    def test_failed_checks_require_rework_not_tested(self):
        prior = through("Implemented")
        self.assert_invalid(append_event(prior, "Tested", **{"Test result": "Failed"}), "TEST_GATE")
        self.assert_invalid(append_event(prior, "Tested", **{"Acceptance evidence": "None"}), "MISSING_GATE_EVIDENCE")
        rework = append_event(prior, "Planned", Decision="Fictional failed verification; revise the approved plan.")
        retested = append_event(append_event(rework, "Implemented"), "Tested")
        self.assertEqual([e.fields["State"] for e in self.check(retested).items[0].events][-4:],
                         ["Implemented", "Planned", "Implemented", "Tested"])
        self.assertEqual(self.check(append_event(retested, "Planned")).items[0].fields["Current state"], "Planned")

    def test_rejection_and_reopening_require_review_again(self):
        rejected = append_event(through("Under review"), "Rejected")
        self.assert_invalid(append_event(rejected, "Planned"), "ILLEGAL_TRANSITION")
        reopened = append_event(rejected, "Under review", Decision="Fictional new evidence warrants re-review.")
        self.assertEqual(self.check(append_event(reopened, "Validated")).items[0].fields["Current state"], "Validated")
        review = append_event(through("Validated"), "Under review")
        self.assert_invalid(append_event(review, "Planned"), "ILLEGAL_TRANSITION")

    def test_release_requires_stable_record_and_is_terminal(self):
        prior = through("Tested")
        self.assert_invalid(append_event(prior, "Released", **{"Released version": "2.2.0-dev.3",
                            "Release evidence": "references/release-evidence-2.2.0-dev.3.md"}), "STABLE_RELEASE_REQUIRED")
        self.assert_invalid(append_event(prior, "Released", **{"Released version": "99.0.0",
                            "Release evidence": "references/release-evidence-99.0.0.md"}), "RELEASE_NOT_RECORDED")
        self.assert_invalid(append_event(prior, "Released", **{"Release evidence": "references/release-evidence-2.0.0.md"}), "RELEASE_EVIDENCE_MISMATCH")
        self.assert_invalid(append_event(through("Tested", date="2026-11-26"), "Released", date="2026-11-26"), "RELEASE_NOT_RECORDED")
        self.assert_invalid(append_event(through("Released"), "Under review"), "ILLEGAL_TRANSITION")
        with tempfile.TemporaryDirectory() as root:
            self.assert_invalid(through("Released"), "RELEASE_NOT_RECORDED", root=pathlib.Path(root))

    def test_publication_approval_and_private_mapping_are_separate_gates(self):
        self.assert_invalid(ORIGINAL, "PUBLIC_VISIBILITY_REQUIRED", require_public=True)
        self.assert_invalid(field(ORIGINAL, "Visibility", "Public sanitized"), "PUBLIC_PRIVATE_TRACE")
        public = public_copy(ORIGINAL)
        self.assert_invalid(field(public, "Publication approval", "Not approved"), "PUBLICATION_APPROVAL")
        self.assert_invalid(field(public, "Publication approval", "Approved 2026-11-28"), "PUBLICATION_APPROVAL")
        self.assert_invalid(public_copy(append_event(ORIGINAL, "Under review", date="2026-11-30")), "PUBLICATION_APPROVAL")
        self.assert_invalid(field(public, "Decision", f"Retain private group {GROUP['group_id']}"), "PUBLIC_PRIVATE_TRACE")
        self.assert_invalid(field(public, "Intake note", "Stored in local-private/csi-inbox/file.md"), "PUBLIC_PRIVATE_TRACE")
        self.assert_invalid(field(public, "Title", "Fictional contact example@example.test"), "POSSIBLE_EMAIL")
        self.assertEqual(self.check(public, require_public=True).items[0].fields["Current state"], "Reported")

    def test_private_trace_references_and_limit(self):
        self.assert_invalid(field(ORIGINAL, "Intake trace", "Withheld"), "INVALID_INTAKE_TRACE")
        trace = self.check(ORIGINAL).items[0].fields["Intake trace"]
        self.assert_invalid(field(ORIGINAL, "Intake trace", trace + "; " + trace.split("; ")[-1]), "INVALID_INTAKE_TRACE")
        self.assert_invalid(field(ORIGINAL, "Intake trace", trace.replace("#F01", "#F00")), "INVALID_INTAKE_TRACE")
        with patch.object(backlog, "MAX_TRACES", 0):
            self.assert_invalid(ORIGINAL, "INVALID_INTAKE_TRACE")

    def test_structural_encoding_and_case_limits(self):
        self.assert_invalid(field(ORIGINAL, "Backlog schema", "2.0"), "UNSUPPORTED_BACKLOG_SCHEMA")
        self.assert_invalid(ORIGINAL + "\nUnexpected content")
        with self.assertRaises(ReportError) as error:
            backlog.parse_backlog(b"x" * (backlog.MAX_BYTES + 1))
        self.assertEqual(error.exception.issue.code, "SIZE_LIMIT")
        self.assert_invalid(ORIGINAL.replace("Unvalidated candidate", "Unvalidated\u202ecandidate"), "CONTROL_CHARACTER")
        with patch.object(backlog, "MAX_ITEMS", 0):
            self.assert_invalid(ORIGINAL, "ITEM_LIMIT")
        with patch.object(backlog, "MAX_EVENTS", 1):
            self.assert_invalid(through("Under review"), "EVENT_LIMIT")
        self.assertEqual(self.check(ORIGINAL.replace("\n", "\r\n")).items[0].id, CASE_ID)


class CLITests(unittest.TestCase):
    def invoke(self, *args):
        return subprocess.run([sys.executable, "-X", "utf8", "-B", str(ROOT / "scripts/manage_improvement_backlog.py"), *args],
                              capture_output=True, encoding="utf-8", check=False)

    def test_draft_reads_selected_reports_and_outputs_no_approved_change(self):
        with tempfile.TemporaryDirectory() as temp:
            root = pathlib.Path(temp)
            received = root / "report.md"
            received.write_text(CANDIDATE, encoding="utf-8")
            before = received.read_bytes()
            draft = self.invoke("draft", GROUP["group_id"], str(received), "--date", DAY)
            self.assertEqual(draft.returncode, 0, draft.stderr)
            parsed = backlog.parse_backlog(draft.stdout.encode("utf-8"))
            self.assertEqual(parsed.items[0].fields["Current state"], "Reported")
            self.assertEqual(parsed.items[0].fields["Publication approval"], "Not approved")
            self.assertEqual(received.read_bytes(), before)
            self.assertEqual([p.name for p in root.iterdir()], [received.name])
            case = root / "private-case.md"
            case.write_text(draft.stdout, encoding="utf-8")
            checked = self.invoke("check", str(case), "--json")
            self.assertEqual(checked.returncode, 0)
            payload = json.loads(checked.stdout)
            self.assertEqual(payload["items"][0]["state"], "Reported")
            self.assertNotIn(inspect(CANDIDATE).report.report_id, checked.stdout)
            self.assertEqual(self.invoke("check", str(case), "--public").returncode, 1)

    def test_no_draft_for_invalid_or_conflicting_batch_or_unselected_group(self):
        with tempfile.TemporaryDirectory() as temp:
            root = pathlib.Path(temp)
            good, bad = root / "good.md", root / "bad.md"
            good.write_text(CANDIDATE, encoding="utf-8")
            for data in ("Malformed input", field(CANDIDATE, "Title", "Conflicting variant"),
                         field(with_id(CANDIDATE, 2), "Evidence", "Fictional contact example@example.test")):
                bad.write_text(data, encoding="utf-8")
                draft = self.invoke("draft", GROUP["group_id"], str(root), "--date", DAY)
                self.assertEqual(draft.returncode, 1)
                self.assertEqual(draft.stdout, "")
                self.assertIn("INTAKE_NOT_CLEAN", draft.stderr)
                self.assertNotIn(data, draft.stderr)
            absent = self.invoke("draft", "group-" + "0" * 24, str(good), "--date", DAY)
            self.assertEqual(absent.returncode, 1)
            self.assertEqual(absent.stdout, "")
            self.assertIn("GROUP_NOT_FOUND", absent.stderr)
            good.write_text(EMPTY, encoding="utf-8")
            self.assertEqual(self.invoke("draft", GROUP["group_id"], str(good)).returncode, 1)

    def test_public_check_does_not_echo_private_prose_or_paths(self):
        with tempfile.TemporaryDirectory() as temp:
            p = pathlib.Path(temp) / "example-private.md"
            p.write_text(field(public_copy(ORIGINAL), "Title", "Fictional private contact example@example.test"), encoding="utf-8")
            out = self.invoke("check", str(p), "--public", "--json")
            self.assertEqual(out.returncode, 1)
            self.assertNotIn("example@example.test", out.stdout)
            self.assertNotIn(str(p), out.stdout)
            self.assertEqual(json.loads(out.stdout)["issues"][0]["code"], "POSSIBLE_EMAIL")


if __name__ == "__main__":
    unittest.main()
