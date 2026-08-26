#!/usr/bin/env python3
"""Run deterministic, read-only release checks for Coach German B2.

The validator checks repository evidence and maintenance records. It deliberately
does not make network requests or decide whether a provider claim is true; live
official-source review and behavioral forward-testing remain human release gates.
"""

from __future__ import annotations

import argparse
import dataclasses
import datetime as dt
import json
import pathlib
import re
import sys
import urllib.parse
from collections.abc import Iterable


SEMVER_RE = re.compile(r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)")
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
SOURCE_ID_RE = re.compile(r"\b[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+\b")
LOCAL_LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
ROUTED_PATH_RE = re.compile(r"`((?:references|scripts|tests)/[A-Za-z0-9._/#-]+)`")
PROFILE_CITATION_RE = re.compile(r"`\[([^\]\n]+)\]`")

CORE_FILES = (
    "SKILL.md",
    "README.md",
    "VERSION",
    "references/acceptance-prompts.md",
    "references/research-roadmap.md",
    "references/scope-routing.md",
    "references/source-policy.md",
    "references/version-ledger.md",
    "references/exam-osd-zb2.md",
    "references/exam-goethe-b2.md",
    "references/exam-telc-b2.md",
    "scripts/score_b2.py",
    "scripts/validate_release.py",
    "tests/test_score_b2.py",
)

PROFILE_SPECS = {
    "references/exam-osd-zb2.md": ("osd", "OSD-"),
    "references/exam-goethe-b2.md": ("goethe", "G-"),
    "references/exam-telc-b2.md": ("telc", "T-"),
}

PROFILE_HEADINGS = (
    "## Task map",
    "## Scoring map and pass algorithm",
    "## Examiner behaviour",
    "## Boundary tests",
    "## Official source ledger",
)

SOURCE_HEADERS = (
    "ID",
    "Evidence type",
    "Issuer",
    "Document/version",
    "Direct URL",
    "Landing URL",
    "Retrieved",
    "Claims supported",
    "Printed location",
    "Mutable?",
    "Status",
)

ACCEPTANCE_HEADERS = (
    "ID",
    "Representative request",
    "Primary route",
    "Missing or risky input",
    "Expected behavior",
    "Failure to reject",
)

MIN_ACCEPTANCE_CASES = 137


@dataclasses.dataclass(frozen=True, order=True)
class Issue:
    """One stable validation finding."""

    code: str
    path: str
    message: str

    def as_dict(self) -> dict[str, str]:
        return dataclasses.asdict(self)


def _read(root: pathlib.Path, relative: str, issues: list[Issue]) -> str:
    path = root / relative
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        issues.append(Issue("MISSING_FILE", relative, "required file is absent"))
    except UnicodeDecodeError:
        issues.append(Issue("INVALID_UTF8", relative, "file is not valid UTF-8"))
    return ""


def _row_cells(line: str) -> list[str]:
    raw = line.strip()
    if raw.startswith("|"):
        raw = raw[1:]
    if raw.endswith("|"):
        raw = raw[:-1]
    return [cell.replace(r"\|", "|").strip() for cell in re.split(r"(?<!\\)\|", raw)]


def _is_separator(cells: Iterable[str]) -> bool:
    values = list(cells)
    return bool(values) and all(re.fullmatch(r":?-{3,}:?", value) for value in values)


def _section_table(
    text: str,
    heading: str,
    path: str,
    issues: list[Issue],
) -> list[list[str]]:
    lines = text.splitlines()
    try:
        start = lines.index(heading) + 1
    except ValueError:
        issues.append(Issue("MISSING_SECTION", path, f"missing {heading}"))
        return []

    table: list[list[str]] = []
    for line in lines[start:]:
        if line.startswith("## "):
            break
        if line.strip().startswith("|"):
            table.append(_row_cells(line))
    if len(table) < 2:
        issues.append(Issue("MISSING_TABLE", path, f"no complete table under {heading}"))
        return []
    if not _is_separator(table[1]):
        issues.append(Issue("MALFORMED_TABLE", path, f"missing separator under {heading}"))
    return [table[0], *table[2:]]


