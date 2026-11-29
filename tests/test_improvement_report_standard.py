"""Check the source-controlled PR 2 template and fictional examples.

These are static contract checks, not an importer, privacy scanner, or model
evaluation. Runtime behavior and validation of submitted reports are later PRs.
"""

import pathlib
import re
import unittest
from datetime import date


ROOT = pathlib.Path(__file__).resolve().parents[1]
STANDARD = (ROOT / "references/improvement-report-standard.md").read_text(encoding="utf-8")
TEMPLATE = (ROOT / "assets/improvement-report-template.md").read_text(encoding="utf-8")
TAXONOMY = (ROOT / "references/improvement-taxonomy.md").read_text(encoding="utf-8")
EXAMPLES = re.findall(r"^```md\n(.*?)^```$", STANDARD, re.M | re.S)
HEADER_FIELDS = (
    "Schema version", "Skill", "Skill version", "Report ID", "Report date",
    "Primary mode", "Task scope", "Status", "Candidate count",
    "Observation count", "Coverage note",
)
FINDING_FIELDS = (
    "Disposition", "Title", "Category", "Severity", "Confidence", "Affected scope",
    "Affected resources", "Expected behavior", "Observed limitation", "Evidence",
    "Source status", "Impact", "Proposed improvement", "Verification needed", "Uncertainty",
)
OBSERVATION_FIELDS = (
    "Disposition", "Category", "Affected scope", "Observed limitation",
    "Reason not actionable", "Evidence limit",
)
CATEGORIES = set(re.findall(r"^\| `([A-Z_]+)` \|", TAXONOMY, re.M)) - {
    "CANDIDATE", "OBSERVATION_ONLY", "EXCLUDE",
}
MODES = {"Learn", "Practise", "Simulate", "Assess", "Explain official results / requirement",
         "Decide readiness", "Plan", "Research / update", "unknown"}
FIXTURE_VERSION = r"(?:unknown|\d+\.\d+\.\d+(?:-[A-Za-z0-9.-]+)?(?:\+[A-Za-z0-9.-]+)?)"


