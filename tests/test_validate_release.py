import datetime as dt
import importlib.util
import pathlib
import re
import shutil
import sys
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
MODULE_NAME = "_coach_german_validate_release"
SPEC = importlib.util.spec_from_file_location(
    MODULE_NAME, ROOT / "scripts" / "validate_release.py"
)
validate_release = importlib.util.module_from_spec(SPEC)
sys.modules[MODULE_NAME] = validate_release
assert SPEC.loader is not None
SPEC.loader.exec_module(validate_release)

AS_OF = dt.date(2026, 11, 29)
LEDGER = "references/version-ledger.md"
ACCEPTANCE = "references/acceptance-prompts.md"
OSD_PROFILE = "references/exam-osd-zb2.md"
TD_LEDGER = "references/testdaf-source-ledger.md"
DIGITAL_PROFILE = "references/exam-testdaf-digital.md"
PAPER_PROFILE = "references/exam-testdaf-paper.md"
READING_LEDGER = "references/testdaf-reading-source-ledger.md"
READING_INDEX = "references/reading-strategy-cards.md"
LISTENING_LEDGER = "references/testdaf-listening-source-ledger.md"
LISTENING_INDEX = "references/listening-strategy-cards.md"
WRITING_LEDGER = "references/testdaf-writing-source-ledger.md"
WRITING_INDEX = "references/writing-provider-cards.md"
SPEAKING_LEDGER = "references/testdaf-speaking-source-ledger.md"
SPEAKING_INDEX = "references/speaking-provider-cards.md"
PLAN_LEDGER = "references/testdaf-plan-source-ledger.md"
PLAN_APPLICATION = "references/testdaf-c1-c2-adaptive-plan.md"
PLAN_EXAMPLES = "references/testdaf-c1-c2-plan-examples.md"
RESULT_LEDGER = "references/testdaf-result-source-ledger.md"
MOCK_LEDGER = "references/testdaf-mock-source-ledger.md"
READINESS_LEDGER = "references/testdaf-readiness-source-ledger.md"
MOCK_PROTOCOL = "references/testdaf-mock-protocol.md"
READINESS_PROTOCOL = "references/readiness-decision-protocol.md"
READINESS_EVIDENCE = "references/assessment-calibration-evidence.md"
COMPARISON = "references/testdaf-requirement-comparison.md"


class ReleaseValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.repo = pathlib.Path(self.temp_dir.name) / "repo"
        shutil.copytree(
            ROOT,
            self.repo,
            ignore=shutil.ignore_patterns(
                ".git", ".release-evaluation", "__pycache__", "*.pyc", ".pytest_cache"
            ),
        )

    def _read(self, relative):
        return (self.repo / relative).read_text(encoding="utf-8")

    def _write(self, relative, text):
        (self.repo / relative).write_text(text, encoding="utf-8")

    def _write_lines(self, relative, lines):
        original = self._read(relative)
        final_newline = "\n" if original.endswith(("\n", "\r")) else ""
        self._write(relative, "\n".join(lines) + final_newline)

    def _replace_once(self, relative, old, new):
        text = self._read(relative)
        self.assertEqual(text.count(old), 1, f"fixture drift in {relative}: {old!r}")
        self._write(relative, text.replace(old, new, 1))

    def _append(self, relative, addition):
        self._write(relative, self._read(relative) + addition)

    @staticmethod
    def _render_row(cells):
        escaped = (cell.replace("|", r"\|") for cell in cells)
        return "| " + " | ".join(escaped) + " |"

    def _first_table_data_row(self, relative, heading):
        lines = self._read(relative).splitlines()
        try:
            heading_index = lines.index(heading)
        except ValueError:
            self.fail(f"fixture drift in {relative}: missing {heading}")
        header_index = next(
            (
                index
                for index in range(heading_index + 1, len(lines))
                if lines[index].startswith("|")
            ),
            None,
        )
        self.assertIsNotNone(header_index, f"fixture drift in {relative}: missing table")
        assert header_index is not None
        self.assertLess(
            header_index + 2, len(lines), f"fixture drift in {relative}: empty table"
        )
        return lines, header_index + 2

    def _set_source_field(self, source_id, field, value, ledger=LEDGER):
        lines = self._read(ledger).splitlines()
        matches = [
            index
            for index, line in enumerate(lines)
            if line.startswith(f"| {source_id} |")
        ]
        self.assertEqual(
            len(matches), 1, f"fixture drift: expected one {source_id} row"
        )
        cells = validate_release._row_cells(lines[matches[0]])
        self.assertEqual(len(cells), len(validate_release.SOURCE_HEADERS))
        cells[validate_release.SOURCE_HEADERS.index(field)] = value
        lines[matches[0]] = self._render_row(cells)
        self._write_lines(ledger, lines)

    def _set_current_version(self, version, state=None, snapshot=AS_OF.isoformat()):
        """Create coherent release metadata independently of the workspace version."""
        self._write("VERSION", version + "\n")
        readme = re.sub(r"^Current version:.*$", f"Current version: **{version}**", self._read("README.md"),
                        count=1, flags=re.MULTILINE)
        readme = re.sub(r"^Source snapshot:.*$", f"Source snapshot: **{snapshot}**", readme,
                        count=1, flags=re.MULTILINE)
        self._write("README.md", readme)
        ledger = re.sub(r"^\| Version \| [^|]+ \|$", f"| Version | {version} |", self._read(LEDGER),
                        count=1, flags=re.MULTILINE)
        ledger = re.sub(r"^\| Snapshot date \| [^|]+ \|$", f"| Snapshot date | {snapshot} |", ledger,
                        count=1, flags=re.MULTILINE)
        state = state or ("Development" if "-" in version.split("+", 1)[0] else "Complete")
        if re.search(r"^\| Release state \|", ledger, flags=re.MULTILINE):
            ledger = re.sub(r"^\| Release state \| [^|]+ \|$", f"| Release state | {state} |", ledger,
                            count=1, flags=re.MULTILINE)
        else:
            ledger = ledger.replace(f"| Version | {version} |", f"| Version | {version} |\n| Release state | {state} |", 1)
        self._write(LEDGER, ledger)
        for path, heading, version_index, date_index in (
            ("README.md", "## Version history", 0, 1),
            (LEDGER, "## Release history", 0, 1),
            (LEDGER, "## Claim change log", 1, 0),
        ):
            lines, row_index = self._first_table_data_row(path, heading)
            cells = validate_release._row_cells(lines[row_index])
            cells[version_index], cells[date_index] = version, snapshot
            self._write_lines(path, [*lines[:row_index], self._render_row(cells), *lines[row_index + 1:]])
        if "## Profile registry" not in self._read(LEDGER):
            rows = ["", "## Profile registry", "", "| Profile | Resource | Source ledger | Snapshot | Status |",
                    "| --- | --- | --- | --- | --- |"]
            profiles = {
                "osd-zb2": (OSD_PROFILE, LEDGER),
                "goethe-b2": ("references/exam-goethe-b2.md", LEDGER),
                "telc-b2": ("references/exam-telc-b2.md", LEDGER),
                "testdaf-digital": (DIGITAL_PROFILE, TD_LEDGER),
                "testdaf-paper": (PAPER_PROFILE, TD_LEDGER),
            }
            for name, (resource, source_ledger) in profiles.items():
                date = "2026-10-05" if name.startswith("testdaf") else "2026-08-26"
                status = "Research-only" if name.startswith("testdaf") else "Active"
                rows.append(self._render_row([name, resource, source_ledger, date, status]))
            self._append(LEDGER, "\n".join(rows) + "\n")

    def _set_profile_field(self, name, field, value):
        lines = self._read(LEDGER).splitlines()
        index = next(index for index, line in enumerate(lines) if line.startswith(f"| {name} |"))
        cells = validate_release._row_cells(lines[index])
        cells[validate_release.PROFILE_REGISTRY_HEADERS.index(field)] = value
        lines[index] = self._render_row(cells)
        self._write_lines(LEDGER, lines)

    def _plan_source(self):
        lines, index = self._first_table_data_row(PLAN_LEDGER, "## Active source ledger")
        return validate_release._row_cells(lines[index])[0]

    def _plan_case(self, case):
        text = self._read(PLAN_EXAMPLES)
        match = re.search(rf"^## {case}(?=\s|$)[^\n]*\n(.*?)(?=^## |\Z)", text,
                          re.MULTILINE | re.DOTALL)
        self.assertIsNotNone(match, f"fixture drift: missing {case}")
        return text, match

    def _change_plan_case(self, case, transform):
        text, match = self._plan_case(case)
        self._write(PLAN_EXAMPLES, text[:match.start(1)] + transform(match[1]) + text[match.end(1):])

    def _set_plan_block_field(self, case, field, value, row_offset=0):
        def transform(body):
            lines = body.splitlines()
            header = next(index for index, line in enumerate(lines)
                          if tuple(validate_release._row_cells(line)) == validate_release.PLAN_BUDGET_HEADERS)
            index = header + 2 + row_offset
            cells = validate_release._row_cells(lines[index])
            cells[validate_release.PLAN_BUDGET_HEADERS.index(field)] = value
            lines[index] = self._render_row(cells)
            return "\n".join(lines) + "\n"
        self._change_plan_case(case, transform)

    def _set_plan_marker(self, case, label, value):
        def transform(body):
            pattern = rf"\b{re.escape(label)}:\s*\*\*\d+ minutes/week\*\*"
            self.assertEqual(len(re.findall(pattern, body)), 1, f"fixture drift: {case}: {label}")
            return re.sub(pattern, f"{label}: **{value} minutes/week**", body, count=1)
        self._change_plan_case(case, transform)

    def _complete_evidence(self, version="2.0.0"):
        path = f"references/release-evidence-{version}.md"
        lines = ["# Synthetic release fixture", "", "## Release identity", "",
                 "| Field | Value |", "| --- | --- |", f"| Version | {version} |",
                 f"| Source snapshot | {AS_OF.isoformat()} |", "| Evidence status | Complete |",
                 "| Frozen candidate commit | `" + "a" * 40 + "` |", "", "## Gate results", "",
                 "| Stream | Result | Evidence |", "| --- | --- | --- |"]
        for stream in ("Live-source review", "Deterministic checks", "Skill-package validation", "Independent behavioural tests"):
            lines.append(self._render_row([stream, "PASS", "Dated raw records retained in this synthetic test fixture"]))
        self._write(path, "\n".join(lines) + "\n")
        return path

    def _change_decision_block(self, relative, prefix, transform):
        text = self._read(relative)
        block = validate_release._decision_block(text, prefix, relative, [])
        self.assertTrue(block, f"fixture drift: missing {prefix}")
        self.assertEqual(text.count(block), 1, f"fixture drift: duplicate {prefix}")
        self._write(relative, text.replace(block, transform(block), 1))

    def _decision_table_row(self, relative, prefix):
        lines = self._read(relative).splitlines()
        heading = next((line for line in lines if line.startswith(prefix)
                        and (len(line) == len(prefix) or line[len(prefix)].isspace())), None)
        self.assertIsNotNone(heading, f"fixture drift: missing {prefix}")
        return self._first_table_data_row(relative, heading)

    def _set_decision_review(self, relative, date):
        label = validate_release.DECISION_LEDGERS[relative][0]
        text = re.sub(rf"^{label} review:.*$", f"{label} review: **{date.isoformat()}**",
                      self._read(relative), count=1, flags=re.MULTILINE)
        text = re.sub(r"\bby\s*\*\*\d{4}-\d{2}-\d{2}\*\*",
                      f"by **{(date + dt.timedelta(days=92)).isoformat()}**", text, count=1)
        self._write(relative, text)

    def _assert_has_issue(self, code, path):
        issues = self._issues()
        self.assertIn((code, path), [(issue.code, issue.path) for issue in issues],
                      [issue.as_dict() for issue in issues])

    def _issues(self):
        return validate_release.validate(self.repo, AS_OF)

    def _assert_only_issue(self, code, path):
        issues = self._issues()
        actual = [(issue.code, issue.path) for issue in issues]
        self.assertEqual(actual, [(code, path)], [issue.as_dict() for issue in issues])

    def test_pristine_repository_copy_passes(self):
        issues = self._issues()
        self.assertEqual(issues, [], [issue.as_dict() for issue in issues])

    def test_csi_required_resource_missing(self):
        self._set_current_version("2.2.0-dev.3")
        path = "assets/improvement-report-template.md"
        (self.repo / path).unlink()
        self._assert_has_issue("CSI_RESOURCE_REQUIRED", path)

    def test_csi_missing_route(self):
        self._set_current_version("2.2.0-dev.3")
        self._replace_once("SKILL.md", "`references/self-improvement-protocol.md`",
                           "the improvement protocol")
        self._assert_has_issue("CSI_ROUTE_REQUIRED", "SKILL.md")

    def test_csi_missing_acceptance_case(self):
        self._set_current_version("2.2.0-dev.3")
        self._replace_once(ACCEPTANCE, "| CSI-E07 |", "| Removed |")
        self._assert_has_issue("CSI_ACCEPTANCE_REQUIRED", ACCEPTANCE)

    def test_csi_private_backlog_rejected(self):
        self._set_current_version("2.2.0-dev.3")
        path = "references/improvement-backlog.md"
        self._replace_once(path, "Public sanitized", "Private working")
        self._assert_has_issue("CSI_PUBLIC_BACKLOG", path)

    def test_csi_distributed_report_rejected(self):
        self._set_current_version("2.2.0-dev.3")
        self._write("assets/coach-german-feedback-unknown-example.md", "Synthetic fixture\n")
        self._assert_has_issue("CSI_DISTRIBUTED_REPORT", "assets")

    def test_csi_empty_public_backlog_allowed(self):
        self._set_current_version("2.2.0-dev.3")
        self.assertFalse([issue for issue in self._issues() if issue.code.startswith("CSI_")])

    def test_readme_version_mismatch_is_rejected(self):
        version = self._read("VERSION").strip()
        self._replace_once(
            "README.md",
            f"Current version: **{version}**",
            "Current version: **9.9.9**",
        )
        self._assert_only_issue("VERSION_MISMATCH", "README.md")

    def test_broken_routed_resource_is_rejected(self):
        self._append(
            "SKILL.md",
            "\nMutation fixture: `references/removed-wp10-resource.md`\n",
        )
        self._assert_only_issue("BROKEN_ROUTED_RESOURCE", "SKILL.md")

    def test_missing_audio_from_learner_sheet_is_rejected(self):
        (self.repo / "assets/testdaf-mini-a-hoeren.mp3").unlink()
        self._assert_has_issue("BROKEN_LOCAL_LINK", "assets/testdaf-mini-form-a.md")
        self._assert_has_issue("MISSING_PRACTICE_MEDIA", "assets/testdaf-mini-a-hoeren.mp3")

    def test_missing_image_in_nested_learner_material_is_rejected(self):
        assets = (
            ("assets/testdaf-digital-practice/orientierungsspiel.png",
             "assets/testdaf-digital-practice/schreiben-d2.md"),
            ("assets/testdaf-paper-practice/auslandsaufenthalte.png",
             "assets/testdaf-paper-practice/schreiben.md"),
        )
        for asset, page in assets:
            with self.subTest(asset=asset):
                original = (self.repo / asset).read_bytes()
                (self.repo / asset).unlink()
                self._assert_only_issue("BROKEN_LOCAL_LINK", page)
                (self.repo / asset).write_bytes(original)

    def test_missing_page_in_nested_rehearsal_is_rejected(self):
        (self.repo / "assets/testdaf-digital-practice/lesen-d1.md").unlink()
        self._assert_only_issue("BROKEN_LOCAL_LINK", "assets/testdaf-digital-practice/start.md")

    def test_heading_links_reject_hidden_or_missing_sections(self):
        path = "assets/testdaf-digital-practice/anchor-check.md"
        self._write(path, "## Start\n\n[Start](#start)\n")
        self.assertEqual(self._issues(), [])
        for hidden in ("## Ziel\n", "```\n## Start\n```\n", "<!--\n## Start\n-->\n"):
            with self.subTest(heading=hidden):
                self._write(path, hidden + "\n[Start](#start)\n")
                self._assert_only_issue("BROKEN_LOCAL_ANCHOR", path)

    def test_heading_links_support_unicode_duplicate_headings_and_encoded_paths(self):
        target = "assets/testdaf-digital-practice/Übung mit Platz.md"
        self._write(target, "# Tipps für Hören\n\n## Nächster Schritt\n\n## Nächster Schritt\n\n## Nächster Schritt-1\n"
                    '\n## _Wichtig_ und `datei_name`\n\n## [Quelle](https://example.org) &amp; Text\n'
                    '\n<a name="eigene-marke"></a>\n\n## Eigene Marke\n')
        self._append("assets/testdaf-digital-practice/start.md",
                     '\n[Tipps](<Übung mit Platz.md#tipps-für-hören> "Hinweise")\n'
                     '[Weiter](%C3%9Cbung%20mit%20Platz.md#nächster-schritt-1)\n'
                     '[Zuletzt](<Übung mit Platz.md#nächster-schritt-1-1>)\n'
                     '[Formatierung](<Übung mit Platz.md#wichtig-und-datei_name>)\n'
                     '[Quelle](<Übung mit Platz.md#quelle--text>)\n'
                     '[Eigene Marke](<Übung mit Platz.md#eigene-marke>)\n')
        self.assertEqual(self._issues(), [])

    def test_changed_practice_audio_is_rejected(self):
        paths = (
            "assets/testdaf-starter-a-hoeren.mp3",
            "assets/telc-c1-hochschule/hoeren-vortrag.mp3",
            "assets/goethe-c1/hoeren-podcast.mp3",
            "assets/dsh/hoeren-innenhoefe.mp3",
        )
        for path in paths:
            with self.subTest(path=path):
                target = self.repo / path
                clip = target.read_bytes()
                target.write_bytes(clip[:-1] + bytes([clip[-1] ^ 1]))
                try:
                    self._assert_only_issue("PRACTICE_MEDIA_HASH_MISMATCH", path)
                finally:
                    target.write_bytes(clip)

    def test_empty_practice_audio_is_rejected(self):
        path = "assets/testdaf-starter-b-hoeren.mp3"
        (self.repo / path).write_bytes(b"")
        self._assert_only_issue("EMPTY_PRACTICE_MEDIA", path)

    def test_practice_media_inventory_cannot_drop_or_duplicate_a_track(self):
        path = "references/testdaf-starter-drill-guide.md"
        original = self._read(path)
        row = next(line for line in original.splitlines() if line.startswith("| `testdaf-starter-a-hoeren.mp3` |"))
        self._write(path, original.replace(row + "\n", "", 1))
        self._assert_only_issue("UNLISTED_PRACTICE_MEDIA", "assets/testdaf-starter-a-hoeren.mp3")
        self._write(path, original.replace(row, row + "\n" + row, 1))
        self._assert_only_issue("DUPLICATE_PRACTICE_MEDIA", path)

    def test_practice_media_metadata_rejects_invalid_duration_and_digest(self):
        path = "references/testdaf-starter-drill-guide.md"
        original = self._read(path)
        for value in ("0 s", "-1 s", "NaN s", "inf s", "22.88 minutes"):
            with self.subTest(duration=value):
                self._write(path, original)
                lines, index = self._first_table_data_row(path, "## Starter audio production record")
                cells = validate_release._row_cells(lines[index])
                cells[1] = value
                lines[index] = self._render_row(cells)
                self._write_lines(path, lines)
                self._assert_only_issue("INVALID_PRACTICE_MEDIA_DURATION", path)
        self._write(path, original)
        lines, index = self._first_table_data_row(path, "## Starter audio production record")
        cells = validate_release._row_cells(lines[index])
        cells[2] = "`invalid-hash`"
        lines[index] = self._render_row(cells)
        self._write_lines(path, lines)
        self._assert_only_issue("INVALID_PRACTICE_MEDIA_HASH", path)

    def test_practice_media_manifest_cannot_hide_or_repoint_the_track(self):
        path = "references/testdaf-starter-drill-guide.md"
        original = self._read(path)
        row = next(line for line in original.splitlines() if line.startswith("| `testdaf-starter-a-hoeren.mp3` |"))
        for name in ("../testdaf-starter-a-hoeren.mp3", "..\\testdaf-starter-a-hoeren.mp3"):
            with self.subTest(track=name):
                self._write(path, original.replace("`testdaf-starter-a-hoeren.mp3`", f"`{name}`", 1))
                self._assert_has_issue("INVALID_PRACTICE_MEDIA_TRACK", path)
        self._write(path, original.replace(row, f"<!-- {row} -->", 1))
        self._assert_only_issue("UNLISTED_PRACTICE_MEDIA", "assets/testdaf-starter-a-hoeren.mp3")

    def test_practice_media_manifest_requires_its_schema_and_three_columns(self):
        path = "references/testdaf-starter-drill-guide.md"
        original = self._read(path)
        self._write(path, original.replace("| Track | Decoded duration | SHA-256 |", "| Track | Duration | SHA-256 |", 1))
        self._assert_only_issue("PRACTICE_MEDIA_SCHEMA", path)
        row = next(line for line in original.splitlines() if line.startswith("| `testdaf-starter-a-hoeren.mp3` |"))
        self._write(path, original.replace(row, "| `testdaf-starter-a-hoeren.mp3` | 22.88 s |", 1))
        self._assert_has_issue("PRACTICE_MEDIA_COLUMNS", path)

    def test_duplicate_source_id_is_rejected(self):
        lines, row_index = self._first_table_data_row(
            LEDGER, "## Active source ledger"
        )
        lines.insert(row_index, lines[row_index])
        self._write_lines(LEDGER, lines)
        self._assert_only_issue("DUPLICATE_SOURCE_ID", LEDGER)

    def test_malformed_source_row_is_rejected(self):
        lines, row_index = self._first_table_data_row(
            LEDGER, "## Active source ledger"
        )
        cells = validate_release._row_cells(lines[row_index])
        self.assertEqual(len(cells), len(validate_release.SOURCE_HEADERS))
        lines.insert(row_index, self._render_row(cells[:-1]))
        self._write_lines(LEDGER, lines)
        self._assert_only_issue("SOURCE_LEDGER_COLUMNS", LEDGER)

    def test_empty_source_document_version_is_rejected(self):
        self._set_source_field("OSD-REG-2026", "Document/version", "")
        self._assert_only_issue("EMPTY_SOURCE_FIELD", LEDGER)

    def test_unknown_change_source_is_rejected(self):
        lines, row_index = self._first_table_data_row(LEDGER, "## Claim change log")
        cells = validate_release._row_cells(lines[row_index])
        self.assertEqual(len(cells), 5)
        cells[2] += ", WP10-MISSING-SOURCE"
        lines[row_index] = self._render_row(cells)
        self._write_lines(LEDGER, lines)
        self._assert_only_issue("UNKNOWN_CHANGE_SOURCE", LEDGER)

    def test_stale_official_provider_source_is_rejected(self):
        self._set_source_field("OSD-REG-2026", "Retrieved", "2026-05-25")
        self._assert_only_issue("STALE_PROVIDER_SOURCE", LEDGER)

    def test_unresolved_local_provider_citation_is_rejected(self):
        self._append(OSD_PROFILE, "\nMutation fixture: `[OSD-TEST-MISSING-ALIAS]`\n")
        self._assert_only_issue("UNRESOLVED_PROVIDER_CITATION", OSD_PROFILE)

    def test_foreign_provider_citation_is_rejected(self):
        self._append(OSD_PROFILE, "\nMutation fixture: `[G-MODEL-A]`\n")
        self._assert_only_issue("FOREIGN_PROVIDER_CITATION", OSD_PROFILE)

    def test_nonsequential_acceptance_ids_are_rejected(self):
        lines = self._read(ACCEPTANCE).splitlines()
        matches = [
            index for index, line in enumerate(lines) if line.startswith("| R02 |")
        ]
        self.assertEqual(len(matches), 1, "fixture drift: expected one R02 row")
        cells = validate_release._row_cells(lines[matches[0]])
        cells[0] = "R03"
        lines[matches[0]] = self._render_row(cells)
        self._write_lines(ACCEPTANCE, lines)
        self._assert_only_issue("NONSEQUENTIAL_ACCEPTANCE_IDS", ACCEPTANCE)

    def test_noncanonical_acceptance_id_is_rejected(self):
        self._replace_once(ACCEPTANCE, "| R01 |", "| R1 |")
        self._assert_only_issue("NONSEQUENTIAL_ACCEPTANCE_IDS", ACCEPTANCE)

    def test_missing_legacy_acceptance_case_is_rejected(self):
        lines = self._read(ACCEPTANCE).splitlines()
        matches = [
            index for index, line in enumerate(lines) if line.startswith("| R137 |")
        ]
        self.assertEqual(len(matches), 1, "fixture drift: expected one R137 row")
        del lines[matches[0]]
        self._write_lines(ACCEPTANCE, lines)
        self._assert_only_issue("NONSEQUENTIAL_ACCEPTANCE_IDS", ACCEPTANCE)

    def test_acceptance_header_schema_is_rejected(self):
        lines = self._read(ACCEPTANCE).splitlines()
        matches = [
            index for index, line in enumerate(lines) if line.startswith("| ID |")
        ]
        self.assertEqual(len(matches), 1, "fixture drift: expected one acceptance header")
        cells = validate_release._row_cells(lines[matches[0]])
        self.assertEqual(len(cells), 6)
        cells.append("Unexpected")
        lines[matches[0]] = self._render_row(cells)
        self._write_lines(ACCEPTANCE, lines)
        self._assert_only_issue("ACCEPTANCE_SCHEMA", ACCEPTANCE)

    def test_renamed_acceptance_header_is_rejected(self):
        lines = self._read(ACCEPTANCE).splitlines()
        matches = [
            index for index, line in enumerate(lines) if line.startswith("| ID |")
        ]
        self.assertEqual(len(matches), 1, "fixture drift: expected one acceptance header")
        cells = validate_release._row_cells(lines[matches[0]])
        self.assertEqual(len(cells), 6)
        cells[1] = "Request"
        lines[matches[0]] = self._render_row(cells)
        self._write_lines(ACCEPTANCE, lines)
        self._assert_only_issue("ACCEPTANCE_SCHEMA", ACCEPTANCE)

    def test_acceptance_row_schema_is_rejected(self):
        lines = self._read(ACCEPTANCE).splitlines()
        matches = [
            index for index, line in enumerate(lines) if line.startswith("| R01 |")
        ]
        self.assertEqual(len(matches), 1, "fixture drift: expected one R01 row")
        cells = validate_release._row_cells(lines[matches[0]])
        self.assertEqual(len(cells), 6)
        cells.append("Unexpected")
        lines[matches[0]] = self._render_row(cells)
        self._write_lines(ACCEPTANCE, lines)
        self._assert_only_issue("ACCEPTANCE_COLUMNS", ACCEPTANCE)

    def test_preserved_1_0_release_accepts_independent_staged_research_dates(self):
        # Reconstruct the historical active ledger: step-4 language records are
        # integrated development sources, not part of the 1.0.0 snapshot.
        # Their later claim-change entries also belong to the development ledger.
        self._write(LEDGER, "\n".join(
            line for line in self._read(LEDGER).splitlines()
            if not line.startswith("| LANG-")
            and not re.match(r"^\| 2026-10-\d{2} \| 2\.0\.0-dev\.\d+ \|", line)
        ) + "\n")
        lines, row_index = self._first_table_data_row(LEDGER, "## Claim change log")
        cells = validate_release._row_cells(lines[row_index])
        cells[2] = "CEFR-2020"
        lines[row_index] = self._render_row(cells)
        self._write_lines(LEDGER, lines)
        self._set_current_version("1.0.0", snapshot="2026-08-26")
        issues = self._issues()
        self.assertEqual(issues, [], [issue.as_dict() for issue in issues])

    def test_prerelease_and_build_metadata_have_semver_lifecycle(self):
        for version in ("2.0.0-dev.1", "2.0.0-rc.0+review.001", "2.0.0-dev.01a", "2.0.0+build.001"):
            with self.subTest(version=version):
                self._set_current_version(version)
                if validate_release.Version.parse(version).stable:
                    self._complete_evidence(version)
                issues = self._issues()
                self.assertEqual(issues, [], [issue.as_dict() for issue in issues])

    def test_invalid_semver_identifiers_are_rejected(self):
        for version in ("02.0.0", "2.00.0", "2.0.00", "2.0.0-dev.01", "2.0.0-00",
                        "2.0.0-dev..1", "2.0.0-", "2.0.0+", "2.0.0+build..1", "2.0.0-dev_1"):
            with self.subTest(version=version):
                self._set_current_version(version, state="Development")
                self._assert_has_issue("INVALID_VERSION_FILE", "VERSION")

    def test_development_version_cannot_claim_stable_release_state(self):
        self._set_current_version("2.0.0-dev.1", state="Complete")
        self._assert_has_issue("RELEASE_STATE_MISMATCH", LEDGER)

    def test_development_still_requires_legacy_quality_gates(self):
        self._set_current_version("2.0.0-dev.1")
        (self.repo / "tests/test_validate_release.py").unlink()
        self._assert_has_issue("MISSING_RELEASE_TESTS", "tests/test_validate_release.py")

    def test_2_x_cannot_bypass_required_profile_resources(self):
        self._set_current_version("2.0.0-dev.1")
        (self.repo / PAPER_PROFILE).unlink()
        self._assert_has_issue("MISSING_FILE", PAPER_PROFILE)

    def test_2_x_cannot_bypass_testdaf_source_records(self):
        self._set_current_version("2.0.0-dev.1")
        (self.repo / TD_LEDGER).unlink()
        self._assert_has_issue("MISSING_FILE", TD_LEDGER)

    def test_2_x_stable_needs_its_own_complete_release_evidence(self):
        self._set_current_version("2.0.0")
        (self.repo / "references/release-evidence-2.0.0.md").unlink(missing_ok=True)
        self._assert_has_issue("MISSING_FILE", "references/release-evidence-2.0.0.md")

    def test_stable_candidate_has_no_evidence_escape(self):
        self._set_current_version("2.0.0", state="Candidate")
        (self.repo / "references/release-evidence-2.0.0.md").unlink(missing_ok=True)
        self._assert_has_issue("MISSING_FILE", "references/release-evidence-2.0.0.md")

    def test_complete_stable_evidence_passes_for_later_majors(self):
        for version in ("2.0.0", "3.1.0"):
            with self.subTest(version=version):
                self._set_current_version(version)
                self._complete_evidence(version)
                issues = self._issues()
                self.assertEqual(issues, [], [issue.as_dict() for issue in issues])

    def test_2_x_preserves_original_1_0_attestation(self):
        self._set_current_version("2.0.0-dev.1")
        (self.repo / validate_release.LEGACY_EVIDENCE).unlink()
        self._assert_has_issue("MISSING_FILE", validate_release.LEGACY_EVIDENCE)

    def test_missing_release_stream_cannot_be_replaced_by_another_stream(self):
        self._set_current_version("2.0.0")
        path = self._complete_evidence()
        self._replace_once(path, "| Independent behavioural tests |", "| Deterministic checks |")
        self._assert_has_issue("RELEASE_STREAMS_MISMATCH", path)
        self._assert_has_issue("DUPLICATE_RELEASE_STREAM", path)

    def test_failed_release_stream_blocks_stable_candidate(self):
        self._set_current_version("2.0.0", state="Candidate")
        path = self._complete_evidence()
        self._replace_once(path, "| Skill-package validation | PASS |", "| Skill-package validation | FAIL |")
        self._assert_only_issue("INCOMPLETE_RELEASE_GATE", path)

    def test_empty_release_stream_evidence_blocks_release(self):
        self._set_current_version("2.0.0")
        path = self._complete_evidence()
        lines = self._read(path).splitlines()
        index = next(index for index, line in enumerate(lines) if line.startswith("| Live-source review |"))
        cells = validate_release._row_cells(lines[index])
        cells[2] = ""
        lines[index] = self._render_row(cells)
        self._write_lines(path, lines)
        self._assert_only_issue("INCOMPLETE_RELEASE_GATE", path)

    def test_release_evidence_cannot_attest_a_different_version(self):
        self._set_current_version("2.0.0")
        path = self._complete_evidence()
        self._replace_once(path, "| Version | 2.0.0 |", "| Version | 1.0.0 |")
        self._assert_only_issue("RELEASE_EVIDENCE_MISMATCH", path)

    def test_short_candidate_commit_is_insufficient_provenance(self):
        self._set_current_version("2.0.0")
        path = self._complete_evidence()
        self._replace_once(path, "`" + "a" * 40 + "`", "`aaaaaaa`")
        self._assert_only_issue("INVALID_CANDIDATE_COMMIT", path)

    def test_unknown_testdaf_citation_is_rejected(self):
        self._set_current_version("2.0.0-dev.1")
        self._append(DIGITAL_PROFILE, "\nUnknown citation [TD-D-999].\n")
        self._assert_only_issue("UNRESOLVED_LEDGER_CITATION", DIGITAL_PROFILE)

    def test_testdaf_formats_remain_isolated(self):
        self._set_current_version("2.0.0-dev.1")
        self._append(DIGITAL_PROFILE, "\nImported paper rule [TD-P-01].\n")
        self._assert_only_issue("FOREIGN_PROVIDER_CITATION", DIGITAL_PROFILE)

    def test_legacy_provider_cannot_import_testdaf_rules(self):
        self._set_current_version("2.0.0-dev.1")
        self._append(OSD_PROFILE, "\nImported TestDaF rule `[TD-D-01]`.\n")
        self._assert_only_issue("FOREIGN_PROVIDER_CITATION", OSD_PROFILE)

    def test_testdaf_source_ids_must_be_unique(self):
        self._set_current_version("2.0.0-dev.1")
        lines = self._read(TD_LEDGER).splitlines()
        source = next(line for line in lines if line.startswith("| TD-D-01 |"))
        index = lines.index(source)
        lines.insert(index, source)
        self._write_lines(TD_LEDGER, lines)
        self._assert_only_issue("DUPLICATE_SOURCE_ID", TD_LEDGER)

    def test_testdaf_research_sources_cannot_escape_freshness(self):
        self._set_current_version("2.0.0-dev.1")
        self._set_source_field("TD-D-01", "Retrieved", (AS_OF - dt.timedelta(days=93)).isoformat(), TD_LEDGER)
        self._assert_only_issue("STALE_PROVIDER_SOURCE", TD_LEDGER)

    def test_testdaf_control_sources_cannot_be_retired_while_profile_remains(self):
        original = self._read(TD_LEDGER)
        for source_id in ("TD-D-01", "TD-D-02", "TD-P-01", "TD-P-02"):
            for status in ("Unresolved", "Superseded by replacement pending profile migration"):
                with self.subTest(source=source_id, status=status):
                    self._write(TD_LEDGER, original)
                    self._set_source_field(source_id, "Retrieved", (AS_OF - dt.timedelta(days=93)).isoformat(), TD_LEDGER)
                    self._set_source_field(source_id, "Status", status, TD_LEDGER)
                    self._assert_only_issue("INACTIVE_TESTDAF_CONTROL_SOURCE", TD_LEDGER)

    def test_testdaf_unresolved_noncontrolling_media_keeps_its_access_limit(self):
        self._set_source_field("TD-P-A01", "Status", "Unresolved; audio access unavailable", TD_LEDGER)
        self._set_source_field("TD-P-A01", "Retrieved", (AS_OF - dt.timedelta(days=93)).isoformat(), TD_LEDGER)
        self.assertEqual(self._issues(), [])

    def test_provider_freshness_includes_exact_92_day_boundary(self):
        self._set_current_version("2.0.0-dev.1")
        self._set_source_field("TD-D-01", "Retrieved", (AS_OF - dt.timedelta(days=92)).isoformat(), TD_LEDGER)
        issues = self._issues()
        self.assertEqual(issues, [], [issue.as_dict() for issue in issues])

    def test_global_date_cannot_freshen_stale_legacy_sources(self):
        self._set_current_version("2.0.0-dev.1")
        self._set_source_field("OSD-REG-2026", "Retrieved", "2026-07-06")
        self._assert_only_issue("STALE_PROVIDER_SOURCE", LEDGER)

    def test_provider_source_cannot_postdate_its_profile(self):
        self._set_current_version("2.0.0-dev.1")
        self._set_source_field("TD-D-01", "Retrieved", "2026-10-06", TD_LEDGER)
        self._assert_only_issue("SOURCE_AFTER_SNAPSHOT", TD_LEDGER)

    def test_registry_date_cannot_relabel_unreviewed_profile(self):
        self._set_current_version("2.0.0-dev.1")
        self._set_profile_field("testdaf-digital", "Snapshot", "2026-10-07")
        self._assert_only_issue("PROFILE_SNAPSHOT_MISMATCH", DIGITAL_PROFILE)

    def test_testdaf_profiles_can_have_independent_review_dates(self):
        self._set_current_version("2.0.0-dev.1")
        self._replace_once(PAPER_PROFILE, "Verified on **2026-10-05**", "Verified on **2026-10-06**")
        self._set_profile_field("testdaf-paper", "Snapshot", "2026-10-06")
        issues = self._issues()
        self.assertEqual(issues, [], [issue.as_dict() for issue in issues])

    def test_legacy_scorer_still_must_match_its_own_profiles(self):
        self._set_current_version("2.0.0-dev.1")
        current = re.search(r'^SNAPSHOT_DATE = "([^"]+)"', self._read("scripts/score_b2.py"), re.MULTILINE).group(1)
        self._replace_once("scripts/score_b2.py", f'SNAPSHOT_DATE = "{current}"',
                           'SNAPSHOT_DATE = "2026-10-07"')
        self._assert_has_issue("SCORER_SNAPSHOT_MISMATCH", "scripts/score_b2.py")

    def test_profile_registry_cannot_drop_a_format(self):
        self._set_current_version("2.0.0-dev.1")
        lines = [line for line in self._read(LEDGER).splitlines() if not line.startswith("| testdaf-paper |")]
        self._write_lines(LEDGER, lines)
        self._assert_only_issue("MISSING_PROFILE", LEDGER)

    def test_future_integration_date_cannot_claim_completed_work(self):
        self._set_current_version("2.0.0-dev.1", snapshot=(AS_OF + dt.timedelta(days=1)).isoformat())
        self._assert_only_issue("SNAPSHOT_FROM_FUTURE", LEDGER)

    def test_empty_historical_attestation_does_not_preserve_evidence(self):
        self._set_current_version("2.0.0-dev.1")
        for text in ("", " \n\t"):
            with self.subTest(content=repr(text)):
                self._write(validate_release.LEGACY_EVIDENCE, text)
                self._assert_only_issue("INVALID_LEGACY_EVIDENCE", validate_release.LEGACY_EVIDENCE)

    def test_placeholder_evidence_cannot_complete_a_stable_stream(self):
        self._set_current_version("2.0.0")
        path = self._complete_evidence()
        lines = self._read(path).splitlines()
        index = next(index for index, line in enumerate(lines) if line.startswith("| Independent behavioural tests |"))
        cells = validate_release._row_cells(lines[index])
        cells[2] = "Pending"
        lines[index] = self._render_row(cells)
        self._write_lines(path, lines)
        self._assert_only_issue("INCOMPLETE_RELEASE_GATE", path)

    def test_empty_current_attestation_blocks_stable_release(self):
        self._set_current_version("2.0.0")
        path = self._complete_evidence()
        self._write(path, " \n")
        self._assert_only_issue("INVALID_RELEASE_EVIDENCE", path)

    def test_advanced_live_pages_require_the_documented_review_cycle(self):
        self._set_current_version("2.0.0-dev.1")
        path = "references/cefr-c1-c2-standard.md"
        lines = self._read(path).splitlines()
        index = next(index for index, line in enumerate(lines) if line.startswith("| ADV-COE-GLOBAL |"))
        cells = validate_release._row_cells(lines[index])
        cells[3] = "2026-07-06"
        lines[index] = self._render_row(cells)
        self._write_lines(path, lines)
        self._assert_only_issue("STALE_ADVANCED_SOURCE", path)

    def _reading_provider_source(self):
        for line in self._read(READING_LEDGER).splitlines():
            if line.startswith("| READ-D-"):
                cells = validate_release._row_cells(line)
                if "official" in cells[1].casefold():
                    return cells[0]
        self.fail("fixture drift: no official digital reading source")

    def test_reading_coverage_cannot_drop_a_type(self):
        self._write(READING_INDEX, "\n".join(
            line for line in self._read(READING_INDEX).splitlines()
            if not line.startswith("| D7 |")
        ) + "\n")
        self._assert_only_issue("MISSING_READING_TASK", READING_INDEX)

    def test_reading_route_cannot_mix_formats(self):
        lines, index = self._first_table_data_row(READING_INDEX, "### TestDaF reading coverage")
        cells = validate_release._row_cells(lines[index])
        cells[3] = "references/testdaf-reading-paper.md"
        lines[index] = self._render_row(cells)
        self._write_lines(READING_INDEX, lines)
        self._assert_only_issue("READING_ROUTE_MISMATCH", READING_INDEX)

    def test_reading_format_cannot_relabel_a_type(self):
        lines, index = self._first_table_data_row(READING_INDEX, "### TestDaF reading coverage")
        cells = validate_release._row_cells(lines[index])
        cells[1] = "Paper"
        lines[index] = self._render_row(cells)
        self._write_lines(READING_INDEX, lines)
        self._assert_only_issue("READING_FORMAT_MISMATCH", READING_INDEX)

    def test_reading_key_section_cannot_be_omitted(self):
        path = "references/academic-reading-keys.md"
        self._replace_once(path, "## D4 —", "## X4 —")
        self._assert_only_issue("MISSING_READING_TASK_SECTION", path)

    def test_reading_citation_must_resolve(self):
        path = "references/testdaf-reading-digital.md"
        self._append(path, "\nUnsupported citation [READ-D-UNKNOWN].\n")
        self._assert_only_issue("UNRESOLVED_READING_CITATION", path)

    def test_empty_reading_evidence_does_not_enable_the_route(self):
        for text in ("", " \n\t"):
            with self.subTest(content=repr(text)):
                self._write(READING_LEDGER, text)
                self._assert_has_issue("EMPTY_READING_LEDGER", READING_LEDGER)

    def test_empty_reading_keys_do_not_count_as_task_coverage(self):
        path = "references/academic-reading-keys.md"
        for text in ("", " \n\t"):
            with self.subTest(content=repr(text)):
                self._write(path, text)
                self._assert_has_issue("MISSING_READING_TASK_SECTION", path)

    def test_header_only_reading_ledger_is_empty(self):
        source = self._read(READING_LEDGER)
        self._write(READING_LEDGER, "\n".join(
            line for line in source.splitlines() if not line.startswith("| READ-")
        ) + "\n")
        self._assert_has_issue("EMPTY_READING_LEDGER", READING_LEDGER)

    def test_heading_only_reading_resources_cannot_pass_coverage(self):
        for path in ("references/testdaf-reading-digital.md",
                     "references/academic-reading-practice.md",
                     "references/academic-reading-keys.md"):
            original = self._read(path)
            with self.subTest(resource=path):
                headings = re.findall(r"^## (?:D[1-7]|P[1-3])\s+—[^\n]*$", original, re.MULTILINE)
                self.assertTrue(headings)
                self._write(path, "\n\n".join(headings) + "\n")
                self._assert_has_issue("EMPTY_READING_TASK_SECTION", path)
                self._write(path, original)

    def test_reading_citation_locators_and_groups_must_resolve(self):
        for path, citation in (("references/testdaf-reading-digital.md", "[READ-D-UNKNOWN p. 4]"),
                               (READING_INDEX, "[READ-D-UNKNOWN; READ-P-UNKNOWN]"),
                               ("references/receptive-diagnostics.md", "[READ-R-UNKNOWN p. 4]")):
            original = self._read(path)
            with self.subTest(citation=citation):
                self._append(path, f"\nUnsupported citation {citation}.\n")
                self._assert_has_issue("UNRESOLVED_READING_CITATION", path)
                self._write(path, original)

    def test_reading_graphic_requires_a_valid_svg_root(self):
        path = "assets/testdaf-reading-d7.svg"
        for text in ("", " \n\t", "<not-svg />", "<svg>"):
            with self.subTest(content=repr(text)):
                self._write(path, text)
                self._assert_only_issue("INVALID_READING_GRAPHIC", path)

    def test_reading_namespace_freshness_does_not_depend_on_issuer_punctuation(self):
        source_id = self._reading_provider_source()
        self._set_source_field(source_id, "Issuer", "g.a.s.t", READING_LEDGER)
        self._set_source_field(source_id, "Retrieved",
                               (AS_OF - dt.timedelta(days=93)).isoformat(), READING_LEDGER)
        self._assert_only_issue("STALE_PROVIDER_SOURCE", READING_LEDGER)

    def test_reading_source_ids_must_be_unique(self):
        source_id = self._reading_provider_source()
        lines = self._read(READING_LEDGER).splitlines()
        index = next(i for i, line in enumerate(lines) if line.startswith(f"| {source_id} |"))
        lines.insert(index, lines[index])
        self._write_lines(READING_LEDGER, lines)
        self._assert_only_issue("DUPLICATE_SOURCE_ID", READING_LEDGER)

    def test_reading_review_cannot_come_from_the_future(self):
        source = self._read(READING_LEDGER)
        source = re.sub(r"^Reading review:.*$", f"Reading review: **{(AS_OF + dt.timedelta(days=1)).isoformat()}**",
                        source, count=1, flags=re.MULTILINE)
        self._write(READING_LEDGER, source)
        self._assert_only_issue("READING_SNAPSHOT_FROM_FUTURE", READING_LEDGER)

    def test_reading_sources_cannot_postdate_their_own_review(self):
        self._set_source_field(self._reading_provider_source(), "Retrieved",
                               (AS_OF + dt.timedelta(days=1)).isoformat(), READING_LEDGER)
        self._assert_has_issue("SOURCE_AFTER_SNAPSHOT", READING_LEDGER)
        self._assert_has_issue("SOURCE_FROM_FUTURE", READING_LEDGER)

    def test_reading_sources_have_the_same_92_day_maximum(self):
        self._set_source_field(self._reading_provider_source(), "Retrieved",
                               (AS_OF - dt.timedelta(days=93)).isoformat(), READING_LEDGER)
        self._assert_only_issue("STALE_PROVIDER_SOURCE", READING_LEDGER)

    def test_reading_source_exact_92_day_boundary_is_allowed(self):
        self._set_source_field(self._reading_provider_source(), "Retrieved",
                               (AS_OF - dt.timedelta(days=92)).isoformat(), READING_LEDGER)
        issues = self._issues()
        self.assertEqual(issues, [], [issue.as_dict() for issue in issues])

    def _listening_provider_source(self):
        for line in self._read(LISTENING_LEDGER).splitlines():
            if line.startswith("| LIST-D-"):
                cells = validate_release._row_cells(line)
                if "official" in cells[1].casefold():
                    return cells[0]
        self.fail("fixture drift: no official digital listening source")

    def test_listening_coverage_cannot_drop_a_type(self):
        self._write(LISTENING_INDEX, "\n".join(
            line for line in self._read(LISTENING_INDEX).splitlines()
            if not line.startswith("| D7 |")
        ) + "\n")
        self._assert_only_issue("MISSING_LISTENING_TASK", LISTENING_INDEX)

    def test_listening_coverage_cannot_duplicate_a_type(self):
        lines, index = self._first_table_data_row(LISTENING_INDEX, "### TestDaF listening coverage")
        lines.insert(index, lines[index])
        self._write_lines(LISTENING_INDEX, lines)
        self._assert_only_issue("DUPLICATE_LISTENING_TASK", LISTENING_INDEX)

    def test_listening_format_cannot_relabel_a_type(self):
        lines, index = self._first_table_data_row(LISTENING_INDEX, "### TestDaF listening coverage")
        cells = validate_release._row_cells(lines[index])
        cells[1] = "Paper"
        lines[index] = self._render_row(cells)
        self._write_lines(LISTENING_INDEX, lines)
        self._assert_only_issue("LISTENING_FORMAT_MISMATCH", LISTENING_INDEX)

    def test_listening_route_cannot_mix_formats_or_expose_keys_as_stimuli(self):
        for column, bad_route in ((3, "references/testdaf-listening-paper.md"),
                                  (5, "references/academic-listening-keys.md")):
            original = self._read(LISTENING_INDEX)
            with self.subTest(column=column):
                lines, index = self._first_table_data_row(LISTENING_INDEX, "### TestDaF listening coverage")
                cells = validate_release._row_cells(lines[index])
                cells[column] = bad_route
                lines[index] = self._render_row(cells)
                self._write_lines(LISTENING_INDEX, lines)
                self._assert_only_issue("LISTENING_ROUTE_MISMATCH", LISTENING_INDEX)
                self._write(LISTENING_INDEX, original)

    def test_listening_key_or_private_script_section_cannot_be_omitted(self):
        for path in ("references/academic-listening-keys.md",
                     "references/original-listening-stimuli.md"):
            with self.subTest(resource=path):
                self._replace_once(path, "## D4 —", "## X4 —")
                self._assert_has_issue("MISSING_LISTENING_TASK_SECTION", path)

    def test_heading_only_listening_resources_cannot_pass_coverage(self):
        for path in ("references/testdaf-listening-digital.md",
                     "references/academic-listening-practice.md",
                     "references/original-listening-stimuli.md",
                     "references/academic-listening-keys.md"):
            original = self._read(path)
            with self.subTest(resource=path):
                headings = re.findall(r"^## (?:D[1-7]|P[1-3])\s+—[^\n]*$", original, re.MULTILINE)
                self.assertTrue(headings)
                self._write(path, "\n\n".join(headings) + "\n")
                self._assert_has_issue("EMPTY_LISTENING_TASK_SECTION", path)
                self._write(path, original)

    def test_empty_listening_keys_do_not_count_as_coverage(self):
        path = "references/academic-listening-keys.md"
        self._write(path, " \n\t")
        self._assert_has_issue("MISSING_LISTENING_TASK_SECTION", path)

    def test_commented_listening_sections_do_not_count_as_active_coverage(self):
        for path in ("references/original-listening-stimuli.md",
                     "references/academic-listening-keys.md"):
            original = self._read(path)
            with self.subTest(resource=path):
                self._write(path, "<!--\n" + original + "\n-->\n")
                self._assert_has_issue("MISSING_LISTENING_TASK_SECTION", path)
                self._write(path, original)

    def test_synthetic_listening_bundle_cannot_claim_verified_media(self):
        lines, index = self._first_table_data_row(LISTENING_INDEX, "### TestDaF listening coverage")
        cells = validate_release._row_cells(lines[index])
        cells[7] = "Verified audio"
        lines[index] = self._render_row(cells)
        self._write_lines(LISTENING_INDEX, lines)
        self._assert_only_issue("UNVERIFIED_LISTENING_MEDIA", LISTENING_INDEX)

    def test_listening_video_task_must_disclose_the_modality(self):
        row_start = "| D4 | Digital | Aussagen Personen zuordnen |"
        row = next(line for line in self._read(LISTENING_INDEX).splitlines() if line.startswith(row_start))
        self._replace_once(LISTENING_INDEX, row, row.replace(" video (audio fallback)", ""))
        self._assert_only_issue("UNVERIFIED_LISTENING_MEDIA", LISTENING_INDEX)

    def test_rendered_listening_video_requires_the_video_file(self):
        video = "assets/testdaf-listening-video/d4.mp4"
        (self.repo / video).unlink()
        self._assert_has_issue("MISSING_LISTENING_VIDEO", video)
        self._assert_has_issue("MISSING_PRACTICE_MEDIA", video)
        self._assert_has_issue("BROKEN_LOCAL_LINK", "assets/testdaf-digital-practice/start.md")

    def test_changed_practice_video_is_rejected(self):
        video = "assets/testdaf-listening-video/d5.mp4"
        clip = (self.repo / video).read_bytes()
        (self.repo / video).write_bytes(clip[:-1] + bytes([clip[-1] ^ 1]))
        self._assert_only_issue("PRACTICE_MEDIA_HASH_MISMATCH", video)

    def test_rendered_listening_media_require_the_stimulus_and_any_voice_intro(self):
        stimulus = "assets/testdaf-listening-audio/p3.mp3"
        intro = "assets/testdaf-listening-audio/d2-voices.mp3"
        (self.repo / stimulus).unlink()
        (self.repo / intro).write_bytes(b"")
        self._assert_has_issue("MISSING_LISTENING_AUDIO", stimulus)
        self._assert_has_issue("MISSING_LISTENING_AUDIO", intro)

    def test_empty_listening_media_contract_cannot_enable_route(self):
        path = "references/listening-media-contract.md"
        self._write(path, " \n\t")
        self._assert_only_issue("EMPTY_LISTENING_MEDIA_CONTRACT", path)

    def test_listening_citation_locators_and_groups_must_resolve(self):
        for path, citation in (("references/testdaf-listening-digital.md", "[LIST-D-UNKNOWN p. 4]"),
                               (LISTENING_INDEX, "[LIST-D-UNKNOWN; LIST-P-UNKNOWN]"),
                               ("references/receptive-diagnostics.md", "[LIST-R-UNKNOWN p. 4]")):
            original = self._read(path)
            with self.subTest(citation=citation):
                self._append(path, f"\nUnsupported citation {citation}.\n")
                self._assert_has_issue("UNRESOLVED_LISTENING_CITATION", path)
                self._write(path, original)

    def test_empty_listening_ledger_cannot_enable_route(self):
        for text in ("", " \n\t"):
            with self.subTest(content=repr(text)):
                self._write(LISTENING_LEDGER, text)
                self._assert_has_issue("EMPTY_LISTENING_LEDGER", LISTENING_LEDGER)

    def test_header_only_listening_ledger_is_empty(self):
        self._write(LISTENING_LEDGER, "\n".join(
            line for line in self._read(LISTENING_LEDGER).splitlines()
            if not line.startswith("| LIST-")
        ) + "\n")
        self._assert_has_issue("EMPTY_LISTENING_LEDGER", LISTENING_LEDGER)

    def test_listening_source_ids_must_be_unique(self):
        source_id = self._listening_provider_source()
        lines = self._read(LISTENING_LEDGER).splitlines()
        index = next(i for i, line in enumerate(lines) if line.startswith(f"| {source_id} |"))
        lines.insert(index, lines[index])
        self._write_lines(LISTENING_LEDGER, lines)
        self._assert_only_issue("DUPLICATE_SOURCE_ID", LISTENING_LEDGER)

    def test_listening_source_cannot_duplicate_an_existing_reading_id(self):
        self._set_source_field(self._listening_provider_source(), "ID",
                               self._reading_provider_source(), LISTENING_LEDGER)
        self._assert_has_issue("DUPLICATE_SOURCE_ID", LISTENING_LEDGER)

    def test_listening_ledger_needs_its_own_review_date(self):
        self._replace_once(LISTENING_LEDGER, "Listening review:", "Historical review:")
        self._assert_has_issue("MISSING_LISTENING_SNAPSHOT", LISTENING_LEDGER)

    def test_listening_review_cannot_come_from_the_future(self):
        source = re.sub(r"^Listening review:.*$",
                        f"Listening review: **{(AS_OF + dt.timedelta(days=1)).isoformat()}**",
                        self._read(LISTENING_LEDGER), count=1, flags=re.MULTILINE)
        self._write(LISTENING_LEDGER, source)
        self._assert_only_issue("LISTENING_SNAPSHOT_FROM_FUTURE", LISTENING_LEDGER)

    def test_listening_sources_cannot_postdate_their_own_review(self):
        self._set_source_field(self._listening_provider_source(), "Retrieved",
                               (AS_OF + dt.timedelta(days=1)).isoformat(), LISTENING_LEDGER)
        self._assert_has_issue("SOURCE_AFTER_SNAPSHOT", LISTENING_LEDGER)
        self._assert_has_issue("SOURCE_FROM_FUTURE", LISTENING_LEDGER)

    def test_listening_namespace_freshness_ignores_issuer_punctuation(self):
        source_id = self._listening_provider_source()
        self._set_source_field(source_id, "Issuer", "g.a.s.t", LISTENING_LEDGER)
        self._set_source_field(source_id, "Retrieved",
                               (AS_OF - dt.timedelta(days=93)).isoformat(), LISTENING_LEDGER)
        self._assert_only_issue("STALE_PROVIDER_SOURCE", LISTENING_LEDGER)

    def test_listening_source_exact_92_day_boundary_is_allowed(self):
        self._set_source_field(self._listening_provider_source(), "Retrieved",
                               (AS_OF - dt.timedelta(days=92)).isoformat(), LISTENING_LEDGER)
        issues = self._issues()
        self.assertEqual(issues, [], [issue.as_dict() for issue in issues])

    def _writing_provider_source(self):
        return "WRITE-D-01"

    def test_writing_coverage_cannot_drop_a_type(self):
        self._write(WRITING_INDEX, "\n".join(line for line in self._read(WRITING_INDEX).splitlines()
                                            if not line.startswith("| D2 |")) + "\n")
        self._assert_only_issue("MISSING_WRITING_TASK", WRITING_INDEX)

    def test_writing_coverage_cannot_duplicate_a_type(self):
        lines, index = self._first_table_data_row(WRITING_INDEX, "### TestDaF writing coverage")
        lines.insert(index, lines[index])
        self._write_lines(WRITING_INDEX, lines)
        self._assert_only_issue("DUPLICATE_WRITING_TASK", WRITING_INDEX)

    def test_writing_format_cannot_relabel_a_type(self):
        lines, index = self._first_table_data_row(WRITING_INDEX, "### TestDaF writing coverage")
        cells = validate_release._row_cells(lines[index]); cells[1] = "Paper"
        lines[index] = self._render_row(cells)
        self._write_lines(WRITING_INDEX, lines)
        self._assert_only_issue("WRITING_FORMAT_MISMATCH", WRITING_INDEX)

    def test_writing_route_cannot_mix_formats_or_expose_guide_as_task(self):
        original = self._read(WRITING_INDEX)
        for column, route in ((3, "references/testdaf-writing-paper.md"),
                              (4, "references/academic-writing-coach-guide.md")):
            with self.subTest(column=column):
                lines, index = self._first_table_data_row(WRITING_INDEX, "### TestDaF writing coverage")
                cells = validate_release._row_cells(lines[index]); cells[column] = route
                lines[index] = self._render_row(cells)
                self._write_lines(WRITING_INDEX, lines)
                self._assert_only_issue("WRITING_ROUTE_MISMATCH", WRITING_INDEX)
                self._write(WRITING_INDEX, original)

    def test_writing_guide_cannot_omit_a_type(self):
        path = "references/academic-writing-coach-guide.md"
        self._replace_once(path, "## D2 —", "## X2 —")
        self._assert_only_issue("MISSING_WRITING_TASK_SECTION", path)

    def test_writing_heading_only_resources_cannot_pass(self):
        for path in ("references/testdaf-writing-digital.md", "references/academic-writing-practice.md",
                     "references/academic-writing-coach-guide.md"):
            original = self._read(path)
            with self.subTest(resource=path):
                headings = re.findall(r"^## (?:D[12]|P1)\s+—[^\n]*$", original, re.MULTILINE)
                self.assertTrue(headings)
                self._write(path, "\n\n".join(headings) + "\n")
                self._assert_has_issue("EMPTY_WRITING_TASK_SECTION", path)
                self._write(path, original)

    def test_commented_writing_resources_cannot_enable_coverage(self):
        for path in (WRITING_INDEX, "references/academic-writing-coach-guide.md"):
            original = self._read(path)
            with self.subTest(resource=path):
                self._write(path, "<!--\n" + original + "\n-->\n")
                code = "MISSING_WRITING_TASK" if path == WRITING_INDEX else "MISSING_WRITING_TASK_SECTION"
                self._assert_has_issue(code, path)
                self._write(path, original)

    def test_empty_writing_feedback_cannot_enable_route(self):
        path = "references/advanced-writing-feedback.md"
        self._write(path, " \n\t")
        self._assert_only_issue("EMPTY_WRITING_FEEDBACK_RESOURCE", path)

    def test_fenced_or_unclosed_comment_tasks_cannot_enable_writing(self):
        path = "references/academic-writing-practice.md"
        original = self._read(path)
        for text in ("```markdown\n" + original + "\n```\n", "~~~\n" + original + "\n~~~\n",
                     "<!--\n" + original, "```\n" + original):
            with self.subTest(content=text[:20]):
                self._write(path, text)
                self._assert_has_issue("MISSING_WRITING_TASK_SECTION", path)

    def test_writing_citations_with_locators_and_groups_must_resolve(self):
        for path, citation in (("references/testdaf-writing-digital.md", "[WRITE-D-UNKNOWN p. 4]"),
                               (WRITING_INDEX, "[WRITE-D-UNKNOWN; WRITE-P-UNKNOWN]"),
                               ("references/writing-evaluation-protocol.md", "[WRITE-R-UNKNOWN p. 4]")):
            original = self._read(path)
            with self.subTest(resource=path):
                self._append(path, f"\nUnsupported citation {citation}.\n")
                self._assert_has_issue("UNRESOLVED_WRITING_CITATION", path)
                self._write(path, original)

    def test_writing_graphic_needs_a_valid_svg(self):
        path = "assets/testdaf-writing-preferences.svg"
        for text in ("", "<not-svg />", "<svg>", '<svg xmlns="http://www.w3.org/2000/svg"/>'):
            with self.subTest(content=text):
                self._write(path, text)
                self._assert_only_issue("INVALID_WRITING_GRAPHIC", path)

    def test_empty_or_commented_writing_ledger_is_not_evidence(self):
        original = self._read(WRITING_LEDGER)
        for text in ("", " \n\t", "<!--\n" + original + "\n-->\n"):
            with self.subTest(content=text[:30]):
                self._write(WRITING_LEDGER, text)
                self._assert_has_issue("EMPTY_WRITING_LEDGER", WRITING_LEDGER)

    def test_header_only_writing_ledger_is_empty(self):
        self._write(WRITING_LEDGER, "\n".join(line for line in self._read(WRITING_LEDGER).splitlines()
                                             if not line.startswith("| WRITE-")) + "\n")
        self._assert_has_issue("EMPTY_WRITING_LEDGER", WRITING_LEDGER)

    def test_writing_review_needs_an_independent_date(self):
        self._replace_once(WRITING_LEDGER, "Writing review:", "Historical review:")
        self._assert_has_issue("MISSING_WRITING_SNAPSHOT", WRITING_LEDGER)

    def test_writing_review_cannot_be_from_future(self):
        source = re.sub(r"^Writing review:.*$",
                        f"Writing review: **{(AS_OF + dt.timedelta(days=1)).isoformat()}**",
                        self._read(WRITING_LEDGER), count=1, flags=re.MULTILINE)
        self._write(WRITING_LEDGER, source)
        self._assert_only_issue("WRITING_SNAPSHOT_FROM_FUTURE", WRITING_LEDGER)

    def test_writing_sources_cannot_postdate_their_review(self):
        self._set_source_field(self._writing_provider_source(), "Retrieved",
                               (AS_OF + dt.timedelta(days=1)).isoformat(), WRITING_LEDGER)
        self._assert_has_issue("SOURCE_AFTER_SNAPSHOT", WRITING_LEDGER)
        self._assert_has_issue("SOURCE_FROM_FUTURE", WRITING_LEDGER)

    def test_writing_source_ids_cannot_duplicate(self):
        lines, index = self._first_table_data_row(WRITING_LEDGER, "## Active source ledger")
        lines.insert(index, lines[index])
        self._write_lines(WRITING_LEDGER, lines)
        self._assert_only_issue("DUPLICATE_SOURCE_ID", WRITING_LEDGER)

    def test_writing_source_cannot_duplicate_a_listening_id(self):
        self._set_source_field(self._writing_provider_source(), "ID", "LIST-D-01", WRITING_LEDGER)
        self._assert_has_issue("DUPLICATE_SOURCE_ID", WRITING_LEDGER)

    def test_writing_namespace_freshness_ignores_issuer_punctuation(self):
        self._set_source_field(self._writing_provider_source(), "Issuer", "g.a.s.t", WRITING_LEDGER)
        self._set_source_field(self._writing_provider_source(), "Retrieved",
                               (AS_OF - dt.timedelta(days=93)).isoformat(), WRITING_LEDGER)
        self._assert_only_issue("STALE_PROVIDER_SOURCE", WRITING_LEDGER)

    def test_inactive_controlling_writing_source_cannot_escape_freshness(self):
        for status in ("Superseded", "Unresolved"):
            with self.subTest(status=status):
                self._set_source_field(self._writing_provider_source(), "Status", status, WRITING_LEDGER)
                self._set_source_field(self._writing_provider_source(), "Retrieved",
                                       (AS_OF - dt.timedelta(days=93)).isoformat(), WRITING_LEDGER)
                self._assert_has_issue("INACTIVE_WRITING_CONTROL_SOURCE", WRITING_LEDGER)

    def test_writing_source_exact_92_day_boundary_is_allowed(self):
        self._set_source_field(self._writing_provider_source(), "Retrieved",
                               (AS_OF - dt.timedelta(days=92)).isoformat(), WRITING_LEDGER)
        self.assertEqual(self._issues(), [])

    def test_speaking_coverage_cannot_drop_a_format_type(self):
        original = self._read(SPEAKING_INDEX)
        for task in ("D7", "P7"):
            with self.subTest(task=task):
                self._write(SPEAKING_INDEX, "\n".join(line for line in original.splitlines()
                                                    if not line.startswith(f"| {task} |")) + "\n")
                self._assert_only_issue("MISSING_SPEAKING_TASK", SPEAKING_INDEX)

    def test_speaking_coverage_cannot_duplicate_a_type(self):
        lines, index = self._first_table_data_row(SPEAKING_INDEX, "### TestDaF speaking coverage")
        lines.insert(index, lines[index])
        self._write_lines(SPEAKING_INDEX, lines)
        self._assert_only_issue("DUPLICATE_SPEAKING_TASK", SPEAKING_INDEX)

    def test_speaking_coverage_schema_and_rows_are_enforced(self):
        original = self._read(SPEAKING_INDEX)
        lines, index = self._first_table_data_row(SPEAKING_INDEX, "### TestDaF speaking coverage")
        cells = validate_release._row_cells(lines[index - 2])
        cells[-1] = "Evidence status"
        lines[index - 2] = self._render_row(cells)
        self._write_lines(SPEAKING_INDEX, lines)
        self._assert_only_issue("SPEAKING_COVERAGE_SCHEMA", SPEAKING_INDEX)
        self._write(SPEAKING_INDEX, original)
        lines, index = self._first_table_data_row(SPEAKING_INDEX, "### TestDaF speaking coverage")
        lines[index] = self._render_row(validate_release._row_cells(lines[index])[:-1])
        self._write_lines(SPEAKING_INDEX, lines)
        self._assert_has_issue("SPEAKING_COVERAGE_COLUMNS", SPEAKING_INDEX)

    def test_speaking_format_cannot_relabel_a_type(self):
        lines, index = self._first_table_data_row(SPEAKING_INDEX, "### TestDaF speaking coverage")
        cells = validate_release._row_cells(lines[index]); cells[1] = "Paper"
        lines[index] = self._render_row(cells)
        self._write_lines(SPEAKING_INDEX, lines)
        self._assert_only_issue("SPEAKING_FORMAT_MISMATCH", SPEAKING_INDEX)

    def test_speaking_routes_cannot_mix_formats_or_expose_private_inputs(self):
        original = self._read(SPEAKING_INDEX)
        for column, route in ((3, "references/testdaf-speaking-paper.md"),
                              (4, "references/academic-speaking-coach-guide.md"),
                              (5, "references/academic-speaking-coach-guide.md"),
                              (6, "references/academic-speaking-practice.md")):
            with self.subTest(column=column):
                self._write(SPEAKING_INDEX, original)
                lines, index = self._first_table_data_row(SPEAKING_INDEX, "### TestDaF speaking coverage")
                cells = validate_release._row_cells(lines[index]); cells[column] = route
                lines[index] = self._render_row(cells)
                self._write_lines(SPEAKING_INDEX, lines)
                self._assert_only_issue("SPEAKING_ROUTE_MISMATCH", SPEAKING_INDEX)

    def test_speaking_scripts_and_guidance_cannot_omit_a_type(self):
        for path in ("references/original-speaking-stimuli.md", "references/academic-speaking-coach-guide.md"):
            with self.subTest(resource=path):
                self._replace_once(path, "## P6 —", "## X6 —")
                self._assert_has_issue("MISSING_SPEAKING_TASK_SECTION", path)

    def test_heading_only_speaking_resources_cannot_enable_coverage(self):
        for path in ("references/testdaf-speaking-digital.md", "references/testdaf-speaking-paper.md",
                     "references/academic-speaking-practice.md", "references/original-speaking-stimuli.md",
                     "references/academic-speaking-coach-guide.md"):
            original = self._read(path)
            with self.subTest(resource=path):
                headings = re.findall(r"^## (?:D[1-7]|P[1-7])\s+—[^\n]*$", original, re.MULTILINE)
                self.assertTrue(headings)
                self._write(path, "\n\n".join(headings) + "\n")
                self._assert_has_issue("EMPTY_SPEAKING_TASK_SECTION", path)
                self._write(path, original)

    def test_hidden_speaking_index_cannot_enable_coverage(self):
        original = self._read(SPEAKING_INDEX)
        # The B2 body already contains triple-backtick blocks. A longer outer
        # fence keeps the entire index inactive instead of closing inside it.
        for text in ("<!--\n" + original + "\n-->\n", "````markdown\n" + original + "\n````\n"):
            with self.subTest(content=text[:20]):
                self._write(SPEAKING_INDEX, text)
                self._assert_has_issue("MISSING_SPEAKING_TASK", SPEAKING_INDEX)

    def test_fenced_or_unclosed_comment_speaking_tasks_are_inactive(self):
        path = "references/academic-speaking-practice.md"
        original = self._read(path)
        for text in ("```markdown\n" + original + "\n```\n", "~~~\n" + original + "\n~~~\n",
                     "<!--\n" + original, "```\n" + original):
            with self.subTest(content=text[:20]):
                self._write(path, text)
                self._assert_has_issue("MISSING_SPEAKING_TASK_SECTION", path)

    def test_missing_speaking_resource_cannot_enable_route(self):
        path = "references/original-speaking-stimuli.md"
        (self.repo / path).unlink()
        self._assert_has_issue("MISSING_FILE", path)

    def test_synthetic_speaking_media_cannot_be_labelled_verified(self):
        original = self._read(SPEAKING_INDEX)
        for media in ("Verified audio", "Recorded", ""):
            with self.subTest(media=media):
                self._write(SPEAKING_INDEX, original)
                lines, index = self._first_table_data_row(SPEAKING_INDEX, "### TestDaF speaking coverage")
                cells = validate_release._row_cells(lines[index]); cells[7] = media
                lines[index] = self._render_row(cells)
                self._write_lines(SPEAKING_INDEX, lines)
                self._assert_only_issue("UNVERIFIED_SPEAKING_MEDIA", SPEAKING_INDEX)

    def test_rendered_speaking_media_require_the_cue_and_any_source_clip(self):
        cue = "assets/testdaf-speaking-audio/p5-cue.mp3"
        source = "assets/testdaf-speaking-audio/d4-source.mp3"
        (self.repo / cue).unlink()
        (self.repo / source).write_bytes(b"")
        self._assert_has_issue("MISSING_SPEAKING_AUDIO", cue)
        self._assert_has_issue("MISSING_SPEAKING_AUDIO", source)

    def test_empty_or_hidden_speaking_control_and_research_are_rejected(self):
        for path, code in (("references/testdaf-speaking-control.md", "EMPTY_SPEAKING_CONTROL"),
                           ("references/advanced-speaking-feedback.md", "EMPTY_SPEAKING_FEEDBACK_RESOURCE"),
                           ("references/speaking-exam-protocol.md", "EMPTY_SPEAKING_PROVENANCE_PROTOCOL")):
            original = self._read(path)
            for text in (" \n\t", "# Guidance\n\n## Content\n", "<!--\n" + original,
                         "~~~\n" + original + "\n~~~\n"):
                with self.subTest(resource=path, content=text[:20]):
                    self._write(path, text)
                    self._assert_has_issue(code, path)
            self._write(path, original)

    def test_speaking_citations_with_groups_and_locators_must_resolve(self):
        for path, citation in (("references/testdaf-speaking-digital.md", "[SPEAK-D-UNKNOWN p. 4]"),
                               (SPEAKING_INDEX, "[SPEAK-D-UNKNOWN; SPEAK-P-UNKNOWN]"),
                               ("references/testdaf-speaking-control.md", "[SPEAK-R-UNKNOWN, table 2]")):
            original = self._read(path)
            with self.subTest(resource=path):
                self._append(path, f"\nUnsupported citation {citation}.\n")
                self._assert_has_issue("UNRESOLVED_SPEAKING_CITATION", path)
                self._write(path, original)

    def test_speaking_graphic_requires_marks_and_labels_in_valid_svg(self):
        path = "assets/testdaf-speaking-learning-spaces.svg"
        for text in ("", "<not-svg />", "<svg>", '<svg xmlns="http://www.w3.org/2000/svg"/>',
                     '<svg xmlns="http://www.w3.org/2000/svg"><text>Label</text></svg>',
                     '<svg xmlns="http://www.w3.org/2000/svg"><rect width="4" height="4"/></svg>'):
            with self.subTest(content=text):
                self._write(path, text)
                self._assert_only_issue("INVALID_SPEAKING_GRAPHIC", path)

    def test_empty_or_hidden_speaking_ledger_is_not_evidence(self):
        original = self._read(SPEAKING_LEDGER)
        for text in ("", " \n\t", "<!--\n" + original + "\n-->\n", "```\n" + original):
            with self.subTest(content=text[:25]):
                self._write(SPEAKING_LEDGER, text)
                self._assert_has_issue("EMPTY_SPEAKING_LEDGER", SPEAKING_LEDGER)

    def test_header_only_speaking_ledger_is_empty(self):
        self._write(SPEAKING_LEDGER, "\n".join(line for line in self._read(SPEAKING_LEDGER).splitlines()
                                             if not line.startswith("| SPEAK-")) + "\n")
        self._assert_has_issue("EMPTY_SPEAKING_LEDGER", SPEAKING_LEDGER)

    def test_speaking_review_needs_its_own_valid_date(self):
        original = self._read(SPEAKING_LEDGER)
        self._replace_once(SPEAKING_LEDGER, "Speaking review:", "Historical review:")
        self._assert_has_issue("MISSING_SPEAKING_SNAPSHOT", SPEAKING_LEDGER)
        self._write(SPEAKING_LEDGER, re.sub(r"^Speaking review:.*$", "Speaking review: **2026-02-30**",
                                          original, count=1, flags=re.MULTILINE))
        self._assert_has_issue("INVALID_SPEAKING_SNAPSHOT", SPEAKING_LEDGER)

    def test_speaking_review_cannot_be_from_future(self):
        self._write(SPEAKING_LEDGER, re.sub(r"^Speaking review:.*$",
                                           f"Speaking review: **{(AS_OF + dt.timedelta(days=1)).isoformat()}**",
                                           self._read(SPEAKING_LEDGER), count=1, flags=re.MULTILINE))
        self._assert_only_issue("SPEAKING_SNAPSHOT_FROM_FUTURE", SPEAKING_LEDGER)

    def test_speaking_sources_cannot_postdate_their_review(self):
        self._set_source_field("SPEAK-D-01", "Retrieved", (AS_OF + dt.timedelta(days=1)).isoformat(), SPEAKING_LEDGER)
        self._assert_has_issue("SOURCE_AFTER_SNAPSHOT", SPEAKING_LEDGER)
        self._assert_has_issue("SOURCE_FROM_FUTURE", SPEAKING_LEDGER)

    def test_speaking_source_ids_cannot_duplicate(self):
        lines, index = self._first_table_data_row(SPEAKING_LEDGER, "## Active source ledger")
        lines.insert(index, lines[index])
        self._write_lines(SPEAKING_LEDGER, lines)
        self._assert_only_issue("DUPLICATE_SOURCE_ID", SPEAKING_LEDGER)

    def test_speaking_source_cannot_duplicate_any_previous_ledger(self):
        original = self._read(SPEAKING_LEDGER)
        for previous in ("OSD-REG-2026", "TD-D-01", "ADV-CV-2020", "READ-D-01", "LIST-D-01", "WRITE-D-01"):
            with self.subTest(source=previous):
                self._write(SPEAKING_LEDGER, original)
                self._set_source_field("SPEAK-D-01", "ID", previous, SPEAKING_LEDGER)
                self._assert_has_issue("DUPLICATE_SOURCE_ID", SPEAKING_LEDGER)

    def test_speaking_namespace_freshness_ignores_issuer_punctuation(self):
        self._set_source_field("SPEAK-D-01", "Issuer", "g.a.s.t", SPEAKING_LEDGER)
        self._set_source_field("SPEAK-D-01", "Retrieved", (AS_OF - dt.timedelta(days=93)).isoformat(), SPEAKING_LEDGER)
        self._assert_only_issue("STALE_PROVIDER_SOURCE", SPEAKING_LEDGER)

    def test_inactive_controlling_speaking_sources_cannot_escape_freshness(self):
        original = self._read(SPEAKING_LEDGER)
        for source, status in (("SPEAK-D-01", "Superseded"), ("SPEAK-D-02", "Unresolved"),
                               ("SPEAK-P-01", "Superseded"), ("SPEAK-P-02", "Unresolved")):
            with self.subTest(source=source, status=status):
                self._write(SPEAKING_LEDGER, original)
                self._set_source_field(source, "Status", status, SPEAKING_LEDGER)
                self._set_source_field(source, "Retrieved", (AS_OF - dt.timedelta(days=93)).isoformat(), SPEAKING_LEDGER)
                self._assert_has_issue("INACTIVE_SPEAKING_CONTROL_SOURCE", SPEAKING_LEDGER)

    def test_speaking_exact_92_day_boundary_and_unresolved_provenance_are_allowed(self):
        self._set_source_field("SPEAK-D-01", "Retrieved", (AS_OF - dt.timedelta(days=92)).isoformat(), SPEAKING_LEDGER)
        lines = self._read(SPEAKING_LEDGER).splitlines()
        unresolved = [validate_release._row_cells(line)[0] for line in lines if line.startswith("| SPEAK-")
                      and validate_release._row_cells(line)[-1].casefold().startswith("unresolved")]
        self.assertTrue(unresolved, "fixture drift: unresolved access provenance must stay explicit")
        self._set_source_field(unresolved[0], "Retrieved", (AS_OF - dt.timedelta(days=93)).isoformat(), SPEAKING_LEDGER)
        self.assertEqual(self._issues(), [])

    def test_planning_bundle_requires_all_resources(self):
        for path in validate_release.PLAN_FILES:
            original = self._read(path)
            with self.subTest(resource=path):
                (self.repo / path).unlink()
                self._assert_has_issue("MISSING_FILE", path)
                self._write(path, original)

    def test_hidden_or_heading_only_planning_resources_are_inactive(self):
        for path in validate_release.PLAN_FILES:
            original = self._read(path)
            for text in ("# Planning\n\n## Content\n", "<!--\n" + original,
                         "````````markdown\n" + original + "\n````````\n"):
                with self.subTest(resource=path, content=text[:20]):
                    self._write(path, text)
                    self._assert_has_issue("EMPTY_PLAN_RESOURCE", path)
            self._write(path, original)

    def test_plan_states_must_be_unique_complete_and_ordered(self):
        original = self._read(PLAN_APPLICATION)
        for text in (original.replace("## P3 —", "## X3 —", 1),
                     original.replace("## P3 —", "## P2 —", 1),
                     original.replace("## P3 —", "## P8 —", 1)):
            with self.subTest(content=text[:20]):
                self._write(PLAN_APPLICATION, text)
                self._assert_has_issue("PLAN_STATE_SEQUENCE", PLAN_APPLICATION)

    def test_plan_states_require_active_content(self):
        original = self._read(PLAN_APPLICATION)
        for text in (re.sub(r"(^## P4[^\n]*\n).*?(?=^## |\Z)", r"\1\n### Empty\n",
                            original, count=1, flags=re.MULTILINE | re.DOTALL),
                     "<!--\n" + original, "~~~\n" + original + "\n~~~\n"):
            with self.subTest(content=text[:20]):
                self._write(PLAN_APPLICATION, text)
                code = "EMPTY_PLAN_STATE" if text.startswith("# ") else "PLAN_STATE_SEQUENCE"
                self._assert_has_issue(code, PLAN_APPLICATION)

    def test_plan_track_records_cannot_be_missing_duplicated_or_empty(self):
        original = self._read(PLAN_APPLICATION)
        lines, index = self._first_table_data_row(PLAN_APPLICATION, "### Advanced planning tracks")
        for mutation, code in (("missing", "MISSING_PLAN_TRACK"), ("duplicate", "DUPLICATE_PLAN_TRACK"),
                               ("unknown", "UNKNOWN_PLAN_TRACK"), ("empty", "EMPTY_PLAN_TRACK_FIELD")):
            with self.subTest(mutation=mutation):
                changed = lines[:]
                cells = validate_release._row_cells(changed[index])
                if mutation == "missing":
                    del changed[index]
                elif mutation == "duplicate":
                    changed.insert(index, changed[index])
                else:
                    cells[0 if mutation == "unknown" else 2] = "OTHER-TRACK" if mutation == "unknown" else ""
                    changed[index] = self._render_row(cells)
                self._write_lines(PLAN_APPLICATION, changed)
                self._assert_has_issue(code, PLAN_APPLICATION)
                self._write(PLAN_APPLICATION, original)

    def test_plan_track_schema_and_column_count_are_enforced(self):
        original = self._read(PLAN_APPLICATION)
        lines, index = self._first_table_data_row(PLAN_APPLICATION, "### Advanced planning tracks")
        for mutation, code in (("header", "PLAN_TRACK_SCHEMA"), ("row", "PLAN_TRACK_COLUMNS")):
            with self.subTest(mutation=mutation):
                changed = lines[:]
                row_index = index - 2 if mutation == "header" else index
                cells = validate_release._row_cells(changed[row_index])
                if mutation == "header":
                    cells[-1] = "Scope"
                else:
                    cells.pop()
                changed[row_index] = self._render_row(cells)
                self._write_lines(PLAN_APPLICATION, changed)
                self._assert_has_issue(code, PLAN_APPLICATION)
                self._write(PLAN_APPLICATION, original)

    def test_plan_section_records_cannot_be_missing_duplicated_or_empty(self):
        original = self._read(PLAN_APPLICATION)
        lines, index = self._first_table_data_row(PLAN_APPLICATION, "### Section evidence routes")
        for mutation, code in (("missing", "MISSING_PLAN_SECTION"), ("duplicate", "DUPLICATE_PLAN_SECTION"),
                               ("unknown", "UNKNOWN_PLAN_SECTION"), ("empty", "EMPTY_PLAN_SECTION_FIELD")):
            with self.subTest(mutation=mutation):
                changed = lines[:]
                cells = validate_release._row_cells(changed[index])
                if mutation == "missing":
                    del changed[index]
                elif mutation == "duplicate":
                    changed.insert(index, changed[index])
                else:
                    cells[0 if mutation == "unknown" else 3] = "Overall" if mutation == "unknown" else ""
                    changed[index] = self._render_row(cells)
                self._write_lines(PLAN_APPLICATION, changed)
                self._assert_has_issue(code, PLAN_APPLICATION)
                self._write(PLAN_APPLICATION, original)

    def test_plan_section_routes_cannot_substitute_b2_or_private_guides(self):
        original = self._read(PLAN_APPLICATION)
        lines, index = self._first_table_data_row(PLAN_APPLICATION, "### Section evidence routes")
        for column, route in ((1, "references/exam-osd-zb2.md"),
                              (1, "references/speaking-exam-protocol.md"),
                              (2, "references/academic-reading-keys.md")):
            with self.subTest(column=column, route=route):
                changed = lines[:]
                cells = validate_release._row_cells(changed[index]); cells[column] = route
                changed[index] = self._render_row(cells)
                self._write_lines(PLAN_APPLICATION, changed)
                self._assert_has_issue("PLAN_SECTION_ROUTE_MISMATCH", PLAN_APPLICATION)
                self._write(PLAN_APPLICATION, original)

    def test_plan_section_schema_and_column_count_are_enforced(self):
        original = self._read(PLAN_APPLICATION)
        lines, index = self._first_table_data_row(PLAN_APPLICATION, "### Section evidence routes")
        for mutation, code in (("header", "PLAN_SECTION_SCHEMA"), ("row", "PLAN_SECTION_COLUMNS")):
            with self.subTest(mutation=mutation):
                changed = lines[:]
                row_index = index - 2 if mutation == "header" else index
                cells = validate_release._row_cells(changed[row_index])
                if mutation == "header":
                    cells[-1] = "Evidence"
                else:
                    cells.pop()
                changed[row_index] = self._render_row(cells)
                self._write_lines(PLAN_APPLICATION, changed)
                self._assert_has_issue(code, PLAN_APPLICATION)
                self._write(PLAN_APPLICATION, original)

    def test_plan_examples_must_be_unique_complete_and_ordered(self):
        original = self._read(PLAN_EXAMPLES)
        for text in (original.replace("## E3 —", "## X3 —", 1),
                     original.replace("## E3 —", "## E2 —", 1),
                     original.replace("## E3 —", "## E5 —", 1)):
            with self.subTest(content=text[:20]):
                self._write(PLAN_EXAMPLES, text)
                self._assert_has_issue("PLAN_EXAMPLE_SEQUENCE", PLAN_EXAMPLES)

    def test_plan_examples_require_active_content(self):
        original = self._read(PLAN_EXAMPLES)
        for text in (re.sub(r"(^## E3[^\n]*\n).*?(?=^## |\Z)", r"\1\n### Empty\n",
                            original, count=1, flags=re.MULTILINE | re.DOTALL),
                     "<!--\n" + original, "~~~\n" + original + "\n~~~\n"):
            with self.subTest(content=text[:20]):
                self._write(PLAN_EXAMPLES, text)
                code = "EMPTY_PLAN_EXAMPLE" if text.startswith("# ") else "PLAN_EXAMPLE_SEQUENCE"
                self._assert_has_issue(code, PLAN_EXAMPLES)

    def test_plan_budget_markers_must_be_unique_and_nonnegative(self):
        original = self._read(PLAN_EXAMPLES)
        for mutation in ("missing", "duplicate", "negative", "zero"):
            with self.subTest(mutation=mutation):
                self._write(PLAN_EXAMPLES, original)
                if mutation == "zero":
                    self._set_plan_marker("E1", "Reliable capacity", 0)
                    code = "INVALID_PLAN_CAPACITY"
                elif mutation == "negative":
                    self._set_plan_marker("E1", "Optional total", -1)
                    code = "PLAN_BUDGET_MARKER"
                else:
                    marker = r"Reliable capacity:\s*\*\*\d+ minutes/week\*\*"
                    self._change_plan_case("E1", lambda body: re.sub(marker,
                        "" if mutation == "missing" else "Reliable capacity: **180 minutes/week**. Reliable capacity: **180 minutes/week**",
                        body, count=1))
                    code = "PLAN_BUDGET_MARKER"
                self._assert_has_issue(code, PLAN_EXAMPLES)

    def test_plan_block_minutes_status_and_fields_are_valid(self):
        original = self._read(PLAN_EXAMPLES)
        for field, value, code in (("Minutes", "0", "INVALID_PLAN_BLOCK_MINUTES"),
                                   ("Minutes", "-10", "INVALID_PLAN_BLOCK_MINUTES"),
                                   ("Minutes", "ten", "INVALID_PLAN_BLOCK_MINUTES"),
                                   ("Status", "extra", "INVALID_PLAN_BLOCK_STATUS"),
                                   ("Block", "", "EMPTY_PLAN_BLOCK_FIELD"),
                                   ("Purpose / evidence", "", "EMPTY_PLAN_BLOCK_FIELD"),
                                   ("Completion / follow-up", "", "EMPTY_PLAN_BLOCK_FIELD")):
            with self.subTest(field=field, value=value):
                self._write(PLAN_EXAMPLES, original)
                self._set_plan_block_field("E1", field, value)
                self._assert_has_issue(code, PLAN_EXAMPLES)

    def test_plan_core_and_optional_totals_match_rows(self):
        original = self._read(PLAN_EXAMPLES)
        for label in ("Core total", "Optional total"):
            with self.subTest(label=label):
                self._write(PLAN_EXAMPLES, original)
                self._set_plan_marker("E1", label, 1)
                self._assert_has_issue("PLAN_BUDGET_TOTAL_MISMATCH", PLAN_EXAMPLES)

    def test_plan_core_cannot_exceed_reliable_capacity(self):
        self._set_plan_marker("E1", "Reliable capacity", 179)
        self._assert_only_issue("PLAN_CORE_OVER_CAPACITY", PLAN_EXAMPLES)

    def test_shared_plan_blocks_cannot_be_counted_twice(self):
        self._set_plan_block_field("E1", "Block", "  e1   FIRST session  ", row_offset=1)
        self._assert_only_issue("DUPLICATE_PLAN_BLOCK", PLAN_EXAMPLES)

    def test_plan_budget_table_schema_rows_and_uniqueness_are_enforced(self):
        original = self._read(PLAN_EXAMPLES)
        header = "| Block | Minutes | Status | Purpose / evidence | Completion / follow-up |"
        for mutation, code in (("missing", "MISSING_PLAN_BUDGET_TABLE"), ("header", "PLAN_BUDGET_SCHEMA"),
                               ("row", "PLAN_BUDGET_COLUMNS"), ("separator", "MALFORMED_TABLE"),
                               ("duplicate", "DUPLICATE_PLAN_BUDGET_TABLE")):
            with self.subTest(mutation=mutation):
                self._write(PLAN_EXAMPLES, original)
                def transform(body):
                    lines = body.splitlines()
                    index = lines.index(header)
                    if mutation == "missing":
                        end = index
                        while end < len(lines) and lines[end].startswith("|"):
                            end += 1
                        del lines[index:end]
                    elif mutation == "header":
                        lines[index] = header.replace("Completion / follow-up", "Completion")
                    elif mutation == "row":
                        lines[index + 2] = self._render_row(validate_release._row_cells(lines[index + 2])[:-1])
                    elif mutation == "separator":
                        lines[index + 1] = "| broken | separator | row | is | invalid |"
                    else:
                        end = index
                        while end < len(lines) and lines[end].startswith("|"):
                            end += 1
                        lines[end:end] = ["", *lines[index:end]]
                    return "\n".join(lines) + "\n"
                self._change_plan_case("E1", transform)
                self._assert_has_issue(code, PLAN_EXAMPLES)

    def test_recovery_example_requires_a_recorded_capacity_reduction(self):
        original = self._read(PLAN_EXAMPLES)
        self._set_plan_marker("E5", "Previous capacity", 135)
        self._assert_only_issue("PLAN_RECOVERY_CAPACITY", PLAN_EXAMPLES)
        self._write(PLAN_EXAMPLES, original)
        self._change_plan_case("E5", lambda body: re.sub(r"Previous capacity:\s*\*\*\d+ minutes/week\*\*", "", body))
        self._assert_only_issue("PLAN_BUDGET_MARKER", PLAN_EXAMPLES)

    def test_plan_ledger_requires_active_source_records(self):
        original = self._read(PLAN_LEDGER)
        for text in ("", "<!--\n" + original, "~~~\n" + original + "\n~~~\n",
                     "\n".join(line for line in original.splitlines() if not line.startswith("| PLAN-"))):
            with self.subTest(content=text[:20]):
                self._write(PLAN_LEDGER, text)
                self._assert_has_issue("EMPTY_PLAN_LEDGER", PLAN_LEDGER)

    def test_plan_source_schema_and_column_count_are_enforced(self):
        original = self._read(PLAN_LEDGER)
        lines, index = self._first_table_data_row(PLAN_LEDGER, "## Active source ledger")
        for mutation, code in (("header", "SOURCE_LEDGER_SCHEMA"), ("row", "SOURCE_LEDGER_COLUMNS")):
            with self.subTest(mutation=mutation):
                changed = lines[:]
                row_index = index - 2 if mutation == "header" else index
                cells = validate_release._row_cells(changed[row_index])
                if mutation == "header":
                    cells[-1] = "Source state"
                else:
                    cells.pop()
                changed[row_index] = self._render_row(cells)
                self._write_lines(PLAN_LEDGER, changed)
                self._assert_has_issue(code, PLAN_LEDGER)
                self._write(PLAN_LEDGER, original)

    def test_plan_review_requires_its_own_valid_date(self):
        original = self._read(PLAN_LEDGER)
        self._replace_once(PLAN_LEDGER, "Plan review:", "Historical review:")
        self._assert_has_issue("MISSING_PLAN_SNAPSHOT", PLAN_LEDGER)
        self._write(PLAN_LEDGER, re.sub(r"^Plan review:.*$", "Plan review: **2026-02-30**",
                                      original, count=1, flags=re.MULTILINE))
        self._assert_has_issue("INVALID_PLAN_SNAPSHOT", PLAN_LEDGER)

    def test_plan_review_cannot_be_from_future(self):
        self._write(PLAN_LEDGER, re.sub(r"^Plan review:.*$",
            f"Plan review: **{(AS_OF + dt.timedelta(days=1)).isoformat()}**",
            self._read(PLAN_LEDGER), count=1, flags=re.MULTILINE))
        self._assert_only_issue("PLAN_SNAPSHOT_FROM_FUTURE", PLAN_LEDGER)

    def test_plan_sources_cannot_postdate_their_review(self):
        self._set_source_field(self._plan_source(), "Retrieved", (AS_OF + dt.timedelta(days=1)).isoformat(), PLAN_LEDGER)
        self._assert_has_issue("SOURCE_AFTER_SNAPSHOT", PLAN_LEDGER)
        self._assert_has_issue("SOURCE_FROM_FUTURE", PLAN_LEDGER)

    def test_plan_source_identity_dates_status_and_urls_are_valid(self):
        original = self._read(PLAN_LEDGER)
        source = self._plan_source()
        for field, value, code in (("ID", "OTHER-R-SOURCE", "INVALID_PLAN_SOURCE_ID"),
                                   ("Retrieved", "2026-02-30", "INVALID_RETRIEVAL_DATE"),
                                   ("Status", "Verified somehow", "INVALID_PLAN_SOURCE_STATUS"),
                                   ("Status", "", "EMPTY_SOURCE_FIELD"),
                                   ("Claims supported", "", "EMPTY_SOURCE_FIELD"),
                                   ("Direct URL", "http://example.invalid", "INVALID_SOURCE_URL")):
            with self.subTest(field=field, value=value):
                self._write(PLAN_LEDGER, original)
                self._set_source_field(source, field, value, PLAN_LEDGER)
                self._assert_has_issue(code, PLAN_LEDGER)

    def test_plan_source_ids_cannot_duplicate_any_ledger(self):
        original = self._read(PLAN_LEDGER)
        lines, index = self._first_table_data_row(PLAN_LEDGER, "## Active source ledger")
        lines.insert(index, lines[index])
        self._write_lines(PLAN_LEDGER, lines)
        self._assert_only_issue("DUPLICATE_SOURCE_ID", PLAN_LEDGER)
        for previous in ("OSD-REG-2026", "TD-D-01", "ADV-CV-2020", "READ-D-01", "LIST-D-01", "WRITE-D-01", "SPEAK-D-01"):
            with self.subTest(source=previous):
                self._write(PLAN_LEDGER, original)
                self._set_source_field(self._plan_source(), "ID", previous, PLAN_LEDGER)
                self._assert_has_issue("DUPLICATE_SOURCE_ID", PLAN_LEDGER)

    def test_plan_citations_and_bare_applicability_ids_must_resolve(self):
        for path, citation in ((PLAN_APPLICATION, "[PLAN-R-UNKNOWN p. 4]"),
                               ("references/advanced-learning-design-evidence.md", "[PLAN-R-UNKNOWN; LD-UNKNOWN]"),
                               (PLAN_EXAMPLES, "LD-UNKNOWN")):
            original = self._read(path)
            with self.subTest(resource=path):
                self._append(path, f"\nUnsupported source {citation}.\n")
                self._assert_has_issue("UNRESOLVED_PLAN_CITATION", path)
                self._write(path, original)

    def test_inactive_plan_citations_and_zero_optional_capacity_are_allowed(self):
        self._append(PLAN_APPLICATION, "\nSource namespace: PLAN-R-*.\n<!-- [PLAN-R-UNKNOWN] -->\n~~~\n[LD-UNKNOWN]\n~~~\n")
        self._set_plan_marker("E1", "Optional total", 0)
        self._change_plan_case("E1", lambda body: "\n".join(line for line in body.splitlines()
            if not (line.startswith("| ") and len(validate_release._row_cells(line)) == 5
                    and validate_release._row_cells(line)[2] == "optional")) + "\n")
        self.assertEqual(self._issues(), [])

    def test_fixed_plan_research_has_no_invented_quarterly_expiry(self):
        self._set_source_field(self._plan_source(), "Retrieved", "2020-01-01", PLAN_LEDGER)
        self.assertEqual(self._issues(), [])

    def test_plan_ledger_retains_generic_official_provider_freshness(self):
        source = self._plan_source()
        for field, value in (("Issuer", "TestDaF g.a.s.t."), ("Evidence type", "Official provider guidance"),
                             ("Mutable?", "Yes"), ("Retrieved", (AS_OF - dt.timedelta(days=93)).isoformat())):
            self._set_source_field(source, field, value, PLAN_LEDGER)
        self._assert_only_issue("STALE_PROVIDER_SOURCE", PLAN_LEDGER)
        self._set_source_field(source, "Retrieved", (AS_OF - dt.timedelta(days=92)).isoformat(), PLAN_LEDGER)
        self.assertEqual(self._issues(), [])

    def test_step10_decision_resources_must_exist_and_be_active(self):
        for path in validate_release.DECISION_FILES:
            original = self._read(path)
            with self.subTest(resource=path, mutation="missing"):
                (self.repo / path).unlink()
                self._assert_has_issue("MISSING_FILE", path)
                self._write(path, original)
            for content in ("", "<!--\n" + original, "~~~\n" + original + "\n~~~\n"):
                with self.subTest(resource=path, mutation=content[:10]):
                    self._write(path, content)
                    self._assert_has_issue("EMPTY_DECISION_RESOURCE", path)
                    self._write(path, original)

    def test_step10_decision_ledgers_need_active_records(self):
        for path in validate_release.DECISION_LEDGERS:
            original = self._read(path)
            for content in ("", "<!--\n" + original, "~~~\n" + original + "\n~~~\n",
                            "\n".join(line for line in original.splitlines()
                                      if not line.startswith(("| RESULT-", "| MOCK-", "| READY-")))):
                with self.subTest(ledger=path, content=content[:10]):
                    self._write(path, content)
                    self._assert_has_issue("EMPTY_DECISION_LEDGER", path)
                    self._write(path, original)

    def test_step10_decision_ledger_schema_and_columns_are_exact(self):
        for path in validate_release.DECISION_LEDGERS:
            original = self._read(path)
            lines, index = self._first_table_data_row(path, "## Active source ledger")
            for mutation, code in (("header", "SOURCE_LEDGER_SCHEMA"),
                                   ("short", "SOURCE_LEDGER_COLUMNS"),
                                   ("long", "SOURCE_LEDGER_COLUMNS"), ("separator", "MALFORMED_TABLE")):
                with self.subTest(ledger=path, mutation=mutation):
                    changed = lines[:]
                    row_index = index - 2 if mutation == "header" else index
                    cells = validate_release._row_cells(changed[row_index])
                    if mutation == "header":
                        cells[-1] = "Source state"
                    elif mutation == "short":
                        cells.pop()
                    elif mutation == "long":
                        cells.append("extra")
                    else:
                        row_index, cells = index - 1, ["broken"] * 11
                    changed[row_index] = self._render_row(cells)
                    self._write_lines(path, changed)
                    self._assert_has_issue(code, path)
                    self._write(path, original)

    def test_step10_decision_review_is_present_unique_and_valid(self):
        for path, (label, _, _) in validate_release.DECISION_LEDGERS.items():
            original = self._read(path)
            line = next(line for line in original.splitlines() if line.startswith(f"{label} review:"))
            for replacement, code in ((line.replace(f"{label} review:", "Historical review:"), "MISSING_DECISION_SNAPSHOT"),
                                      (f"{label} review: **2026-02-30**", "INVALID_DECISION_SNAPSHOT"),
                                      (line + "\n" + line, "DECISION_SNAPSHOT_COUNT")):
                with self.subTest(ledger=path, replacement=replacement):
                    self._write(path, original.replace(line, replacement, 1))
                    self._assert_has_issue(code, path)
                    self._write(path, original)

    def test_step10_decision_review_cannot_be_future(self):
        for path in validate_release.DECISION_LEDGERS:
            original = self._read(path)
            with self.subTest(ledger=path):
                self._set_decision_review(path, AS_OF + dt.timedelta(days=1))
                self._assert_only_issue("DECISION_SNAPSHOT_FROM_FUTURE", path)
                self._write(path, original)

    def test_step10_decision_source_dates_use_their_own_review(self):
        for path in validate_release.DECISION_LEDGERS:
            original = self._read(path)
            lines, index = self._first_table_data_row(path, "## Active source ledger")
            source = validate_release._row_cells(lines[index])[0]
            with self.subTest(ledger=path):
                self._set_source_field(source, "Retrieved", (AS_OF + dt.timedelta(days=1)).isoformat(), path)
                self._assert_has_issue("SOURCE_AFTER_SNAPSHOT", path)
                self._assert_has_issue("SOURCE_FROM_FUTURE", path)
                self._write(path, original)
                # An integration date cannot authorize later access than this ledger's review.
                self._set_source_field(source, "Retrieved", AS_OF.isoformat(), path)
                self._assert_only_issue("SOURCE_AFTER_SNAPSHOT", path)
                self._write(path, original)

    def test_step10_decision_reviews_are_independent_of_profiles_and_integration(self):
        # Keep integration coherent with current provider sources, then move
        # the independent decision review beyond it in a dated test fixture.
        self._set_current_version("2.0.0-dev.8", snapshot=AS_OF.isoformat())
        self.assertEqual(self._issues(), [])
        review_day = AS_OF + dt.timedelta(days=1)
        for path in validate_release.DECISION_LEDGERS:
            with self.subTest(ledger=path):
                self._set_decision_review(path, review_day)
                self.assertEqual(validate_release.validate(self.repo, as_of=review_day), [])
        for path in (READING_LEDGER, LISTENING_LEDGER, WRITING_LEDGER, SPEAKING_LEDGER, PLAN_LEDGER, TD_LEDGER):
            self.assertEqual(self._read(path), (ROOT / path).read_text(encoding="utf-8"))

    def test_step10_decision_source_fields_and_status_are_valid(self):
        mutations = (("ID", "OTHER-R-SOURCE", "INVALID_DECISION_SOURCE_ID"),
                     ("ID", "not-a-source", "INVALID_SOURCE_ID"),
                     ("Retrieved", "2026-02-30", "INVALID_RETRIEVAL_DATE"),
                     ("Status", "Verified somehow", "INVALID_DECISION_SOURCE_STATUS"),
                     ("Status", "", "EMPTY_SOURCE_FIELD"),
                     ("Claims supported", "", "EMPTY_SOURCE_FIELD"),
                     ("Printed location", "", "EMPTY_SOURCE_FIELD"),
                     ("Direct URL", "http://example.invalid", "INVALID_SOURCE_URL"),
                     ("Landing URL", "", "INVALID_SOURCE_URL"))
        for path in validate_release.DECISION_LEDGERS:
            original = self._read(path)
            lines, index = self._first_table_data_row(path, "## Active source ledger")
            source = validate_release._row_cells(lines[index])[0]
            for field, value, code in mutations:
                with self.subTest(ledger=path, field=field, value=value):
                    self._set_source_field(source, field, value, path)
                    self._assert_has_issue(code, path)
                    self._write(path, original)

    def test_step10_decision_controlling_sources_must_remain_active(self):
        for path, (_, _, sources) in validate_release.DECISION_LEDGERS.items():
            original = self._read(path)
            for source in sources:
                for status in ("Superseded; retained", "Unresolved; access absent", "Partial; index only", "Activeish", ""):
                    with self.subTest(ledger=path, source=source, status=status):
                        self._set_source_field(source, "Status", status, path)
                        self._assert_has_issue("INACTIVE_DECISION_CONTROL_SOURCE", path)
                        self._write(path, original)
                with self.subTest(ledger=path, source=source, status="missing"):
                    self._write(path, "\n".join(line for line in original.splitlines()
                                               if not line.startswith(f"| {source} |")) + "\n")
                    self._assert_has_issue("INACTIVE_DECISION_CONTROL_SOURCE", path)
                    self._write(path, original)

    def test_step10_decision_source_ids_cannot_duplicate_earlier_ledgers(self):
        previous = ("OSD-REG-2026", "TD-D-01", "ADV-CV-2020", "READ-D-01", "LIST-D-01",
                    "WRITE-D-01", "SPEAK-D-01", self._plan_source())
        for path in validate_release.DECISION_LEDGERS:
            original = self._read(path)
            lines, index = self._first_table_data_row(path, "## Active source ledger")
            source = validate_release._row_cells(lines[index])[0]
            for duplicate in (*previous, "RESULT-C-01", "MOCK-C-01"):
                if duplicate == source or (path == RESULT_LEDGER and duplicate == "MOCK-C-01"):
                    continue  # This mutation's duplicate is reported on the later ledger.
                with self.subTest(ledger=path, duplicate=duplicate):
                    self._set_source_field(source, "ID", duplicate, path)
                    self._assert_has_issue("DUPLICATE_SOURCE_ID", path)
                    self._write(path, original)

    def test_step10_decision_source_ids_cannot_duplicate_their_ledger(self):
        for path in validate_release.DECISION_LEDGERS:
            original = self._read(path)
            lines, index = self._first_table_data_row(path, "## Active source ledger")
            with self.subTest(ledger=path):
                lines.insert(index, lines[index])
                self._write_lines(path, lines)
                self._assert_only_issue("DUPLICATE_SOURCE_ID", path)
                self._write(path, original)

    def test_step10_decision_review_deadline_is_unique_valid_and_within_92_days(self):
        for path in validate_release.DECISION_LEDGERS:
            original = self._read(path)
            match = re.search(r"\bby\s*\*\*(\d{4}-\d{2}-\d{2})\*\*", original)
            self.assertIsNotNone(match)
            for replacement, code in (("", "DECISION_REVIEW_DEADLINE"),
                                      (match[0] + " and " + match[0], "DECISION_REVIEW_DEADLINE"),
                                      ("by **2027-02-30**", "INVALID_DECISION_REVIEW_DATE"),
                                      ("by **2027-01-13**", "DECISION_REVIEW_DEADLINE"),
                                      ("by **2026-10-12**", "DECISION_REVIEW_DEADLINE")):
                with self.subTest(ledger=path, replacement=replacement):
                    self._write(path, original.replace(match[0], replacement, 1))
                    self._assert_only_issue(code, path)
                    self._write(path, original)
            self._write(path, original.replace(match[0], "by **2027-01-11**", 1))
            self.assertEqual(self._issues(), [])
            self._write(path, original)

    def test_step10_comparison_review_cannot_be_duplicated(self):
        path = "references/testdaf-requirement-comparison.md"
        self._append(path, "\nReviewed **2026-10-14**.\n")
        self._assert_only_issue("COMPARISON_REVIEW_COUNT", path)

    def test_step10_provider_namespaces_preserve_freshness_with_issuer_aliases(self):
        for path, source in ((RESULT_LEDGER, "RESULT-D-01"), (MOCK_LEDGER, "MOCK-D-01"),
                             (READINESS_LEDGER, "READY-D-01")):
            original = self._read(path)
            with self.subTest(ledger=path):
                self._set_source_field(source, "Issuer", "g a s t / primary provider", path)
                self._set_source_field(source, "Retrieved", (AS_OF - dt.timedelta(days=93)).isoformat(), path)
                self._assert_only_issue("STALE_PROVIDER_SOURCE", path)
                self._set_source_field(source, "Retrieved", (AS_OF - dt.timedelta(days=92)).isoformat(), path)
                self.assertEqual(self._issues(), [])
                self._write(path, original)

    def test_step10_decision_provider_freshness_has_92_day_boundary(self):
        for path in validate_release.DECISION_LEDGERS:
            original = self._read(path)
            lines, index = self._first_table_data_row(path, "## Active source ledger")
            source = validate_release._row_cells(lines[index])[0]
            with self.subTest(ledger=path):
                self._set_source_field(source, "Retrieved", (AS_OF - dt.timedelta(days=93)).isoformat(), path)
                self._assert_only_issue("STALE_PROVIDER_SOURCE", path)
                self._set_source_field(source, "Retrieved", (AS_OF - dt.timedelta(days=92)).isoformat(), path)
                self.assertEqual(self._issues(), [])
                self._write(path, original)

    def test_step10_decision_fixed_research_universities_and_unresolved_access_have_no_provider_expiry(self):
        for path, source in ((RESULT_LEDGER, "RESULT-A-HD-01"), (RESULT_LEDGER, "RESULT-X-01"),
                             (READINESS_LEDGER, "READY-R-KECKER-ECKES-2021"),
                             (READINESS_LEDGER, "READY-R-JIN-ECKES-2022")):
            with self.subTest(ledger=path, source=source):
                self._set_source_field(source, "Retrieved", "2020-01-01", path)
                self.assertEqual(self._issues(), [])
        self._set_source_field("READY-R-KECKER-ECKES-2021", "Evidence type", "Official provider research article", READINESS_LEDGER)
        self.assertEqual(self._issues(), [])

    def test_step10_decision_citations_must_resolve_in_union(self):
        for path in ("references/testdaf-result-interpretation.md", MOCK_PROTOCOL, READINESS_PROTOCOL,
                     READINESS_EVIDENCE, COMPARISON, RESULT_LEDGER, MOCK_LEDGER, READINESS_LEDGER):
            original = self._read(path)
            for prefix in ("RESULT", "MOCK", "READY", "TD", "CAL", "READ", "LIST", "WRITE", "SPEAK"):
                with self.subTest(resource=path, namespace=prefix):
                    self._append(path, f"\nUnresolved claim [{prefix}-UNKNOWN p. 4].\n")
                    self._assert_has_issue("UNRESOLVED_DECISION_CITATION", path)
                    self._write(path, original)

    def test_step10_decision_source_union_reaches_change_log(self):
        lines, index = self._first_table_data_row(LEDGER, "## Claim change log")
        cells = validate_release._row_cells(lines[index])
        cells[2] = "RESULT-D-01, MOCK-C-01, READY-R-JIN-ECKES-2022"
        lines[index] = self._render_row(cells)
        self._write_lines(LEDGER, lines)
        self.assertEqual(self._issues(), [])

    def test_step10_control_ids_namespace_descriptions_inactive_citations_and_code_are_allowed(self):
        self._append(READINESS_PROTOCOL, "\nControls: TD-R0 TD-R1 TD-R2 TD-R3 TD-R4 TD-R5 TD-R6 TD-R7.\n"
                     "Source namespaces: RESULT-D-* MOCK-P-* READY-R-* TD-C-* CAL-COE-* READ-D-* LIST-D-* WRITE-D-* SPEAK-D-*.\n"
                     "<!-- [READY-UNKNOWN] -->\n~~~\n[RESULT-UNKNOWN]\n~~~\n")
        for path in ("scripts/check_testdaf_results.py", "tests/test_check_testdaf_results.py"):
            self._append(path, '\nSYNTHETIC_SOURCE = "RESULT-UNKNOWN"\n')
        self.assertEqual(self._issues(), [])

    def test_step10_mock_task_inventories_are_complete_unique_and_nonempty(self):
        original = self._read(MOCK_PROTOCOL)
        for fmt, count in (("Digital", 23), ("Paper", 14)):
            expected = validate_release.MOCK_INVENTORIES[fmt]
            self.assertEqual(len(expected), count)
            lines, index = self._decision_table_row(MOCK_PROTOCOL, f"### {fmt} required inventory")
            for row_index in range(index, index + count):
                with self.subTest(format=fmt, omitted_task=validate_release._row_cells(lines[row_index])[0]):
                    changed = lines[:]
                    del changed[row_index]
                    self._write_lines(MOCK_PROTOCOL, changed)
                    self._assert_has_issue("MISSING_MOCK_TASK", MOCK_PROTOCOL)
                    self._write(MOCK_PROTOCOL, original)
            for mutation, code in (("missing", "MISSING_MOCK_TASK"), ("duplicate", "DUPLICATE_MOCK_TASK"),
                                   ("unknown", "UNKNOWN_MOCK_TASK"), ("empty", "EMPTY_MOCK_TASK_FIELD"),
                                   ("cross_format", "UNKNOWN_MOCK_TASK")):
                with self.subTest(format=fmt, mutation=mutation):
                    changed = lines[:]
                    cells = validate_release._row_cells(changed[index])
                    if mutation == "missing":
                        del changed[index]
                    elif mutation == "duplicate":
                        changed.insert(index, changed[index])
                    else:
                        cells[1 if mutation == "empty" else 0] = ("" if mutation == "empty" else
                            cells[0].replace("-D", "-P") if mutation == "cross_format" and fmt == "Digital" else
                            cells[0].replace("-P", "-D") if mutation == "cross_format" else "Lesen-X1")
                        changed[index] = self._render_row(cells)
                    self._write_lines(MOCK_PROTOCOL, changed)
                    self._assert_has_issue(code, MOCK_PROTOCOL)
                    self._write(MOCK_PROTOCOL, original)

    def test_step10_mock_contract_table_schema_columns_and_separators_are_enforced(self):
        original = self._read(MOCK_PROTOCOL)
        contracts = (("### Digital required inventory", "MOCK_TASK"), ("### Paper required inventory", "MOCK_TASK"),
                     ("## M3–M8", "MOCK_STATE"), ("## Four-section outcome contract", "MOCK_REPORT"))
        for prefix, kind in contracts:
            lines, index = self._decision_table_row(MOCK_PROTOCOL, prefix)
            for mutation, code in (("header", f"{kind}_SCHEMA"), ("short", f"{kind}_COLUMNS"),
                                   ("long", f"{kind}_COLUMNS"), ("separator", "MALFORMED_TABLE")):
                with self.subTest(contract=prefix, mutation=mutation):
                    changed = lines[:]
                    row_index = index - 2 if mutation == "header" else index
                    cells = validate_release._row_cells(changed[row_index])
                    if mutation == "header":
                        cells[-1] = "Changed schema"
                    elif mutation == "short":
                        cells.pop()
                    elif mutation == "long":
                        cells.append("extra")
                    else:
                        row_index, cells = index - 1, ["broken"] * len(cells)
                    changed[row_index] = self._render_row(cells)
                    self._write_lines(MOCK_PROTOCOL, changed)
                    self._assert_has_issue(code, MOCK_PROTOCOL)
                    self._write(MOCK_PROTOCOL, original)

    def test_step10_mock_inventory_tables_cannot_be_split_or_duplicated(self):
        original = self._read(MOCK_PROTOCOL)
        for fmt in ("Digital", "Paper"):
            for mutation in ("split", "duplicate"):
                with self.subTest(format=fmt, mutation=mutation):
                    def transform(block):
                        lines = block.splitlines()
                        start = next(index for index, line in enumerate(lines) if line.startswith("|"))
                        end = start
                        while end < len(lines) and lines[end].startswith("|"):
                            end += 1
                        if mutation == "split":
                            lines[start + 3:start + 3] = ["", "Hidden second inventory:", "", *lines[start:start + 2]]
                        else:
                            lines[end:end] = ["", *lines[start:end]]
                        return "\n".join(lines) + "\n"
                    self._change_decision_block(MOCK_PROTOCOL, f"### {fmt} required inventory", transform)
                    self._assert_has_issue("DECISION_TABLE_COUNT", MOCK_PROTOCOL)
                    self._write(MOCK_PROTOCOL, original)

    def test_step10_mock_requires_all_eight_format_specific_section_routes(self):
        original = self._read(MOCK_PROTOCOL)
        for fmt in ("Digital", "Paper"):
            for section in ("reading", "listening", "writing", "speaking"):
                with self.subTest(format=fmt, section=section):
                    route = f"testdaf-{section}-{fmt.lower()}.md"
                    other = f"testdaf-{section}-{'paper' if fmt == 'Digital' else 'digital'}.md"
                    self._change_decision_block(MOCK_PROTOCOL, f"### {fmt} required inventory",
                                                lambda block: block.replace(f"]({route})", f"]({other})"))
                    self._assert_only_issue("MISSING_MOCK_SECTION_ROUTE", MOCK_PROTOCOL)
                    self._write(MOCK_PROTOCOL, original)

    def test_step10_mock_setup_states_are_ordered_unique_and_active(self):
        original = self._read(MOCK_PROTOCOL)
        for state in ("M0", "M1", "M2"):
            prefix = f"## {state}"
            for mutation, code in (("missing", "MOCK_SETUP_SEQUENCE"), ("duplicate", "MOCK_SETUP_SEQUENCE"),
                                   ("empty", "EMPTY_MOCK_SETUP"), ("comment", "MOCK_SETUP_SEQUENCE"),
                                   ("fence", "MOCK_SETUP_SEQUENCE")):
                with self.subTest(state=state, mutation=mutation):
                    def transform(block):
                        if mutation == "missing":
                            return block.replace(prefix, "## X0", 1)
                        if mutation == "duplicate":
                            return block + "\n" + block
                        if mutation == "empty":
                            return block.splitlines()[0] + "\n\n"
                        return "<!--\n" + block + "-->\n" if mutation == "comment" else "~~~\n" + block + "~~~\n"
                    self._change_decision_block(MOCK_PROTOCOL, prefix, transform)
                    self._assert_has_issue(code, MOCK_PROTOCOL)
                    self._write(MOCK_PROTOCOL, original)
        # Swap complete blocks, rather than relying on natural-language titles.
        first = validate_release._decision_block(original, "## M0", MOCK_PROTOCOL, [])
        second = validate_release._decision_block(original, "## M1", MOCK_PROTOCOL, [])
        self._write(MOCK_PROTOCOL, original.replace(first, "SWAP_MARKER\n", 1).replace(second, first, 1).replace("SWAP_MARKER\n", second, 1))
        self._assert_has_issue("MOCK_SETUP_SEQUENCE", MOCK_PROTOCOL)
        self._write(MOCK_PROTOCOL, original)
        self._append(MOCK_PROTOCOL, "\n## M9 — Unsupported setup state\n\nExtra state content.\n")
        self._assert_has_issue("MOCK_SETUP_SEQUENCE", MOCK_PROTOCOL)

    def test_step10_mock_global_states_and_all_report_sections_are_required(self):
        original = self._read(MOCK_PROTOCOL)
        for prefix, kind in (("## M3–M8", "MOCK_STATE"), ("## Four-section outcome contract", "MOCK_REPORT")):
            lines, index = self._decision_table_row(MOCK_PROTOCOL, prefix)
            end = index
            while end < len(lines) and lines[end].startswith("|"):
                end += 1
            for row_index in range(index, end):
                with self.subTest(contract=prefix, row=row_index):
                    changed = lines[:]
                    del changed[row_index]
                    self._write_lines(MOCK_PROTOCOL, changed)
                    self._assert_has_issue(f"MISSING_{kind}", MOCK_PROTOCOL)
                    self._write(MOCK_PROTOCOL, original)
            for mutation, code in (("duplicate", f"DUPLICATE_{kind}"), ("unknown", f"UNKNOWN_{kind}"),
                                   ("empty", f"EMPTY_{kind}_FIELD")):
                with self.subTest(contract=prefix, mutation=mutation):
                    changed = lines[:]
                    cells = validate_release._row_cells(changed[index])
                    if mutation == "duplicate":
                        changed.insert(index, changed[index])
                    else:
                        cells[1 if mutation == "empty" else 0] = "" if mutation == "empty" else "UNKNOWN"
                        changed[index] = self._render_row(cells)
                    self._write_lines(MOCK_PROTOCOL, changed)
                    self._assert_has_issue(code, MOCK_PROTOCOL)
                    self._write(MOCK_PROTOCOL, original)

    def test_step10_readiness_states_are_ordered_unique_and_active(self):
        original = self._read(READINESS_PROTOCOL)
        for number in range(8):
            prefix = f"### TD-R{number}"
            for mutation, code in (("missing", "READINESS_STATE_SEQUENCE"), ("duplicate", "READINESS_STATE_SEQUENCE"),
                                   ("empty", "EMPTY_READINESS_STATE"), ("comment", "READINESS_STATE_SEQUENCE"),
                                   ("fence", "READINESS_STATE_SEQUENCE")):
                with self.subTest(state=prefix, mutation=mutation):
                    def transform(block):
                        if mutation == "missing":
                            return block.replace(prefix, "### X0", 1)
                        if mutation == "duplicate":
                            return block + "\n" + block
                        if mutation == "empty":
                            return block.splitlines()[0] + "\n\n"
                        return "<!--\n" + block + "-->\n" if mutation == "comment" else "~~~\n" + block + "~~~\n"
                    self._change_decision_block(READINESS_PROTOCOL, prefix, transform)
                    self._assert_has_issue(code, READINESS_PROTOCOL)
                    self._write(READINESS_PROTOCOL, original)
        first = validate_release._decision_block(original, "### TD-R0", READINESS_PROTOCOL, [])
        second = validate_release._decision_block(original, "### TD-R1", READINESS_PROTOCOL, [])
        self._write(READINESS_PROTOCOL, original.replace(first, "SWAP_MARKER\n", 1).replace(second, first, 1).replace("SWAP_MARKER\n", second, 1))
        self._assert_has_issue("READINESS_STATE_SEQUENCE", READINESS_PROTOCOL)

    def test_step10_readiness_eligibility_and_report_records_are_complete(self):
        original = self._read(READINESS_PROTOCOL)
        for prefix, kind in (("### TestDaF evidence eligibility", "READINESS_ELIGIBILITY"),
                             ("### Four-section readiness report", "READINESS_REPORT")):
            lines, index = self._decision_table_row(READINESS_PROTOCOL, prefix)
            end = index
            while end < len(lines) and lines[end].startswith("|"):
                end += 1
            for row_index in range(index, end):
                with self.subTest(contract=prefix, row=row_index):
                    changed = lines[:]
                    del changed[row_index]
                    self._write_lines(READINESS_PROTOCOL, changed)
                    self._assert_has_issue(f"MISSING_{kind}", READINESS_PROTOCOL)
                    self._write(READINESS_PROTOCOL, original)
            for mutation, code in (("duplicate", f"DUPLICATE_{kind}"), ("unknown", f"UNKNOWN_{kind}")):
                with self.subTest(contract=prefix, mutation=mutation):
                    changed = lines[:]
                    if mutation == "duplicate":
                        changed.insert(index, changed[index])
                    else:
                        cells = validate_release._row_cells(changed[index]); cells[0] = "Overall"
                        changed[index] = self._render_row(cells)
                    self._write_lines(READINESS_PROTOCOL, changed)
                    self._assert_has_issue(code, READINESS_PROTOCOL)
                    self._write(READINESS_PROTOCOL, original)

    def test_step10_readiness_contract_schema_columns_and_fields_are_enforced(self):
        original = self._read(READINESS_PROTOCOL)
        for prefix, kind in (("### TestDaF evidence eligibility", "READINESS_ELIGIBILITY"),
                             ("### Four-section readiness report", "READINESS_REPORT")):
            lines, index = self._decision_table_row(READINESS_PROTOCOL, prefix)
            for mutation, code in (("header", f"{kind}_SCHEMA"), ("short", f"{kind}_COLUMNS"),
                                   ("long", f"{kind}_COLUMNS"), ("separator", "MALFORMED_TABLE")):
                with self.subTest(contract=prefix, mutation=mutation):
                    changed = lines[:]
                    row_index = index - 2 if mutation == "header" else index
                    cells = validate_release._row_cells(changed[row_index])
                    if mutation == "header":
                        cells[-1] = "Changed schema"
                    elif mutation == "short":
                        cells.pop()
                    elif mutation == "long":
                        cells.append("extra")
                    else:
                        row_index, cells = index - 1, ["broken"] * len(cells)
                    changed[row_index] = self._render_row(cells)
                    self._write_lines(READINESS_PROTOCOL, changed)
                    self._assert_has_issue(code, READINESS_PROTOCOL)
                    self._write(READINESS_PROTOCOL, original)
            for column in range(len(validate_release._row_cells(lines[index]))):
                with self.subTest(contract=prefix, empty_column=column):
                    changed = lines[:]
                    cells = validate_release._row_cells(changed[index]); cells[column] = ""
                    changed[index] = self._render_row(cells)
                    self._write_lines(READINESS_PROTOCOL, changed)
                    self._assert_has_issue(f"EMPTY_{kind}_FIELD", READINESS_PROTOCOL)
                    self._write(READINESS_PROTOCOL, original)

    def test_step10_decision_section_headings_are_unique(self):
        for path, prefix in ((RESULT_LEDGER, "## Active source ledger"), (MOCK_LEDGER, "## Active source ledger"),
                             (READINESS_LEDGER, "## Active source ledger"), (MOCK_PROTOCOL, "### Digital required inventory"),
                             (MOCK_PROTOCOL, "### Paper required inventory"), (MOCK_PROTOCOL, "## M3–M8"),
                             (READINESS_PROTOCOL, "## TestDaF and advanced readiness extension")):
            original = self._read(path)
            with self.subTest(resource=path, section=prefix):
                self._change_decision_block(path, prefix, lambda block: block + "\n" + block)
                self._assert_has_issue("DECISION_SECTION_COUNT", path)
                self._write(path, original)

    def test_step10_advanced_calibration_supplement_must_be_active(self):
        original = self._read(READINESS_EVIDENCE)
        prefix = "## TestDaF and advanced calibration review"
        for mutation in ("missing", "empty", "comment", "fence"):
            with self.subTest(mutation=mutation):
                def transform(block):
                    if mutation == "missing":
                        return block.replace(prefix, "## Historical supplement", 1)
                    if mutation == "empty":
                        return block.splitlines()[0] + "\n\n"
                    return "<!--\n" + block + "-->\n" if mutation == "comment" else "~~~\n" + block + "~~~\n"
                self._change_decision_block(READINESS_EVIDENCE, prefix, transform)
                self._assert_has_issue("EMPTY_ADVANCED_CALIBRATION", READINESS_EVIDENCE)
                self._write(READINESS_EVIDENCE, original)

    def test_step10_comparison_has_independent_valid_review_date(self):
        original = self._read(COMPARISON)
        for replacement, code in (("Historical review", "MISSING_COMPARISON_REVIEW"),
                                  ("Reviewed **2026-02-30**", "INVALID_COMPARISON_REVIEW"),
                                  (f"Reviewed **{(AS_OF + dt.timedelta(days=1)).isoformat()}**", "COMPARISON_REVIEW_FROM_FUTURE")):
            with self.subTest(replacement=replacement):
                self._write(COMPARISON, re.sub(r"^Reviewed.*$", replacement, original, count=1, flags=re.MULTILINE))
                self._assert_only_issue(code, COMPARISON)
                self._write(COMPARISON, original)

    def test_stable_companion_volume_has_no_invented_quarterly_expiry(self):
        self._set_current_version("2.0.0-dev.1")
        path = "references/cefr-c1-c2-standard.md"
        lines = self._read(path).splitlines()
        index = next(index for index, line in enumerate(lines) if line.startswith("| ADV-CV-2020 |"))
        cells = validate_release._row_cells(lines[index])
        cells[3] = "2020-04-01"
        lines[index] = self._render_row(cells)
        self._write_lines(path, lines)
        issues = self._issues()
        self.assertEqual(issues, [], [issue.as_dict() for issue in issues])


if __name__ == "__main__":
    unittest.main()