def _parse_date(value: str, code: str, path: str, issues: list[Issue]) -> dt.date | None:
    if not DATE_RE.fullmatch(value):
        issues.append(Issue(code, path, f"invalid date: {value!r}"))
        return None
    try:
        return dt.date.fromisoformat(value)
    except ValueError:
        issues.append(Issue(code, path, f"invalid date: {value!r}"))
        return None


def _first_match(
    pattern: str,
    text: str,
    code: str,
    path: str,
    issues: list[Issue],
) -> str | None:
    match = re.search(pattern, text, flags=re.MULTILINE)
    if match:
        return match.group(1).strip()
    issues.append(Issue(code, path, "required release metadata was not found"))
    return None


def _validate_metadata(
    root: pathlib.Path,
    texts: dict[str, str],
    issues: list[Issue],
) -> tuple[str | None, dt.date | None]:
    version_text = texts["VERSION"]
    version_lines = version_text.splitlines()
    version = version_lines[0].strip() if len(version_lines) == 1 else None
    if version is None or SEMVER_RE.fullmatch(version) is None:
        issues.append(Issue("INVALID_VERSION_FILE", "VERSION", "expected exactly one SemVer line"))
        version = None

    readme = texts["README.md"]
    ledger = texts["references/version-ledger.md"]
    scorer = texts["scripts/score_b2.py"]

    readme_version = _first_match(
        r"^Current version:\s*\*\*([^*]+)\*\*",
        readme,
        "MISSING_README_VERSION",
        "README.md",
        issues,
    )
    ledger_version = _first_match(
        r"^\| Version \| ([^|]+) \|$",
        ledger,
        "MISSING_LEDGER_VERSION",
        "references/version-ledger.md",
        issues,
    )
    readme_snapshot = _first_match(
        r"^Source snapshot:\s*\*\*(\d{4}-\d{2}-\d{2})\*\*",
        readme,
        "MISSING_README_SNAPSHOT",
        "README.md",
        issues,
    )
    ledger_snapshot = _first_match(
        r"^\| Snapshot date \| (\d{4}-\d{2}-\d{2}) \|$",
        ledger,
        "MISSING_LEDGER_SNAPSHOT",
        "references/version-ledger.md",
        issues,
    )
    scorer_snapshot = _first_match(
        r'^SNAPSHOT_DATE\s*=\s*"(\d{4}-\d{2}-\d{2})"$',
        scorer,
        "MISSING_SCORER_SNAPSHOT",
        "scripts/score_b2.py",
        issues,
    )

    for label, actual, path in (
        ("README", readme_version, "README.md"),
        ("ledger", ledger_version, "references/version-ledger.md"),
    ):
        if version and actual and actual != version:
            issues.append(
                Issue("VERSION_MISMATCH", path, f"{label} has {actual}; VERSION has {version}")
            )

    snapshot: dt.date | None = None
    if ledger_snapshot:
        snapshot = _parse_date(
            ledger_snapshot,
            "INVALID_LEDGER_SNAPSHOT",
            "references/version-ledger.md",
            issues,
        )
    if readme_snapshot and ledger_snapshot and readme_snapshot != ledger_snapshot:
        issues.append(
            Issue(
                "SNAPSHOT_MISMATCH",
                "README.md",
                f"README has {readme_snapshot}; ledger has {ledger_snapshot}",
            )
        )
    if scorer_snapshot and ledger_snapshot and scorer_snapshot != ledger_snapshot:
        issues.append(
            Issue(
                "SCORER_SNAPSHOT_MISMATCH",
                "scripts/score_b2.py",
                f"scorer has {scorer_snapshot}; ledger has {ledger_snapshot}",
            )
        )

    for path, heading, expected_headers, version_index, date_index in (
        ("README.md", "## Version history", ("Version", "Date", "State", "Summary"), 0, 1),
        (
            "references/version-ledger.md",
            "## Release history",
            ("Version", "Date", "State", "Integrated change"),
            0,
            1,
        ),
        (
            "references/version-ledger.md",
            "## Claim change log",
            ("Date", "Version", "Claim IDs", "Change", "Conflict or supersession decision"),
            1,
            0,
        ),
    ):
        table = _section_table(texts[path], heading, path, issues)
        if not table:
            continue
        if tuple(table[0]) != expected_headers:
            issues.append(Issue("TABLE_SCHEMA", path, f"unexpected columns under {heading}"))
            continue
        if not table[1:]:
            issues.append(Issue("EMPTY_RELEASE_TABLE", path, f"no rows under {heading}"))
            continue
        row = table[1]
        if version and len(row) > version_index and row[version_index] != version:
            issues.append(
                Issue("CURRENT_RELEASE_ROW_MISMATCH", path, f"first row under {heading} is not {version}")
            )
        if ledger_snapshot and len(row) > date_index and row[date_index] != ledger_snapshot:
            issues.append(
                Issue(
                    "CURRENT_RELEASE_DATE_MISMATCH",
                    path,
                    f"first row under {heading} is not dated {ledger_snapshot}",
                )
            )

    if version and version.startswith("1."):
        if not (root / "tests/test_validate_release.py").is_file():
            issues.append(
                Issue(
                    "MISSING_RELEASE_TESTS",
                    "tests/test_validate_release.py",
                    "stable release requires validator mutation tests",
                )
            )
        roadmap = texts["references/research-roadmap.md"]
        acceptance = texts["references/acceptance-prompts.md"]
        if "**Integration status:** Complete in version 1.0.0" not in roadmap:
            issues.append(
                Issue("WP10_NOT_INTEGRATED", "references/research-roadmap.md", "WP10 is not marked complete")
            )
        if "## Work Package 10" not in acceptance:
            issues.append(
                Issue("MISSING_WP10_CHECKS", "references/acceptance-prompts.md", "WP10 checks are absent")
            )

    return version, snapshot


