import datetime as dt
import importlib.util
import pathlib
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

AS_OF = dt.date(2026, 8, 26)
LEDGER = "references/version-ledger.md"
ACCEPTANCE = "references/acceptance-prompts.md"
OSD_PROFILE = "references/exam-osd-zb2.md"


class ReleaseValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.repo = pathlib.Path(self.temp_dir.name) / "repo"
        shutil.copytree(
            ROOT,
            self.repo,
            ignore=shutil.ignore_patterns(
                ".git", "__pycache__", "*.pyc", ".pytest_cache"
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

    def _set_source_field(self, source_id, field, value):
        lines = self._read(LEDGER).splitlines()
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
        self._write_lines(LEDGER, lines)

    def _issues(self):
        return validate_release.validate(self.repo, AS_OF)

    def _assert_only_issue(self, code, path):
        issues = self._issues()
        actual = [(issue.code, issue.path) for issue in issues]
        self.assertEqual(actual, [(code, path)], [issue.as_dict() for issue in issues])

    def test_pristine_repository_copy_passes(self):
        issues = self._issues()
        self.assertEqual(issues, [], [issue.as_dict() for issue in issues])

    def test_readme_version_mismatch_is_rejected(self):
        self._replace_once(
            "README.md",
            "Current version: **1.0.0**",
            "Current version: **1.0.1**",
        )
        self._assert_only_issue("VERSION_MISMATCH", "README.md")

    def test_broken_routed_resource_is_rejected(self):
        self._append(
            "SKILL.md",
            "\nMutation fixture: `references/removed-wp10-resource.md`\n",
        )
        self._assert_only_issue("BROKEN_ROUTED_RESOURCE", "SKILL.md")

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

    def test_missing_final_acceptance_case_is_rejected(self):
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


if __name__ == "__main__":
    unittest.main()