class ImprovementReportStandardTests(unittest.TestCase):
    def fields(self, text, expected):
        lines = [line for line in text.splitlines() if line]
        self.assertTrue(all(line.startswith("- ") and ": " in line for line in lines))
        pairs = [line[2:].split(": ", 1) for line in lines]
        self.assertEqual(tuple(key for key, _ in pairs), expected)
        self.assertTrue(all(value.strip() for _, value in pairs))
        return dict(pairs)

    def check_example(self, report):
        """Check controlled examples only, not arbitrary user files."""
        title = "# Coach German Improvement Report\n"
        self.assertTrue(report.startswith(title))
        header, findings, observations = re.split(r"^## (?:Findings|Observations)$", report, flags=re.M)
        h = self.fields(header[len(title):], HEADER_FIELDS)
        self.assertEqual(h["Schema version"], "1.0")
        self.assertEqual(h["Skill"], "coach-german")
        self.assertRegex(h["Report ID"], r"^csi-[0-9a-f]{32}$")
        self.assertRegex(h["Skill version"], rf"^{FIXTURE_VERSION}$")
        self.assertRegex(h["Report date"], r"^(?:unknown|\d{4}-\d{2}-\d{2})$")
        if h["Report date"] != "unknown":
            date.fromisoformat(h["Report date"])
        self.assertIn(h["Primary mode"], MODES)
        filename = f'coach-german-feedback-{h["Skill version"]}-{h["Report ID"]}.md'
        self.assertRegex(filename, rf"^coach-german-feedback-{FIXTURE_VERSION}-csi-[0-9a-f]{{32}}\.md$")
        for section, name, prefix, count_key, labels, disposition in (
            (findings, "Finding", "F", "Candidate count", FINDING_FIELDS, "CANDIDATE"),
            (observations, "Observation", "O", "Observation count", OBSERVATION_FIELDS, "OBSERVATION_ONLY"),
        ):
            self.assertRegex(h[count_key], r"^(?:0|[1-9]\d?)$")
            count = int(h[count_key])
            if count == 0:
                self.assertEqual(section.strip(), "None")
                continue
            pieces = re.split(rf"^### {name} ({prefix}\d{{2}})$", section, flags=re.M)
            self.assertFalse(pieces[0].strip())
            self.assertEqual(pieces[1::2], [f"{prefix}{i:02}" for i in range(1, count + 1)])
            for text in pieces[2::2]:
                block = self.fields(text, labels)
                self.assertEqual(block["Disposition"], disposition)
                self.assertIn(block["Category"], CATEGORIES)
                if disposition == "CANDIDATE":
                    self.assertIn(block["Severity"], {"Critical", "High", "Medium", "Low"})
                    self.assertIn(block["Confidence"], {"High", "Moderate", "Low"})
                    self.assertIn(block["Source status"], {"Not applicable", "Not checked", "Checked"})
                    for path in block["Affected resources"].split("; "):
                        if path != "unknown":
                            relative = pathlib.PurePosixPath(path.split("#", 1)[0])
                            self.assertFalse(relative.is_absolute() or ".." in relative.parts)
                            self.assertTrue((ROOT / relative).is_file())
        self.assertEqual(h["Status"], "Findings reported" if int(h["Candidate count"]) else "No actionable findings")
        self.assertNotIn("{{", report)
        self.assertNotIn("```", report)
        self.assertLessEqual(len(report.encode("utf-8")), 64 * 1024)
        return h

    def test_template_order_and_categories(self):
        self.assertEqual(len(CATEGORIES), 9)
        self.assertTrue(TEMPLATE.startswith("# Coach German Improvement Report\n"))
        header, finding, observation = re.split(r"^## (?:Findings|Observations)$", TEMPLATE, flags=re.M)
        self.fields(header.split("\n", 1)[1], HEADER_FIELDS)
        self.assertIn("### Finding F01", finding)
        self.assertIn("### Observation O01", observation)
        self.assertEqual(self.fields(finding.split("### Finding F01", 1)[1], FINDING_FIELDS)["Disposition"], "CANDIDATE")
        self.assertEqual(self.fields(observation.split("### Observation O01", 1)[1], OBSERVATION_FIELDS)["Disposition"], "OBSERVATION_ONLY")

    def test_documented_examples(self):
        self.assertEqual(len(EXAMPLES), 2)
        first, second = map(self.check_example, EXAMPLES)
        self.assertEqual((first["Candidate count"], first["Observation count"]), ("1", "1"))
        self.assertEqual((second["Candidate count"], second["Observation count"]), ("0", "0"))
        self.assertEqual(second["Skill version"], "unknown")

    def test_observation_only_keeps_no_actionable_findings_status(self):
        observation = EXAMPLES[0].split("## Observations", 1)[1]
        report = EXAMPLES[1].split("## Observations", 1)[0] + "## Observations" + observation
        h = self.check_example(report.replace("Observation count: 0", "Observation count: 1"))
        self.assertEqual(h["Status"], "No actionable findings")

    def test_multiple_findings_sequential_and_distinct(self):
        first = EXAMPLES[0]
        second = """### Finding F02

- Disposition: CANDIDATE
- Title: Supported practice report rejected by planner
- Category: TECHNICAL_LIMITATION
- Severity: Medium
- Confidence: Moderate
- Affected scope: Offline TestDaF planning
- Affected resources: assets/testdaf-study-planner/app.js
- Expected behavior: A supported synthetic practice report imports successfully.
- Observed limitation: In this fictional scenario the planner rejects a supported report.
- Evidence: Simulated import error; no independent reproduction performed.
- Source status: Not applicable
- Impact: The practice coverage cannot be imported into the planner.
- Proposed improvement: Investigate the report handling path.
- Verification needed: Reproduce the rejection with a minimal synthetic supported report.
- Uncertainty: The exact condition causing rejection is not established.

"""
        report = first.replace("Candidate count: 1", "Candidate count: 2").replace(
            "## Observations", second + "## Observations"
        )
        self.assertEqual(self.check_example(report)["Candidate count"], "2")

    def test_malformed_controlled_examples_fail_contract_check(self):
        for report in (
            EXAMPLES[0].replace("Candidate count: 1", "Candidate count: 0"),
            EXAMPLES[0].replace("Confidence: Moderate", "Confidence: Medium"),
            EXAMPLES[0].replace("Disposition: CANDIDATE", "Disposition: EXCLUDE"),
            EXAMPLES[0].replace("Finding F01", "Finding F02"),
            EXAMPLES[1].replace("Status: No actionable findings", "Status: Findings reported"),
            EXAMPLES[0].replace("references/academic-language-functions.md", "../private.md"),
            EXAMPLES[0].replace("Schema version: 1.0", "Schema version: 9.0"),
            EXAMPLES[0].replace("Source status: Not applicable", "Source status: Confirmed"),
            EXAMPLES[0].replace("Primary mode: Practise", "Primary mode: Unknown mode"),
        ):
            with self.subTest(report=report[:120]), self.assertRaises(AssertionError):
                self.check_example(report)

    def test_fictional_examples_use_nonidentifying_metadata(self):
        for example in EXAMPLES:
            self.assertNotRegex(example, r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b")
            self.assertNotRegex(example, r"(?i)(?:[A-Z]:[/\\]+Users[/\\]|/home/|/Users/)")
            self.assertNotIn("Account ID:", example)
            self.assertNotIn("Conversation ID:", example)

    def test_current_installed_version_in_report_metadata_and_filename(self):
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        example = EXAMPLES[0].replace("Skill version: 2.1.0", f"Skill version: {version}")
        self.assertEqual(self.check_example(example)["Skill version"], version)


if __name__ == "__main__":
    unittest.main()