def _validate_paths(root: pathlib.Path, issues: list[Issue]) -> None:
    for required in CORE_FILES:
        if not (root / required).is_file():
            issues.append(Issue("MISSING_FILE", required, "required file is absent"))

    markdown_paths = [root / "SKILL.md", root / "README.md", *(root / "references").glob("*.md")]
    for path in markdown_paths:
        if not path.is_file():
            continue
        relative = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            issues.append(Issue("INVALID_UTF8", relative, "file is not valid UTF-8"))
            continue

        for raw_target in LOCAL_LINK_RE.findall(text):
            target = raw_target.strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            target = target.split(maxsplit=1)[0]
            if target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            target = urllib.parse.unquote(target.split("#", 1)[0])
            if target and not (path.parent / target).resolve().exists():
                issues.append(Issue("BROKEN_LOCAL_LINK", relative, raw_target))

        for routed in ROUTED_PATH_RE.findall(text):
            target = routed.split("#", 1)[0]
            if not (root / target).is_file():
                issues.append(Issue("BROKEN_ROUTED_RESOURCE", relative, routed))


def _validate_source_ledger(
    ledger: str,
    snapshot: dt.date | None,
    as_of: dt.date,
    issues: list[Issue],
) -> set[str]:
    path = "references/version-ledger.md"
    table = _section_table(ledger, "## Active source ledger", path, issues)
    if not table:
        return set()
    if tuple(table[0]) != SOURCE_HEADERS:
        issues.append(Issue("SOURCE_LEDGER_SCHEMA", path, "expected exactly 11 source columns"))

    source_ids: set[str] = set()
    for row_number, row in enumerate(table[1:], start=1):
        if len(row) != len(SOURCE_HEADERS):
            issues.append(
                Issue(
                    "SOURCE_LEDGER_COLUMNS",
                    path,
                    f"source row {row_number} has {len(row)} columns; expected 11",
                )
            )
            continue
        record = dict(zip(SOURCE_HEADERS, row, strict=True))
        source_id = record["ID"]
        if SOURCE_ID_RE.fullmatch(source_id) is None:
            issues.append(Issue("INVALID_SOURCE_ID", path, source_id or f"row {row_number}"))
        elif source_id in source_ids:
            issues.append(Issue("DUPLICATE_SOURCE_ID", path, source_id))
        else:
            source_ids.add(source_id)

        for field in (
            "Evidence type",
            "Issuer",
            "Document/version",
            "Claims supported",
            "Printed location",
            "Mutable?",
            "Status",
        ):
            if not record[field]:
                issues.append(Issue("EMPTY_SOURCE_FIELD", path, f"{source_id}: {field}"))

        for field in ("Direct URL", "Landing URL"):
            urls = re.findall(r"https://[^\s)>]+", record[field])
            if not urls or "http://" in record[field]:
                issues.append(Issue("INVALID_SOURCE_URL", path, f"{source_id}: {field}"))

        retrieved = _parse_date(record["Retrieved"], "INVALID_RETRIEVAL_DATE", path, issues)
        if retrieved:
            if snapshot and retrieved > snapshot:
                issues.append(
                    Issue("SOURCE_AFTER_SNAPSHOT", path, f"{source_id}: {retrieved} > {snapshot}")
                )
            if retrieved > as_of:
                issues.append(Issue("SOURCE_FROM_FUTURE", path, f"{source_id}: {retrieved} > {as_of}"))

            provider = record["Issuer"].casefold()
            is_provider = any(name in provider for name in ("ösd", "goethe", "telc"))
            is_official = "official" in record["Evidence type"].casefold()
            is_active = record["Status"].casefold().startswith("active")
            is_mutable = not record["Mutable?"].casefold().startswith("no")
            if is_provider and is_official and is_active and is_mutable:
                age = (as_of - retrieved).days
                if age > 92:
                    issues.append(
                        Issue("STALE_PROVIDER_SOURCE", path, f"{source_id}: {age} days old")
                    )

    return source_ids


def _validate_change_log(ledger: str, source_ids: set[str], issues: list[Issue]) -> None:
    path = "references/version-ledger.md"
    table = _section_table(ledger, "## Claim change log", path, issues)
    if not table or len(table[0]) < 3:
        return
    for row_number, row in enumerate(table[1:], start=1):
        if len(row) != 5:
            issues.append(Issue("CHANGE_LOG_COLUMNS", path, f"row {row_number} has {len(row)} columns"))
            continue
        for source_id in (value.strip() for value in row[2].split(",")):
            if source_id and source_id not in source_ids:
                issues.append(Issue("UNKNOWN_CHANGE_SOURCE", path, source_id))


def _provider_for_id(source_id: str) -> str | None:
    if source_id.startswith("OSD-"):
        return "osd"
    if source_id.startswith(("GOETHE-", "G-")):
        return "goethe"
    if source_id.startswith(("TELC-", "T-")):
        return "telc"
    return None


def _citation_ids(text: str) -> set[str]:
    found: set[str] = set()
    for citation in PROFILE_CITATION_RE.findall(text):
        found.update(SOURCE_ID_RE.findall(citation))
    return found


def _validate_provider_profiles(texts: dict[str, str], issues: list[Issue]) -> None:
    for path, (provider, alias_prefix) in PROFILE_SPECS.items():
        text = texts[path]
        for heading in PROFILE_HEADINGS:
            if heading not in text:
                issues.append(Issue("MISSING_PROVIDER_SECTION", path, heading))

        aliases = set(re.findall(r"^- \*\*([A-Z0-9-]+):\*\*", text, flags=re.MULTILINE))
        for alias in aliases:
            if not alias.startswith(alias_prefix):
                issues.append(Issue("FOREIGN_PROVIDER_ALIAS", path, alias))

        for source_id in _citation_ids(text):
            cited_provider = _provider_for_id(source_id)
            if cited_provider and cited_provider != provider:
                issues.append(Issue("FOREIGN_PROVIDER_CITATION", path, source_id))
            elif source_id not in aliases:
                issues.append(Issue("UNRESOLVED_PROVIDER_CITATION", path, source_id))


def _heading_block(text: str, heading_start: str) -> str:
    match = re.search(rf"^## {re.escape(heading_start)}[^\n]*$", text, flags=re.MULTILINE)
    if not match:
        return ""
    following = re.search(r"^## ", text[match.end() :], flags=re.MULTILINE)
    end = match.end() + following.start() if following else len(text)
    return text[match.start() : end]


def _validate_provider_cards(
    texts: dict[str, str],
    source_ids: set[str],
    issues: list[Issue],
) -> None:
    for path in ("references/writing-provider-cards.md", "references/speaking-provider-cards.md"):
        text = texts.get(path, "")
        for heading, provider in (("ÖSD", "osd"), ("Goethe", "goethe"), ("telc", "telc")):
            block = _heading_block(text, heading)
            if not block:
                issues.append(Issue("MISSING_PROVIDER_CARD", path, heading))
                continue
            for source_id in _citation_ids(block):
                cited_provider = _provider_for_id(source_id)
                if cited_provider and cited_provider != provider:
                    issues.append(Issue("FOREIGN_PROVIDER_CITATION", path, f"{heading}: {source_id}"))
                if source_id not in source_ids:
                    issues.append(Issue("UNRESOLVED_LEDGER_CITATION", path, source_id))


def _validate_acceptance(text: str, issues: list[Issue]) -> None:
    path = "references/acceptance-prompts.md"
    lines = text.splitlines()
    rows = [_row_cells(line) for line in lines if re.match(r"^\| R\d+ \|", line)]
    if not rows:
        issues.append(Issue("MISSING_ACCEPTANCE_CASES", path, "no R-cases found"))
        return

    row_ids: list[str] = []
    for row in rows:
        if len(row) != 6:
            issues.append(Issue("ACCEPTANCE_COLUMNS", path, f"{row[0]} has {len(row)} columns"))
        row_ids.append(row[0])

    expected_count = max(MIN_ACCEPTANCE_CASES, len(row_ids))
    expected_ids = [f"R{number:02d}" for number in range(1, expected_count + 1)]
    if row_ids != expected_ids:
        issues.append(
            Issue(
                "NONSEQUENTIAL_ACCEPTANCE_IDS",
                path,
                f"expected canonical sequence R01-R{expected_count:02d}",
            )
        )

    header = next((line for line in lines if line.startswith("| ID |")), "")
    if tuple(_row_cells(header)) != ACCEPTANCE_HEADERS:
        issues.append(
            Issue(
                "ACCEPTANCE_SCHEMA",
                path,
                "matrix header does not match the six-column contract",
            )
        )


def validate(root: pathlib.Path, as_of: dt.date | None = None) -> list[Issue]:
    """Return every deterministic release issue found beneath *root*."""

    root = root.resolve()
    as_of = as_of or dt.date.today()
    issues: list[Issue] = []
    _validate_paths(root, issues)

    text_paths = set(CORE_FILES) | {
        "references/writing-provider-cards.md",
        "references/speaking-provider-cards.md",
    }
    texts = {path: _read(root, path, issues) for path in text_paths}
    _, snapshot = _validate_metadata(root, texts, issues)
    source_ids = _validate_source_ledger(
        texts["references/version-ledger.md"], snapshot, as_of, issues
    )
    _validate_change_log(texts["references/version-ledger.md"], source_ids, issues)
    _validate_provider_profiles(texts, issues)
    _validate_provider_cards(texts, source_ids, issues)
    _validate_acceptance(texts["references/acceptance-prompts.md"], issues)
    return sorted(set(issues))


def _date_argument(value: str) -> dt.date:
    try:
        return dt.date.fromisoformat(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("expected YYYY-MM-DD") from exc


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=pathlib.Path,
        default=pathlib.Path(__file__).resolve().parents[1],
        help="skill repository root (default: parent of scripts/)",
    )
    parser.add_argument(
        "--as-of",
        type=_date_argument,
        default=None,
        help="freshness date in YYYY-MM-DD (default: today)",
    )
    parser.add_argument("--json", action="store_true", help="emit machine-readable output")
    return parser


def main() -> int:
    args = _parser().parse_args()
    as_of = args.as_of or dt.date.today()
    issues = validate(args.root, as_of)
    if args.json:
        print(
            json.dumps(
                {
                    "ok": not issues,
                    "root": str(args.root.resolve()),
                    "as_of": as_of.isoformat(),
                    "issues": [issue.as_dict() for issue in issues],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    elif issues:
        print(f"Release validation failed with {len(issues)} issue(s):")
        for issue in issues:
            print(f"- {issue.code} [{issue.path}]: {issue.message}")
    else:
        print(f"Release validation passed as of {as_of.isoformat()}.")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
