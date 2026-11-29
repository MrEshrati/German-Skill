#!/usr/bin/env python3
"""Run deterministic, read-only release checks for the German coach.

The validator checks repository evidence and maintenance records. It deliberately
does not make network requests or decide whether a provider claim is true; live
official-source review and behavioral forward-testing remain human release gates.
"""

from __future__ import annotations

import argparse
import dataclasses
import datetime as dt
import hashlib
import html
import json
import math
import pathlib
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from collections.abc import Iterable


_SEMVER_IDENTIFIER = r"(?:0|[1-9][0-9]*|[0-9]*[A-Za-z-][0-9A-Za-z-]*)"
SEMVER_RE = re.compile(
    r"(?P<major>0|[1-9][0-9]*)\.(?P<minor>0|[1-9][0-9]*)\.(?P<patch>0|[1-9][0-9]*)"
    rf"(?:-(?P<prerelease>{_SEMVER_IDENTIFIER}(?:\.{_SEMVER_IDENTIFIER})*))?"
    r"(?:\+(?P<build>[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
)
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
SOURCE_ID_RE = re.compile(r"\b[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+\b")
LOCAL_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
ROUTED_PATH_RE = re.compile(r"`((?:references|scripts|tests)/[A-Za-z0-9._/#-]+)`")
PROFILE_CITATION_RE = re.compile(r"\[([^\]\n]+)\]")

PRACTICE_MEDIA = (
    ("references/testdaf-mini-rehearsal.md", "## Media and verification", "assets", "testdaf-mini-*.mp3"),
    ("references/testdaf-listening-audio.md", "## Recording provenance", "assets/testdaf-listening-audio", "*.mp3"),
    ("references/testdaf-listening-transfer.md", "## Recording provenance", "assets/testdaf-listening-transfer/audio", "*.mp3"),
    ("references/testdaf-listening-video.md", "## Video provenance", "assets/testdaf-listening-video", "*.mp4"),
    ("references/testdaf-speaking-audio.md", "## Recording provenance", "assets/testdaf-speaking-audio", "*.mp3"),
    ("references/testdaf-speaking-transfer.md", "## Recording provenance", "assets/testdaf-speaking-transfer/audio", "*.mp3"),
    ("references/testdaf-starter-drill-guide.md", "## Starter audio production record", "assets", "testdaf-starter-*.mp3"),
    ("references/telc-c1-hochschule-coaching.md", "## Recording provenance", "assets/telc-c1-hochschule", "*.mp3"),
    ("references/goethe-c1-coaching.md", "## Recording provenance", "assets/goethe-c1", "*.mp3"),
    ("references/dsh-coaching.md", "## Recording provenance", "assets/dsh", "*.mp3"),
)
PRACTICE_MEDIA_HEADERS = ("Track", "Decoded duration", "SHA-256")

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

CSI_FILES = (
    "references/self-improvement-protocol.md",
    "references/improvement-taxonomy.md",
    "references/improvement-report-standard.md",
    "assets/improvement-report-template.md",
    "references/improvement-report-analysis.md",
    "references/improvement-maintenance-workflow.md",
    "references/improvement-backlog.md",
    "assets/improvement-case-template.md",
    "scripts/validate_improvement_report.py",
    "scripts/analyze_improvement_reports.py",
    "scripts/manage_improvement_backlog.py",
    "tests/test_improvement_report_standard.py",
    "tests/test_improvement_reports.py",
    "tests/test_improvement_backlog.py",
    "references/release-source-review-2.2.0.md",
)

PROFILE_SPECS = {
    "references/exam-osd-zb2.md": ("osd", "OSD-"),
    "references/exam-goethe-b2.md": ("goethe", "G-"),
    "references/exam-telc-b2.md": ("telc", "T-"),
}

TESTDAF_PROFILES = {
    "references/exam-testdaf-digital.md": (
        "testdaf-digital",
        ("Format and delivery", "Complete task inventory", "Evaluation and the 4×4 target", "Source records"),
    ),
    "references/exam-testdaf-paper.md": (
        "testdaf-paper",
        ("Delivery, instructions, and aids", "Reading", "Listening", "Writing", "Speaking",
         "Scoring and the four-section target", "Results, review, and retakes", "Source records"),
    ),
}

PROFILE_REGISTRY = {
    "osd-zb2": ("references/exam-osd-zb2.md", "references/version-ledger.md", "osd"),
    "goethe-b2": ("references/exam-goethe-b2.md", "references/version-ledger.md", "goethe"),
    "telc-b2": ("references/exam-telc-b2.md", "references/version-ledger.md", "telc"),
    "testdaf-digital": ("references/exam-testdaf-digital.md", "references/testdaf-source-ledger.md", "testdaf-digital"),
    "testdaf-paper": ("references/exam-testdaf-paper.md", "references/testdaf-source-ledger.md", "testdaf-paper"),
}

PROFILE_REGISTRY_HEADERS = ("Profile", "Resource", "Source ledger", "Snapshot", "Status")
READING_LEDGER = "references/testdaf-reading-source-ledger.md"
READING_FILES = (
    READING_LEDGER,
    "references/testdaf-reading-digital.md",
    "references/testdaf-reading-paper.md",
    "references/academic-reading-practice.md",
    "references/academic-reading-keys.md",
    "assets/testdaf-reading-d7.svg",
    "references/reading-strategy-cards.md",
    "references/receptive-diagnostics.md",
)
READING_COVERAGE_HEADERS = ("ID", "Format", "Type", "Card", "Original task", "Coach key")
READING_TASKS = {
    **{f"D{n}": "Digital" for n in range(1, 8)},
    **{f"P{n}": "Paper" for n in range(1, 4)},
}
LISTENING_LEDGER = "references/testdaf-listening-source-ledger.md"
LISTENING_FILES = (
    LISTENING_LEDGER,
    "references/testdaf-listening-digital.md",
    "references/testdaf-listening-paper.md",
    "references/academic-listening-practice.md",
    "references/original-listening-stimuli.md",
    "references/academic-listening-keys.md",
    "references/listening-media-contract.md",
    "references/listening-strategy-cards.md",
    "references/receptive-diagnostics.md",
)
LISTENING_COVERAGE_HEADERS = (
    "ID", "Format", "Type", "Card", "Learner task", "Stimulus spec", "Coach key", "Media state",
)
LISTENING_TASKS = {
    **{f"D{n}": "Digital" for n in range(1, 8)},
    **{f"P{n}": "Paper" for n in range(1, 4)},
}
WRITING_LEDGER = "references/testdaf-writing-source-ledger.md"
WRITING_FILES = (
    WRITING_LEDGER,
    "references/testdaf-writing-digital.md",
    "references/testdaf-writing-paper.md",
    "references/academic-writing-practice.md",
    "references/academic-writing-coach-guide.md",
    "references/advanced-writing-feedback.md",
    "assets/testdaf-writing-preferences.svg",
    "references/writing-provider-cards.md",
    "references/writing-evaluation-protocol.md",
)
WRITING_COVERAGE_HEADERS = ("ID", "Format", "Type", "Card", "Original task", "Coach guide")
WRITING_TASKS = {"D1": "Digital", "D2": "Digital", "P1": "Paper"}
WRITING_CONTROLLING_SOURCES = {"WRITE-D-01", "WRITE-D-02", "WRITE-P-01", "WRITE-P-02"}
SPEAKING_LEDGER = "references/testdaf-speaking-source-ledger.md"
SPEAKING_FILES = (
    SPEAKING_LEDGER,
    "references/testdaf-speaking-digital.md",
    "references/testdaf-speaking-paper.md",
    "references/academic-speaking-practice.md",
    "references/original-speaking-stimuli.md",
    "references/academic-speaking-coach-guide.md",
    "references/advanced-speaking-feedback.md",
    "references/testdaf-speaking-control.md",
    "assets/testdaf-speaking-learning-spaces.svg",
    "references/speaking-provider-cards.md",
    "references/speaking-exam-protocol.md",
)
SPEAKING_COVERAGE_HEADERS = (
    "ID", "Format", "Type", "Card", "Learner task", "Stimulus spec", "Coach guide", "Media state",
)
SPEAKING_TASKS = {
    **{f"D{n}": "Digital" for n in range(1, 8)},
    **{f"P{n}": "Paper" for n in range(1, 8)},
}
SPEAKING_CONTROLLING_SOURCES = {"SPEAK-D-01", "SPEAK-D-02", "SPEAK-P-01", "SPEAK-P-02"}
PLAN_LEDGER = "references/testdaf-plan-source-ledger.md"
PLAN_APPLICATION = "references/testdaf-c1-c2-adaptive-plan.md"
PLAN_EXAMPLES = "references/testdaf-c1-c2-plan-examples.md"
PLAN_FILES = (
    PLAN_APPLICATION,
    "references/advanced-learning-design-evidence.md",
    PLAN_LEDGER,
    PLAN_EXAMPLES,
    "references/adaptive-learning-plan.md",
    "references/learning-design-evidence.md",
)
PLAN_TRACK_HEADERS = ("ID", "Goal", "Evidence basis", "Planning scope")
PLAN_TRACKS = {"ADMISSION-4", "STRETCH-5", "GENERAL-C2"}
PLAN_SECTION_HEADERS = ("Section", "Workflow", "Original practice", "Condition")
PLAN_SECTION_ROUTES = {
    "Lesen": ("references/reading-strategy-cards.md", "references/academic-reading-practice.md"),
    "Hören": ("references/listening-media-contract.md", "references/academic-listening-practice.md"),
    "Schreiben": ("references/writing-evaluation-protocol.md", "references/academic-writing-practice.md"),
    "Sprechen": ("references/testdaf-speaking-control.md", "references/academic-speaking-practice.md"),
}
PLAN_BUDGET_HEADERS = ("Block", "Minutes", "Status", "Purpose / evidence", "Completion / follow-up")

RESULT_LEDGER = "references/testdaf-result-source-ledger.md"
MOCK_LEDGER = "references/testdaf-mock-source-ledger.md"
READINESS_LEDGER = "references/testdaf-readiness-source-ledger.md"
MOCK_PROTOCOL = "references/testdaf-mock-protocol.md"
READINESS_PROTOCOL = "references/readiness-decision-protocol.md"
READINESS_EVIDENCE = "references/assessment-calibration-evidence.md"
DECISION_FILES = (
    "references/testdaf-result-interpretation.md", RESULT_LEDGER,
    MOCK_PROTOCOL, MOCK_LEDGER, READINESS_LEDGER,
    "references/testdaf-requirement-comparison.md",
    "scripts/check_testdaf_results.py", "tests/test_check_testdaf_results.py",
    READINESS_PROTOCOL, READINESS_EVIDENCE,
)
DECISION_LEDGERS = {
    RESULT_LEDGER: ("Result", "RESULT-", {"RESULT-D-01", "RESULT-P-01", "RESULT-C-01", "RESULT-C-02", "RESULT-C-03"}),
    MOCK_LEDGER: ("Mock", "MOCK-", {"MOCK-D-01", "MOCK-P-01", "MOCK-C-01"}),
    READINESS_LEDGER: ("Readiness", "READY-", {"READY-D-01", "READY-P-01"}),
}
MOCK_INVENTORIES = {
    "Digital": {f"{section}-D{number}" for section, count in
                (("Lesen", 7), ("Hören", 7), ("Schreiben", 2), ("Sprechen", 7))
                for number in range(1, count + 1)},
    "Paper": {f"{section}-P{number}" for section, count in
              (("Lesen", 3), ("Hören", 3), ("Schreiben", 1), ("Sprechen", 7))
              for number in range(1, count + 1)},
}
MOCK_INVENTORY_HEADERS = {
    "Digital": ("Task", "Required complete input/response inventory", "Cited demo timing or exposure condition"),
    "Paper": ("Task", "Required complete input/response inventory", "Selected public-model condition"),
}
MOCK_STATE_HEADERS = ("State", "Action", "Exit")
MOCK_STATES = {"M3", "M4", "M5", "MX", "M6", "M7", "M8"}
MOCK_REPORT_HEADERS = (
    "Section", "Coverage and original artifact", "Conditions / exposure / assistance",
    "Supported assessment", "Unobserved evidence and next check",
)
READINESS_ELIGIBILITY_HEADERS = ("State", "TestDaF/advanced application", "Permitted use")
READINESS_REPORT_HEADERS = (
    "Section", "Target", "Official result / provenance", "Fresh task evidence / conditions",
    "Eligibility / confidence", "Gap and next test",
)
DECISION_SECTIONS = {"Lesen", "Hören", "Schreiben", "Sprechen"}

UPGRADE_FILES = (
    "references/testdaf-c1-c2-upgrade-roadmap.md",
    "references/research-preservation-map.md",
    "references/cefr-c1-c2-standard.md",
    "references/university-language-requirements.md",
    "references/testdaf-source-ledger.md",
    *TESTDAF_PROFILES,
    *READING_FILES,
    *LISTENING_FILES,
    *WRITING_FILES,
    *SPEAKING_FILES,
    *PLAN_FILES,
    *DECISION_FILES,
)
LEGACY_EVIDENCE = "references/release-evidence-1.0.0.md"
RELEASE_STREAMS = (
    "Live-source review",
    "Deterministic checks",
    "Skill-package validation",
    "Independent behavioural tests",
)

ADVANCED_SOURCE_HEADERS = (
    "ID", "Evidence type / issuer", "Document/version and direct source", "Reviewed",
    "Supported claim / location", "Status and limits",
)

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


@dataclasses.dataclass(frozen=True)
class Version:
    major: int
    minor: int
    patch: int
    prerelease: str | None

    @classmethod
    def parse(cls, value: str | None) -> Version | None:
        match = SEMVER_RE.fullmatch(value or "")
        if not match:
            return None
        return cls(*(int(match[key]) for key in ("major", "minor", "patch")), match["prerelease"])

    @property
    def stable(self) -> bool:
        return self.prerelease is None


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

    parsed = Version.parse(version)
    if parsed and parsed.major >= 1:
        if not (root / "tests/test_validate_release.py").is_file():
            issues.append(
                Issue(
                    "MISSING_RELEASE_TESTS",
                    "tests/test_validate_release.py",
                    "versions based on the stable contract require validator mutation tests",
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

    if parsed and parsed.major >= 2:
        state = _first_match(
            r"^\| Release state \| ([^|]+) \|$", ledger,
            "MISSING_RELEASE_STATE", "references/version-ledger.md", issues,
        )
        allowed = {"Complete", "Candidate"} if parsed.stable else {"Development"}
        if state and state not in allowed:
            issues.append(Issue("RELEASE_STATE_MISMATCH", "references/version-ledger.md",
                                f"{version} requires one of {sorted(allowed)}; found {state!r}"))

    return version, snapshot


def _markdown_anchors(text: str) -> set[str]:
    active = _active_markdown(text)
    anchors: set[str] = set()
    for heading in re.findall(r"^#{1,6}[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$", active, re.MULTILINE):
        heading = re.sub(r"!?\[([^\]]*)\]\([^)]+\)", r"\1", heading)
        heading = re.sub(r"<[^>]+>", "", heading)
        heading = re.sub(r"(?<!\w)(_{1,2})(?=\S)(.+?)(?<=\S)\1(?!\w)", r"\2", heading)
        heading = html.unescape(heading).strip().lower()
        base = "".join(char for char in heading if char.isalnum() or char in "-_ ").replace(" ", "-")
        anchor = base
        suffix = 0
        while anchor in anchors:
            suffix += 1
            anchor = f"{base}-{suffix}"
        anchors.add(anchor)
    anchors.update(html.unescape(value) for _, value in re.findall(
        r"<a\b[^>]*\s(?:name|id)\s*=\s*(['\"])(.*?)\1", active, re.IGNORECASE))
    return anchors


def _validate_paths(root: pathlib.Path, issues: list[Issue], required_files: Iterable[str] = CORE_FILES) -> None:
    for required in required_files:
        if not (root / required).is_file():
            issues.append(Issue("MISSING_FILE", required, "required file is absent"))

    markdown_paths = [
        root / "SKILL.md",
        root / "README.md",
        *(root / "references").rglob("*.md"),
        *(root / "assets").rglob("*.md"),
    ]
    anchors: dict[pathlib.Path, set[str]] = {}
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
            if target.startswith("<") and ">" in target:
                target = target[1:target.index(">")]
            else:
                target = target.split(maxsplit=1)[0]
            if target.startswith(("https://", "http://", "mailto:", "data:")):
                continue
            target, _, fragment = target.partition("#")
            destination = (path.parent / urllib.parse.unquote(target)).resolve() if target else path
            if not destination.exists():
                issues.append(Issue("BROKEN_LOCAL_LINK", relative, raw_target))
                continue
            if fragment and destination.is_file() and destination.suffix.lower() == ".md":
                if destination not in anchors:
                    try:
                        anchors[destination] = _markdown_anchors(destination.read_text(encoding="utf-8"))
                    except UnicodeDecodeError:
                        continue  # The document scan reports invalid UTF-8 at its own path.
                if urllib.parse.unquote(fragment) not in anchors[destination]:
                    issues.append(Issue("BROKEN_LOCAL_ANCHOR", relative, raw_target))

        for routed in ROUTED_PATH_RE.findall(text):
            target = routed.split("#", 1)[0]
            if not (root / target).is_file():
                issues.append(Issue("BROKEN_ROUTED_RESOURCE", relative, routed))


def _validate_practice_media(root: pathlib.Path, issues: list[Issue]) -> None:
    """Check the published file inventory and hashes, without claiming acoustic review."""
    for guide, heading, directory, pattern in PRACTICE_MEDIA:
        if not (root / guide).is_file():
            continue
        text = _active_markdown(_read(root, guide, issues))
        table = _section_table(text, heading, guide, issues)
        if not table or tuple(table[0]) != PRACTICE_MEDIA_HEADERS:
            issues.append(Issue("PRACTICE_MEDIA_SCHEMA", guide, "expected Track, Decoded duration and SHA-256"))
            continue
        recorded: set[str] = set()
        for row in table[1:]:
            if len(row) != len(PRACTICE_MEDIA_HEADERS):
                issues.append(Issue("PRACTICE_MEDIA_COLUMNS", guide, "expected three media columns"))
                continue
            track, duration, digest = row
            match = re.fullmatch(r"`([\w.-]+\.(?:mp3|mp4))`", track)
            if match is None or not pathlib.PurePath(match[1]).match(pattern):
                issues.append(Issue("INVALID_PRACTICE_MEDIA_TRACK", guide, track))
                continue
            name = match[1]
            if name in recorded:
                issues.append(Issue("DUPLICATE_PRACTICE_MEDIA", guide, name))
            recorded.add(name)
            try:
                seconds = float(duration.removesuffix(" s"))
            except ValueError:
                seconds = math.nan
            if not duration.endswith(" s") or not math.isfinite(seconds) or seconds <= 0:
                issues.append(Issue("INVALID_PRACTICE_MEDIA_DURATION", guide, f"{name}: {duration}"))
            expected_digest = re.fullmatch(r"`([0-9a-f]{64})`", digest)
            if expected_digest is None:
                issues.append(Issue("INVALID_PRACTICE_MEDIA_HASH", guide, name))
            asset = f"{directory}/{name}"
            clip = root / asset
            if not clip.is_file():
                issues.append(Issue("MISSING_PRACTICE_MEDIA", asset, f"listed in {guide}"))
                continue
            if not clip.stat().st_size:
                issues.append(Issue("EMPTY_PRACTICE_MEDIA", asset, f"listed in {guide}"))
            elif expected_digest and hashlib.sha256(clip.read_bytes()).hexdigest() != expected_digest[1]:
                issues.append(Issue("PRACTICE_MEDIA_HASH_MISMATCH", asset, f"differs from {guide}"))
        for clip in sorted((root / directory).glob(pattern)):
            if clip.is_file() and clip.name not in recorded:
                issues.append(Issue("UNLISTED_PRACTICE_MEDIA", clip.relative_to(root).as_posix(), guide))


def _profile_snapshot(text: str, path: str, issues: list[Issue]) -> dt.date | None:
    if path in PROFILE_SPECS:
        pattern = r"full official-source recheck:\s*(\d{4}-\d{2}-\d{2})"
    elif path.endswith("exam-testdaf-digital.md"):
        pattern = r"Research snapshot:\s*\*\*(\d{4}-\d{2}-\d{2})\*\*"
    else:
        pattern = r"Verified on\s*\*\*(\d{4}-\d{2}-\d{2})\*\*"
    value = _first_match(pattern, text, "MISSING_PROFILE_SNAPSHOT", path, issues)
    return _parse_date(value, "INVALID_PROFILE_SNAPSHOT", path, issues) if value else None


def _validate_profile_registry(
    texts: dict[str, str],
    version: Version | None,
    snapshot: dt.date | None,
    as_of: dt.date,
    issues: list[Issue],
) -> dict[str, dt.date]:
    """Bound each provider to its actual profile review, never the integration date."""
    path = "references/version-ledger.md"
    ledger = texts[path]
    native = {
        provider: _profile_snapshot(texts[resource], resource, issues)
        for resource, (provider, _) in PROFILE_SPECS.items()
    }
    for resource, (provider, _) in TESTDAF_PROFILES.items():
        if resource in texts:
            native[provider] = _profile_snapshot(texts[resource], resource, issues)

    if "## Profile registry" not in ledger:
        if version and version.major >= 2:
            issues.append(Issue("MISSING_PROFILE_REGISTRY", path, "2.x requires all five isolated profiles"))
        return {key: value for key, value in native.items() if value is not None}

    table = _section_table(ledger, "## Profile registry", path, issues)
    if not table or tuple(table[0]) != PROFILE_REGISTRY_HEADERS:
        issues.append(Issue("PROFILE_REGISTRY_SCHEMA", path, "expected five profile registry columns"))
        return {key: value for key, value in native.items() if value is not None}
    seen: set[str] = set()
    for row in table[1:]:
        if len(row) != len(PROFILE_REGISTRY_HEADERS):
            issues.append(Issue("PROFILE_REGISTRY_COLUMNS", path, "expected five fields for each profile"))
            continue
        name, resource, source_ledger, date, status = (cell.strip("`") for cell in row)
        if name in seen:
            issues.append(Issue("DUPLICATE_PROFILE", path, name))
        seen.add(name)
        if name not in PROFILE_REGISTRY:
            issues.append(Issue("UNKNOWN_PROFILE", path, name))
            continue
        expected_resource, expected_ledger, provider = PROFILE_REGISTRY[name]
        if resource != expected_resource or source_ledger != expected_ledger:
            issues.append(Issue("PROFILE_RESOURCE_MISMATCH", path, f"{name}: unexpected resource or source ledger"))
        if status not in {"Active", "Research-only"}:
            issues.append(Issue("INVALID_PROFILE_STATUS", path, f"{name}: {status!r}"))
        date_value = _parse_date(date, "INVALID_PROFILE_SNAPSHOT", path, issues)
        if not date_value:
            continue
        if date_value > as_of:
            issues.append(Issue("PROFILE_FROM_FUTURE", path, f"{name}: {date_value} > {as_of}"))
        if version and version.major >= 2 and snapshot and date_value > snapshot:
            issues.append(Issue("PROFILE_AFTER_INTEGRATION", path, f"{name}: {date_value} > {snapshot}"))
        if native.get(provider) != date_value:
            issues.append(Issue("PROFILE_SNAPSHOT_MISMATCH", expected_resource,
                                f"profile has {native.get(provider)}; registry has {date_value}"))
    for name in PROFILE_REGISTRY.keys() - seen:
        issues.append(Issue("MISSING_PROFILE", path, name))
    # Use the dated profile itself when a registry has been relabelled. Otherwise
    # an integration-only edit could silently freshen the provider's evidence.
    return {key: value for key, value in native.items() if value is not None}


def _validate_scorer_snapshot(text: str, profiles: dict[str, dt.date], issues: list[Issue]) -> None:
    path = "scripts/score_b2.py"
    value = _first_match(r'^SNAPSHOT_DATE\s*=\s*"(\d{4}-\d{2}-\d{2})"$', text,
                         "MISSING_SCORER_SNAPSHOT", path, issues)
    date = _parse_date(value, "INVALID_SCORER_SNAPSHOT", path, issues) if value else None
    if date:
        for provider in ("osd", "goethe", "telc"):
            if profiles.get(provider) and date != profiles[provider]:
                issues.append(Issue("SCORER_SNAPSHOT_MISMATCH", path,
                                    f"{provider} profile has {profiles[provider]}; scorer has {date}"))


def _validate_source_ledger(
    rows: list[list[str]],
    path: str,
    snapshot: dt.date | None,
    as_of: dt.date,
    issues: list[Issue],
    profiles: dict[str, dt.date],
    staged: bool = False,
) -> set[str]:
    source_ids: set[str] = set()
    for row_number, row in enumerate(rows, start=1):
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
            provider_id = _provider_for_id(source_id)
            bound = profiles.get(provider_id, snapshot)
            if provider_id == "testdaf":
                available = [profiles[key] for key in ("testdaf-digital", "testdaf-paper") if key in profiles]
                bound = min(available) if available else snapshot
            if bound and retrieved > bound:
                issues.append(
                    Issue("SOURCE_AFTER_SNAPSHOT", path, f"{source_id}: {retrieved} > {bound}")
                )
            if retrieved > as_of:
                issues.append(Issue("SOURCE_FROM_FUTURE", path, f"{source_id}: {retrieved} > {as_of}"))

            provider = record["Issuer"].casefold()
            is_provider = provider_id is not None or any(
                name in provider for name in ("ösd", "goethe", "telc", "testdaf", "g.a.s.t.")
            )
            is_official = "official" in record["Evidence type"].casefold()
            status = record["Status"].casefold()
            is_active = status.startswith("active") or (
                staged and not status.startswith(("superseded", "unresolved"))
            )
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
    if source_id.startswith(("TD-D-", "READ-D-", "LIST-D-", "WRITE-D-", "SPEAK-D-")):
        return "testdaf-digital"
    if source_id.startswith(("TD-P-", "READ-P-", "LIST-P-", "WRITE-P-", "SPEAK-P-")):
        return "testdaf-paper"
    if source_id.startswith(("TD-C-", "TD-A-")):
        return "testdaf"
    if source_id.startswith(("RESULT-D-", "RESULT-P-", "RESULT-C-", "RESULT-S-", "RESULT-X-",
                             "MOCK-", "READY-D-", "READY-P-", "READY-C-")):
        return "testdaf"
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


def _source_tables(text: str, path: str, issues: list[Issue]) -> list[list[str]]:
    """Read all TestDaF source tables, including shared/admission evidence."""
    rows: list[list[str]] = []
    in_source_table = False
    separator = False
    tables = 0
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            in_source_table = False
            continue
        cells = _row_cells(line)
        if cells and cells[0] == "ID":
            in_source_table = True
            separator = True
            tables += 1
            if tuple(cells) != SOURCE_HEADERS:
                issues.append(Issue("SOURCE_LEDGER_SCHEMA", path, "expected exactly 11 source columns"))
            continue
        if in_source_table:
            if separator:
                if not _is_separator(cells):
                    issues.append(Issue("MALFORMED_TABLE", path, "source table separator is missing"))
                separator = False
            else:
                rows.append(cells)
    if not tables or not rows:
        issues.append(Issue("MISSING_SOURCE_TABLE", path, "no complete TestDaF source records"))
    return rows


def _validate_testdaf_profiles(
    texts: dict[str, str], source_ids: set[str], issues: list[Issue],
) -> None:
    ledger_path = "references/testdaf-source-ledger.md"
    statuses = {row[0]: row[-1].strip().casefold()
                for row in _source_tables(texts.get(ledger_path, ""), ledger_path, [])}
    # Retiring core structure/evaluation support cannot leave its profile active.
    # Historical staged verification labels remain valid; unresolved media and
    # alternate-access records are intentionally not controlling sources here.
    controls = {
        "references/exam-testdaf-digital.md": ("TD-D-01", "TD-D-02"),
        "references/exam-testdaf-paper.md": ("TD-P-01", "TD-P-02"),
    }
    for path, (provider, headings) in TESTDAF_PROFILES.items():
        if path not in texts:
            continue
        for source_id in controls[path]:
            if statuses.get(source_id, "").startswith(("unresolved", "superseded")):
                issues.append(Issue("INACTIVE_TESTDAF_CONTROL_SOURCE", ledger_path,
                                    f"{source_id}: retire or replace the dependent profile claims"))
        text = texts[path]
        for heading in headings:
            if not _heading_block(text, heading):
                issues.append(Issue("MISSING_PROVIDER_SECTION", path, heading))
        citations = _citation_ids(text)
        if not citations:
            issues.append(Issue("MISSING_PROVIDER_CITATIONS", path, "profile has no source-linked claims"))
        for source_id in citations:
            cited_provider = _provider_for_id(source_id)
            if cited_provider not in {provider, "testdaf"}:
                issues.append(Issue("FOREIGN_PROVIDER_CITATION", path, source_id))
            elif source_id not in source_ids:
                issues.append(Issue("UNRESOLVED_LEDGER_CITATION", path, source_id))


def _validate_advanced_sources(
    text: str, as_of: dt.date, issues: list[Issue],
) -> set[str]:
    path = "references/cefr-c1-c2-standard.md"
    table = _section_table(text, "## Source and preservation record", path, issues)
    if not table:
        return set()
    if tuple(table[0]) != ADVANCED_SOURCE_HEADERS:
        issues.append(Issue("ADVANCED_SOURCE_SCHEMA", path, "expected six advanced source columns"))
    review = _first_match(r"Research review:\s*\*\*(\d{4}-\d{2}-\d{2})\*\*", text,
                          "MISSING_ADVANCED_REVIEW", path, issues)
    review_date = _parse_date(review, "INVALID_ADVANCED_REVIEW", path, issues) if review else None
    ids: set[str] = set()
    for row in table[1:]:
        if len(row) != len(ADVANCED_SOURCE_HEADERS):
            issues.append(Issue("ADVANCED_SOURCE_COLUMNS", path, "expected six advanced source fields"))
            continue
        source_id = row[0]
        if not SOURCE_ID_RE.fullmatch(source_id) or not source_id.startswith("ADV-"):
            issues.append(Issue("INVALID_SOURCE_ID", path, source_id))
        elif source_id in ids:
            issues.append(Issue("DUPLICATE_SOURCE_ID", path, source_id))
        ids.add(source_id)
        if not all(row):
            issues.append(Issue("EMPTY_SOURCE_FIELD", path, source_id))
        date = _parse_date(row[3], "INVALID_RETRIEVAL_DATE", path, issues)
        if date:
            if review_date and date > review_date:
                issues.append(Issue("SOURCE_AFTER_SNAPSHOT", path, f"{source_id}: {date} > {review_date}"))
            if date > as_of:
                issues.append(Issue("SOURCE_FROM_FUTURE", path, f"{source_id}: {date} > {as_of}"))
            # The advanced reference documents a quarterly review for these live
            # pages. Its stable Companion Volume edition is reviewed separately
            # at integration and does not acquire an invented 92-day expiry.
            if source_id.startswith(("ADV-COE-", "ADV-TD-")) and (as_of - date).days > 92:
                issues.append(Issue("STALE_ADVANCED_SOURCE", path, f"{source_id}: {(as_of - date).days} days old"))
        if not re.search(r"https://[^\s)>]+", row[2]) or "http://" in row[2]:
            issues.append(Issue("INVALID_SOURCE_URL", path, source_id))
    if not ids:
        issues.append(Issue("MISSING_SOURCE_TABLE", path, "no advanced source records"))
    return ids


def _validate_release_evidence(
    root: pathlib.Path, version: str | None, parsed: Version | None,
    snapshot: dt.date | None, issues: list[Issue],
) -> None:
    if not parsed or parsed.major < 1:
        return
    legacy_text = _read(root, LEGACY_EVIDENCE, issues)
    if legacy_text.strip():
        legacy_table = _section_table(legacy_text, "## Release identity", LEGACY_EVIDENCE, issues)
        legacy_identity = {row[0]: row[1].strip("`") for row in legacy_table[1:] if len(row) == 2}
        if (not legacy_table or tuple(legacy_table[0]) != ("Field", "Value")
                or legacy_identity.get("Version") != "1.0.0"
                or not legacy_identity.get("Evidence status", "").startswith("Complete")
                or not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", legacy_identity.get("Frozen candidate commit", ""))):
            issues.append(Issue("INVALID_LEGACY_EVIDENCE", LEGACY_EVIDENCE,
                                "preserved 1.0.0 identity and complete frozen-candidate record are required"))
    elif (root / LEGACY_EVIDENCE).is_file():
        issues.append(Issue("INVALID_LEGACY_EVIDENCE", LEGACY_EVIDENCE, "the preserved attestation is empty"))
    if not parsed.stable:
        return
    # The original release's attestation predates the structured stream schema.
    # Preserve it without rewriting its frozen historical evidence.
    if version == "1.0.0":
        return
    path = f"references/release-evidence-{version}.md"
    text = _read(root, path, issues)
    if not text.strip():
        if (root / path).is_file():
            issues.append(Issue("INVALID_RELEASE_EVIDENCE", path, "the current release attestation is empty"))
        return
    table = _section_table(text, "## Release identity", path, issues)
    identity: dict[str, str] = {}
    if table:
        if tuple(table[0]) != ("Field", "Value"):
            issues.append(Issue("RELEASE_EVIDENCE_SCHEMA", path, "identity must use Field | Value"))
        for row in table[1:]:
            if len(row) != 2:
                issues.append(Issue("RELEASE_EVIDENCE_COLUMNS", path, "identity requires two fields"))
                continue
            if row[0] in identity:
                issues.append(Issue("DUPLICATE_EVIDENCE_FIELD", path, row[0]))
            identity[row[0]] = row[1].strip("`")
    for field, expected in (("Version", version), ("Source snapshot", str(snapshot)), ("Evidence status", "Complete")):
        if identity.get(field) != expected:
            issues.append(Issue("RELEASE_EVIDENCE_MISMATCH", path, f"{field} must be {expected!r}"))
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", identity.get("Frozen candidate commit", "")):
        issues.append(Issue("INVALID_CANDIDATE_COMMIT", path, "a full lowercase Git object ID is required"))
    gates = _section_table(text, "## Gate results", path, issues)
    streams: dict[str, tuple[str, str]] = {}
    if gates:
        if tuple(gates[0]) != ("Stream", "Result", "Evidence"):
            issues.append(Issue("RELEASE_GATES_SCHEMA", path, "gates must use Stream | Result | Evidence"))
        for row in gates[1:]:
            if len(row) != 3:
                issues.append(Issue("RELEASE_GATES_COLUMNS", path, "each stream requires three fields"))
                continue
            stream, result, evidence = row
            if stream in streams:
                issues.append(Issue("DUPLICATE_RELEASE_STREAM", path, stream))
            streams[stream] = (result, evidence)
    if set(streams) != set(RELEASE_STREAMS):
        issues.append(Issue("RELEASE_STREAMS_MISMATCH", path, "all four distinct release streams are required"))
    for stream, (result, evidence) in streams.items():
        if result != "PASS" or not evidence or evidence.casefold() in {"pending", "todo", "not run", "n/a", "unavailable", "-"}:
            issues.append(Issue("INCOMPLETE_RELEASE_GATE", path, f"{stream}: requires PASS and an evidence record"))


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


def _validate_reading_sources(
    texts: dict[str, str], as_of: dt.date, issues: list[Issue],
) -> set[str]:
    """Validate the independently dated reading review, not the whole profiles."""
    text = texts.get(READING_LEDGER, "")
    if not text.strip():
        issues.append(Issue("EMPTY_READING_LEDGER", READING_LEDGER, "reading source evidence is empty"))
        return set()
    value = _first_match(r"^Reading review:\s*\*\*(\d{4}-\d{2}-\d{2})\*\*", text,
                         "MISSING_READING_SNAPSHOT", READING_LEDGER, issues)
    snapshot = _parse_date(value, "INVALID_READING_SNAPSHOT", READING_LEDGER, issues) if value else None
    if snapshot and snapshot > as_of:
        issues.append(Issue("READING_SNAPSHOT_FROM_FUTURE", READING_LEDGER, str(snapshot)))
    table = _section_table(text, "## Active source ledger", READING_LEDGER, issues)
    if table and tuple(table[0]) != SOURCE_HEADERS:
        issues.append(Issue("SOURCE_LEDGER_SCHEMA", READING_LEDGER, "expected exactly 11 source columns"))
    if not table or len(table) < 2:
        issues.append(Issue("EMPTY_READING_LEDGER", READING_LEDGER, "reading source records are missing"))
    return _validate_source_ledger(table[1:] if table else [], READING_LEDGER, snapshot,
                                   as_of, issues, {}, staged=True)


def _validate_reading_coverage(texts: dict[str, str], source_ids: set[str], issues: list[Issue]) -> None:
    """Check complete routes and source resolution; not external truth or key validity."""
    path = "references/reading-strategy-cards.md"
    table = _section_table(texts[path], "### TestDaF reading coverage", path, issues)
    if table and tuple(table[0]) != READING_COVERAGE_HEADERS:
        issues.append(Issue("READING_COVERAGE_SCHEMA", path, "expected six coverage columns"))
    seen: set[str] = set()
    for row in table[1:]:
        if len(row) != len(READING_COVERAGE_HEADERS):
            issues.append(Issue("READING_COVERAGE_COLUMNS", path, str(row)))
            continue
        task, fmt, name, card, practice, key = row
        if task in seen:
            issues.append(Issue("DUPLICATE_READING_TASK", path, task))
        seen.add(task)
        expected_format = READING_TASKS.get(task)
        if not expected_format or fmt != expected_format:
            issues.append(Issue("READING_FORMAT_MISMATCH", path, task))
            continue
        expected_card = f"references/testdaf-reading-{fmt.lower()}.md"
        if not name or card != expected_card or practice != "references/academic-reading-practice.md" or key != "references/academic-reading-keys.md":
            issues.append(Issue("READING_ROUTE_MISMATCH", path, task))
        for resource in (expected_card, "references/academic-reading-practice.md", "references/academic-reading-keys.md"):
            content = texts.get(resource, "")
            section = re.search(rf"^## {re.escape(task)}\s+—[^\n]*\n(.*?)(?=^## |\Z)",
                                content, re.MULTILINE | re.DOTALL)
            if section is None:
                issues.append(Issue("MISSING_READING_TASK_SECTION", resource, task))
            elif not re.sub(r"<!--.*?-->", "", section.group(1), flags=re.DOTALL).strip():
                issues.append(Issue("EMPTY_READING_TASK_SECTION", resource, task))
    for task in READING_TASKS.keys() - seen:
        issues.append(Issue("MISSING_READING_TASK", path, task))
    for resource in (*READING_FILES[:5], path, "references/receptive-diagnostics.md"):
        content = texts.get(resource, "")
        for cited in (source_id for source_id in _citation_ids(content) if source_id.startswith("READ-")):
            if cited not in source_ids:
                issues.append(Issue("UNRESOLVED_READING_CITATION", resource, cited))
    asset = "assets/testdaf-reading-d7.svg"
    try:
        graphic = ET.fromstring(texts.get(asset, ""))
        if graphic.tag != "{http://www.w3.org/2000/svg}svg":
            raise ValueError("expected SVG namespace and root")
    except (ET.ParseError, ValueError) as exc:
        issues.append(Issue("INVALID_READING_GRAPHIC", asset, str(exc)))


def _validate_listening_sources(
    texts: dict[str, str], as_of: dt.date, issues: list[Issue],
) -> set[str]:
    """Listening's source review is independent of reading and whole profiles."""
    text = texts.get(LISTENING_LEDGER, "")
    if not text.strip():
        issues.append(Issue("EMPTY_LISTENING_LEDGER", LISTENING_LEDGER, "listening source evidence is empty"))
        return set()
    value = _first_match(r"^Listening review:\s*\*\*(\d{4}-\d{2}-\d{2})\*\*", text,
                         "MISSING_LISTENING_SNAPSHOT", LISTENING_LEDGER, issues)
    snapshot = _parse_date(value, "INVALID_LISTENING_SNAPSHOT", LISTENING_LEDGER, issues) if value else None
    if snapshot and snapshot > as_of:
        issues.append(Issue("LISTENING_SNAPSHOT_FROM_FUTURE", LISTENING_LEDGER, str(snapshot)))
    table = _section_table(text, "## Active source ledger", LISTENING_LEDGER, issues)
    if table and tuple(table[0]) != SOURCE_HEADERS:
        issues.append(Issue("SOURCE_LEDGER_SCHEMA", LISTENING_LEDGER, "expected exactly 11 source columns"))
    if not table or len(table) < 2:
        issues.append(Issue("EMPTY_LISTENING_LEDGER", LISTENING_LEDGER, "listening source records are missing"))
    return _validate_source_ledger(table[1:] if table else [], LISTENING_LEDGER, snapshot,
                                   as_of, issues, {}, staged=True)


def _validate_listening_coverage(root: pathlib.Path, texts: dict[str, str], source_ids: set[str],
                                 issues: list[Issue]) -> None:
    """Check resource coverage and media disclosure, never acoustics or actual playback."""
    path = "references/listening-strategy-cards.md"
    table = _section_table(texts.get(path, ""), "### TestDaF listening coverage", path, issues)
    if table and tuple(table[0]) != LISTENING_COVERAGE_HEADERS:
        issues.append(Issue("LISTENING_COVERAGE_SCHEMA", path, "expected eight coverage columns"))
    seen: set[str] = set()
    for row in table[1:]:
        if len(row) != len(LISTENING_COVERAGE_HEADERS):
            issues.append(Issue("LISTENING_COVERAGE_COLUMNS", path, str(row)))
            continue
        task, fmt, name, card, learner, stimulus, key, media = row
        if task in seen:
            issues.append(Issue("DUPLICATE_LISTENING_TASK", path, task))
        seen.add(task)
        expected_format = LISTENING_TASKS.get(task)
        if not expected_format or fmt != expected_format:
            issues.append(Issue("LISTENING_FORMAT_MISMATCH", path, task))
            continue
        expected_card = f"references/testdaf-listening-{fmt.lower()}.md"
        expected_resources = (
            expected_card, "references/academic-listening-practice.md",
            "references/original-listening-stimuli.md", "references/academic-listening-keys.md",
        )
        if not name or (card, learner, stimulus, key) != expected_resources:
            issues.append(Issue("LISTENING_ROUTE_MISMATCH", path, task))
        video_status = "Rendered synthetic video (audio fallback)"
        rendered = (
            {"Rendered synthetic (audio adaptation)", video_status}
            if task in {"D4", "D5"} else {"Rendered synthetic"}
        )
        if media in rendered:
            track = task.lower()
            tracks = (track, f"{track}-voices") if task in {"D2", "D4"} else (track,)
            for name in tracks:
                asset = f"assets/testdaf-listening-audio/{name}.mp3"
                clip = root / asset
                if not clip.is_file() or not clip.stat().st_size:
                    issues.append(Issue("MISSING_LISTENING_AUDIO", asset, f"{task} needs a nonempty {name} clip"))
            if media == video_status:
                asset = f"assets/testdaf-listening-video/{track}.mp4"
                clip = root / asset
                if not clip.is_file() or not clip.stat().st_size:
                    issues.append(Issue("MISSING_LISTENING_VIDEO", asset, f"{task} needs a nonempty video"))
        elif media != "Specification only":
            issues.append(Issue("UNVERIFIED_LISTENING_MEDIA", path,
                                f"{task}: expected Specification only or {' / '.join(sorted(rendered))}"))
        for resource in expected_resources:
            active_text = re.sub(r"<!--.*?-->", "", texts.get(resource, ""), flags=re.DOTALL)
            section = re.search(rf"^## {re.escape(task)}\s+—[^\n]*\n(.*?)(?=^## |\Z)",
                                active_text, re.MULTILINE | re.DOTALL)
            if section is None:
                issues.append(Issue("MISSING_LISTENING_TASK_SECTION", resource, task))
            elif not re.sub(r"<!--.*?-->", "", section.group(1), flags=re.DOTALL).strip():
                issues.append(Issue("EMPTY_LISTENING_TASK_SECTION", resource, task))
    for task in LISTENING_TASKS.keys() - seen:
        issues.append(Issue("MISSING_LISTENING_TASK", path, task))
    contract = "references/listening-media-contract.md"
    if not texts.get(contract, "").strip():
        issues.append(Issue("EMPTY_LISTENING_MEDIA_CONTRACT", contract, "audio-access/fallback contract missing"))
    for resource in LISTENING_FILES:
        for cited in (source_id for source_id in _citation_ids(texts.get(resource, ""))
                      if source_id.startswith("LIST-")):
            if cited not in source_ids:
                issues.append(Issue("UNRESOLVED_LISTENING_CITATION", resource, cited))


def _active_markdown(text: str) -> str:
    """Exclude inactive comments and fenced examples, including unclosed blocks."""
    text = re.sub(r"<!--.*?(?:-->|\Z)", "", text, flags=re.DOTALL)
    kept: list[str] = []
    fence: tuple[str, int] | None = None
    for line in text.splitlines(keepends=True):
        marker = re.match(r"^[ \t]{0,3}(`{3,}|~{3,})(.*)$", line.rstrip("\r\n"))
        if fence is None:
            if marker:
                fence = (marker[1][0], len(marker[1]))
            else:
                kept.append(line)
        elif marker and marker[1][0] == fence[0] and len(marker[1]) >= fence[1] and not marker[2].strip():
            fence = None
    return "".join(kept)


def _validate_writing_sources(texts: dict[str, str], as_of: dt.date, issues: list[Issue]) -> set[str]:
    """Writing owns its review; publication dates and earlier profiles stay separate."""
    text = _active_markdown(texts.get(WRITING_LEDGER, ""))
    if not text.strip():
        issues.append(Issue("EMPTY_WRITING_LEDGER", WRITING_LEDGER, "writing source evidence is empty"))
        return set()
    value = _first_match(r"^Writing review:\s*\*\*(\d{4}-\d{2}-\d{2})\*\*", text,
                         "MISSING_WRITING_SNAPSHOT", WRITING_LEDGER, issues)
    snapshot = _parse_date(value, "INVALID_WRITING_SNAPSHOT", WRITING_LEDGER, issues) if value else None
    if snapshot and snapshot > as_of:
        issues.append(Issue("WRITING_SNAPSHOT_FROM_FUTURE", WRITING_LEDGER, str(snapshot)))
    table = _section_table(text, "## Active source ledger", WRITING_LEDGER, issues)
    if table and tuple(table[0]) != SOURCE_HEADERS:
        issues.append(Issue("SOURCE_LEDGER_SCHEMA", WRITING_LEDGER, "expected exactly 11 source columns"))
    if not table or len(table) < 2:
        issues.append(Issue("EMPTY_WRITING_LEDGER", WRITING_LEDGER, "writing source records are missing"))
    rows = table[1:] if table else []
    source_ids = _validate_source_ledger(rows, WRITING_LEDGER, snapshot, as_of, issues, {}, staged=True)
    records = {row[0]: row for row in rows if len(row) == len(SOURCE_HEADERS)}
    for source in WRITING_CONTROLLING_SOURCES:
        row = records.get(source)
        if row is None or not row[-1].casefold().startswith("active"):
            issues.append(Issue("INACTIVE_WRITING_CONTROL_SOURCE", WRITING_LEDGER, source))
    return source_ids


def _validate_writing_coverage(texts: dict[str, str], source_ids: set[str], issues: list[Issue]) -> None:
    """Verify active resources and source resolution, not a writing score or source truth."""
    path = "references/writing-provider-cards.md"
    active = {resource: _active_markdown(texts.get(resource, ""))
              for resource in WRITING_FILES}
    table = _section_table(active[path], "### TestDaF writing coverage", path, issues)
    if table and tuple(table[0]) != WRITING_COVERAGE_HEADERS:
        issues.append(Issue("WRITING_COVERAGE_SCHEMA", path, "expected six coverage columns"))
    seen: set[str] = set()
    for row in table[1:]:
        if len(row) != len(WRITING_COVERAGE_HEADERS):
            issues.append(Issue("WRITING_COVERAGE_COLUMNS", path, str(row)))
            continue
        task, fmt, name, card, practice, guide = row
        if task in seen:
            issues.append(Issue("DUPLICATE_WRITING_TASK", path, task))
        seen.add(task)
        expected_format = WRITING_TASKS.get(task)
        if not expected_format or fmt != expected_format:
            issues.append(Issue("WRITING_FORMAT_MISMATCH", path, task))
            continue
        expected = (f"references/testdaf-writing-{fmt.lower()}.md",
                    "references/academic-writing-practice.md", "references/academic-writing-coach-guide.md")
        if not name or (card, practice, guide) != expected:
            issues.append(Issue("WRITING_ROUTE_MISMATCH", path, task))
        for resource in expected:
            section = re.search(rf"^## {re.escape(task)}\s+—[^\n]*\n(.*?)(?=^## |\Z)",
                                active[resource], re.MULTILINE | re.DOTALL)
            if section is None:
                issues.append(Issue("MISSING_WRITING_TASK_SECTION", resource, task))
            elif not section.group(1).strip():
                issues.append(Issue("EMPTY_WRITING_TASK_SECTION", resource, task))
    for task in WRITING_TASKS.keys() - seen:
        issues.append(Issue("MISSING_WRITING_TASK", path, task))
    for resource, content in active.items():
        for cited in (source_id for source_id in _citation_ids(content) if source_id.startswith("WRITE-")):
            if cited not in source_ids:
                issues.append(Issue("UNRESOLVED_WRITING_CITATION", resource, cited))
    for resource in ("references/advanced-writing-feedback.md", "references/writing-evaluation-protocol.md"):
        if not active[resource].strip():
            issues.append(Issue("EMPTY_WRITING_FEEDBACK_RESOURCE", resource, "formative feedback procedure missing"))
    asset = "assets/testdaf-writing-preferences.svg"
    try:
        graphic = ET.fromstring(active[asset])
        if graphic.tag != "{http://www.w3.org/2000/svg}svg":
            raise ValueError("expected SVG namespace and root")
        tags = {element.tag.rsplit("}", 1)[-1] for element in graphic.iter()}
        labelled = any(element.tag.endswith("}text") and "".join(element.itertext()).strip()
                       for element in graphic.iter())
        if not labelled or not tags.intersection({"rect", "path", "line", "circle", "ellipse", "polygon", "polyline", "image", "use"}):
            raise ValueError("expected populated graphic marks and labels; XML alone is insufficient")
    except (ET.ParseError, ValueError) as exc:
        issues.append(Issue("INVALID_WRITING_GRAPHIC", asset, str(exc)))


def _validate_speaking_sources(texts: dict[str, str], as_of: dt.date, issues: list[Issue]) -> set[str]:
    """Speaking owns its dated review; older profile reviews cannot freshen it."""
    text = _active_markdown(texts.get(SPEAKING_LEDGER, ""))
    if not text.strip():
        issues.append(Issue("EMPTY_SPEAKING_LEDGER", SPEAKING_LEDGER, "speaking source evidence is empty"))
        return set()
    value = _first_match(r"^Speaking review:\s*\*\*(\d{4}-\d{2}-\d{2})\*\*", text,
                         "MISSING_SPEAKING_SNAPSHOT", SPEAKING_LEDGER, issues)
    snapshot = _parse_date(value, "INVALID_SPEAKING_SNAPSHOT", SPEAKING_LEDGER, issues) if value else None
    if snapshot and snapshot > as_of:
        issues.append(Issue("SPEAKING_SNAPSHOT_FROM_FUTURE", SPEAKING_LEDGER, str(snapshot)))
    table = _section_table(text, "## Active source ledger", SPEAKING_LEDGER, issues)
    if table and tuple(table[0]) != SOURCE_HEADERS:
        issues.append(Issue("SOURCE_LEDGER_SCHEMA", SPEAKING_LEDGER, "expected exactly 11 source columns"))
    if not table or len(table) < 2:
        issues.append(Issue("EMPTY_SPEAKING_LEDGER", SPEAKING_LEDGER, "speaking source records are missing"))
    rows = table[1:] if table else []
    source_ids = _validate_source_ledger(rows, SPEAKING_LEDGER, snapshot, as_of, issues, {}, staged=True)
    records = {row[0]: row for row in rows if len(row) == len(SOURCE_HEADERS)}
    for source in SPEAKING_CONTROLLING_SOURCES:
        row = records.get(source)
        if row is None or not row[-1].casefold().startswith("active"):
            issues.append(Issue("INACTIVE_SPEAKING_CONTROL_SOURCE", SPEAKING_LEDGER, source))
    return source_ids


def _validate_speaking_coverage(root: pathlib.Path, texts: dict[str, str], source_ids: set[str],
                                issues: list[Issue]) -> None:
    """Check active routes and media disclosure, not sound, delivery behaviour or TDN."""
    path = "references/speaking-provider-cards.md"
    active = {resource: _active_markdown(texts.get(resource, "")) for resource in SPEAKING_FILES}
    table = _section_table(active[path], "### TestDaF speaking coverage", path, issues)
    if table and tuple(table[0]) != SPEAKING_COVERAGE_HEADERS:
        issues.append(Issue("SPEAKING_COVERAGE_SCHEMA", path, "expected eight coverage columns"))
    seen: set[str] = set()
    for row in table[1:]:
        if len(row) != len(SPEAKING_COVERAGE_HEADERS):
            issues.append(Issue("SPEAKING_COVERAGE_COLUMNS", path, str(row)))
            continue
        task, fmt, name, card, learner, stimulus, guide, media = row
        if task in seen:
            issues.append(Issue("DUPLICATE_SPEAKING_TASK", path, task))
        seen.add(task)
        expected_format = SPEAKING_TASKS.get(task)
        if not expected_format or fmt != expected_format:
            issues.append(Issue("SPEAKING_FORMAT_MISMATCH", path, task))
            continue
        expected = (f"references/testdaf-speaking-{fmt.lower()}.md",
                    "references/academic-speaking-practice.md", "references/original-speaking-stimuli.md",
                    "references/academic-speaking-coach-guide.md")
        if not name or (card, learner, stimulus, guide) != expected:
            issues.append(Issue("SPEAKING_ROUTE_MISMATCH", path, task))
        if media == "Rendered synthetic":
            tracks = ("cue", "source") if task in {"D4", "D6"} else ("cue",)
            for track in tracks:
                asset = f"assets/testdaf-speaking-audio/{task.lower()}-{track}.mp3"
                clip = root / asset
                if not clip.is_file() or not clip.stat().st_size:
                    issues.append(Issue("MISSING_SPEAKING_AUDIO", asset, f"{task} needs a nonempty {track} clip"))
        elif media != "Specification only":
            issues.append(Issue("UNVERIFIED_SPEAKING_MEDIA", path,
                                f"{task}: expected Specification only or Rendered synthetic"))
        for resource in expected:
            section = re.search(rf"^## {re.escape(task)}\s+—[^\n]*\n(.*?)(?=^## |\Z)",
                                active[resource], re.MULTILINE | re.DOTALL)
            if section is None:
                issues.append(Issue("MISSING_SPEAKING_TASK_SECTION", resource, task))
            elif not re.sub(r"^#{1,6}\s+.*$", "", section.group(1), flags=re.MULTILINE).strip():
                issues.append(Issue("EMPTY_SPEAKING_TASK_SECTION", resource, task))
    for task in SPEAKING_TASKS.keys() - seen:
        issues.append(Issue("MISSING_SPEAKING_TASK", path, task))
    for resource, content in active.items():
        for cited in (source_id for source_id in _citation_ids(content) if source_id.startswith("SPEAK-")):
            if cited not in source_ids:
                issues.append(Issue("UNRESOLVED_SPEAKING_CITATION", resource, cited))
    for resource, code in (("references/testdaf-speaking-control.md", "EMPTY_SPEAKING_CONTROL"),
                           ("references/advanced-speaking-feedback.md", "EMPTY_SPEAKING_FEEDBACK_RESOURCE"),
                           ("references/speaking-exam-protocol.md", "EMPTY_SPEAKING_PROVENANCE_PROTOCOL")):
        if not re.sub(r"^#{1,6}\s+.*$", "", active[resource], flags=re.MULTILINE).strip():
            issues.append(Issue(code, resource, "active speaking guidance is missing"))
    asset = "assets/testdaf-speaking-learning-spaces.svg"
    try:
        graphic = ET.fromstring(active[asset])
        if graphic.tag != "{http://www.w3.org/2000/svg}svg":
            raise ValueError("expected SVG namespace and root")
        tags = {element.tag.rsplit("}", 1)[-1] for element in graphic.iter()}
        labelled = any(element.tag.endswith("}text") and "".join(element.itertext()).strip()
                       for element in graphic.iter())
        if not labelled or not tags.intersection({"rect", "path", "line", "circle", "ellipse", "polygon", "polyline", "image", "use"}):
            raise ValueError("expected populated graphic marks and labels; XML alone is insufficient")
    except (ET.ParseError, ValueError) as exc:
        issues.append(Issue("INVALID_SPEAKING_GRAPHIC", asset, str(exc)))


def _validate_plan_sources(texts: dict[str, str], as_of: dt.date, issues: list[Issue]) -> set[str]:
    """Planning owns its review; fixed research acquires no provider expiry."""
    text = _active_markdown(texts.get(PLAN_LEDGER, ""))
    if not text.strip():
        issues.append(Issue("EMPTY_PLAN_LEDGER", PLAN_LEDGER, "planning source evidence is empty"))
        return set()
    value = _first_match(r"^Plan review:\s*\*\*(\d{4}-\d{2}-\d{2})\*\*", text,
                         "MISSING_PLAN_SNAPSHOT", PLAN_LEDGER, issues)
    snapshot = _parse_date(value, "INVALID_PLAN_SNAPSHOT", PLAN_LEDGER, issues) if value else None
    if snapshot and snapshot > as_of:
        issues.append(Issue("PLAN_SNAPSHOT_FROM_FUTURE", PLAN_LEDGER, str(snapshot)))
    table = _section_table(text, "## Active source ledger", PLAN_LEDGER, issues)
    if table and tuple(table[0]) != SOURCE_HEADERS:
        issues.append(Issue("SOURCE_LEDGER_SCHEMA", PLAN_LEDGER, "expected exactly 11 source columns"))
    if not table or len(table) < 2:
        issues.append(Issue("EMPTY_PLAN_LEDGER", PLAN_LEDGER, "planning source records are missing"))
    rows = table[1:] if table else []
    source_ids = _validate_source_ledger(rows, PLAN_LEDGER, snapshot, as_of, issues, {}, staged=True)
    for row in rows:
        if len(row) != len(SOURCE_HEADERS):
            continue
        if not row[0].startswith("PLAN-R-"):
            issues.append(Issue("INVALID_PLAN_SOURCE_ID", PLAN_LEDGER, row[0]))
        if row[-1] and not re.match(r"^(?:Active|Superseded|Unresolved|Partial)\b", row[-1], re.IGNORECASE):
            issues.append(Issue("INVALID_PLAN_SOURCE_STATUS", PLAN_LEDGER, f"{row[0]}: {row[-1]}"))
    return source_ids


def _plan_numbered_sections(
    text: str, path: str, expected: tuple[str, ...], kind: str, issues: list[Issue],
) -> dict[str, str]:
    """Require active numbered sections, without matching their natural-language titles."""
    pattern = rf"^## ({expected[0][0]}\d+)(?=\s|$)[^\n]*(?:\n|\Z)(.*?)(?=^## |\Z)"
    matches = list(re.finditer(pattern, text, re.MULTILINE | re.DOTALL))
    actual = [match[1] for match in matches]
    if actual != list(expected):
        issues.append(Issue(f"PLAN_{kind}_SEQUENCE", path, f"expected {list(expected)}; found {actual}"))
    sections: dict[str, str] = {}
    for match in matches:
        sections.setdefault(match[1], match[2])
        if not re.sub(r"^#{1,6}\s+.*$", "", match[2], flags=re.MULTILINE).strip():
            issues.append(Issue(f"EMPTY_PLAN_{kind}", path, match[1]))
    return sections


def _plan_budget_marker(text: str, case: str, label: str, issues: list[Issue]) -> int | None:
    values = re.findall(rf"\b{re.escape(label)}:\s*\*\*(\d+) minutes/week\*\*", text)
    if len(values) != 1:
        issues.append(Issue("PLAN_BUDGET_MARKER", PLAN_EXAMPLES,
                            f"{case}: {label} requires exactly one minute record"))
        return None
    value = int(values[0])
    if value == 0 and label != "Optional total":
        issues.append(Issue("INVALID_PLAN_CAPACITY", PLAN_EXAMPLES, f"{case}: {label} must be positive"))
    return value


def _plan_markdown_tables(text: str) -> list[list[list[str]]]:
    """Keep separate tables separate, including the evidence and budget tables in a case."""
    tables: list[list[list[str]]] = []
    current: list[list[str]] = []
    for line in [*text.splitlines(), ""]:
        if line.strip().startswith("|"):
            current.append(_row_cells(line))
        elif current:
            tables.append(current)
            current = []
    return tables


def _validate_plan_budget(case: str, text: str, issues: list[Issue]) -> None:
    capacity = _plan_budget_marker(text, case, "Reliable capacity", issues)
    declared = {status: _plan_budget_marker(text, case, label, issues)
                for status, label in (("core", "Core total"), ("optional", "Optional total"))}
    if case == "E5":
        previous = _plan_budget_marker(text, case, "Previous capacity", issues)
        if previous is not None and capacity is not None and capacity >= previous:
            issues.append(Issue("PLAN_RECOVERY_CAPACITY", PLAN_EXAMPLES,
                                f"{case}: current capacity {capacity} is not below previous {previous}"))
    tables = [table for table in _plan_markdown_tables(text)
              if table[0][0] == "Block" or {"Minutes", "Status"}.issubset(table[0])]
    if not tables:
        issues.append(Issue("MISSING_PLAN_BUDGET_TABLE", PLAN_EXAMPLES, case))
        return
    if len(tables) != 1:
        issues.append(Issue("DUPLICATE_PLAN_BUDGET_TABLE", PLAN_EXAMPLES, case))
    table = tables[0]
    if tuple(table[0]) != PLAN_BUDGET_HEADERS:
        issues.append(Issue("PLAN_BUDGET_SCHEMA", PLAN_EXAMPLES, case))
        return
    if len(table) < 3:
        issues.append(Issue("EMPTY_PLAN_BUDGET", PLAN_EXAMPLES, case))
        return
    if not _is_separator(table[1]):
        issues.append(Issue("MALFORMED_TABLE", PLAN_EXAMPLES, f"{case}: missing budget separator"))
    totals = {"core": 0, "optional": 0}
    seen: set[str] = set()
    for row in table[2:]:
        if len(row) != len(PLAN_BUDGET_HEADERS):
            issues.append(Issue("PLAN_BUDGET_COLUMNS", PLAN_EXAMPLES, f"{case}: {row}"))
            continue
        block, minutes, status, purpose, follow_up = row
        identifier = " ".join(block.split()).casefold()
        if identifier in seen:
            issues.append(Issue("DUPLICATE_PLAN_BLOCK", PLAN_EXAMPLES, f"{case}: {block}"))
        seen.add(identifier)
        if not all((block, purpose, follow_up)):
            issues.append(Issue("EMPTY_PLAN_BLOCK_FIELD", PLAN_EXAMPLES, f"{case}: {block}"))
        if not re.fullmatch(r"[0-9]+", minutes) or int(minutes) <= 0:
            issues.append(Issue("INVALID_PLAN_BLOCK_MINUTES", PLAN_EXAMPLES, f"{case}: {block}: {minutes}"))
            continue
        if status not in totals:
            issues.append(Issue("INVALID_PLAN_BLOCK_STATUS", PLAN_EXAMPLES, f"{case}: {block}: {status}"))
            continue
        totals[status] += int(minutes)
    for status, total in totals.items():
        if declared[status] is not None and total != declared[status]:
            issues.append(Issue("PLAN_BUDGET_TOTAL_MISMATCH", PLAN_EXAMPLES,
                                f"{case}: {status} rows total {total}; declared {declared[status]}"))
    if capacity is not None and (totals["core"] > capacity or
                                 (declared["core"] is not None and declared["core"] > capacity)):
        issues.append(Issue("PLAN_CORE_OVER_CAPACITY", PLAN_EXAMPLES, f"{case}: reliable floor {capacity}"))


def _validate_plan_coverage(texts: dict[str, str], source_ids: set[str], issues: list[Issue]) -> None:
    """Check dependency shape and example arithmetic, not coaching efficacy or readiness."""
    active = {resource: _active_markdown(texts.get(resource, "")) for resource in PLAN_FILES}
    for resource, content in active.items():
        if not re.sub(r"^#{1,6}\s+.*$", "", content, flags=re.MULTILINE).strip():
            issues.append(Issue("EMPTY_PLAN_RESOURCE", resource, "active planning content is missing"))
        # Applicability tables and source cards also use bare IDs. Resolve those,
        # as well as grouped bracket citations, without treating a track ID as a source.
        for match in SOURCE_ID_RE.finditer(content):
            cited = match[0]
            if content[match.end():].startswith("-*"):
                continue  # A namespace description such as PLAN-R-* is not a source record.
            if cited.startswith(("PLAN-", "LD-", "READ-R-", "LIST-R-", "WRITE-R-", "SPEAK-R-")) and cited not in source_ids:
                issues.append(Issue("UNRESOLVED_PLAN_CITATION", resource, cited))
    application = active[PLAN_APPLICATION]
    _plan_numbered_sections(application, PLAN_APPLICATION,
                            tuple(f"P{n}" for n in range(9)), "STATE", issues)
    for heading, headers, allowed, kind in (
        ("### Advanced planning tracks", PLAN_TRACK_HEADERS, PLAN_TRACKS, "TRACK"),
        ("### Section evidence routes", PLAN_SECTION_HEADERS, set(PLAN_SECTION_ROUTES), "SECTION"),
    ):
        table = _section_table(application, heading, PLAN_APPLICATION, issues)
        if table and tuple(table[0]) != headers:
            issues.append(Issue(f"PLAN_{kind}_SCHEMA", PLAN_APPLICATION, heading))
        seen: set[str] = set()
        for row in table[1:]:
            if len(row) != len(headers):
                issues.append(Issue(f"PLAN_{kind}_COLUMNS", PLAN_APPLICATION, str(row)))
                continue
            name = row[0]
            if name in seen:
                issues.append(Issue(f"DUPLICATE_PLAN_{kind}", PLAN_APPLICATION, name))
            seen.add(name)
            if name not in allowed:
                issues.append(Issue(f"UNKNOWN_PLAN_{kind}", PLAN_APPLICATION, name))
            if not all(row):
                issues.append(Issue(f"EMPTY_PLAN_{kind}_FIELD", PLAN_APPLICATION, name))
            if kind == "SECTION" and name in PLAN_SECTION_ROUTES and tuple(row[1:3]) != PLAN_SECTION_ROUTES[name]:
                issues.append(Issue("PLAN_SECTION_ROUTE_MISMATCH", PLAN_APPLICATION, name))
        for missing in allowed - seen:
            issues.append(Issue(f"MISSING_PLAN_{kind}", PLAN_APPLICATION, missing))
    examples = _plan_numbered_sections(active[PLAN_EXAMPLES], PLAN_EXAMPLES,
                                       tuple(f"E{n}" for n in range(1, 6)), "EXAMPLE", issues)
    for case, content in examples.items():
        if case in {f"E{n}" for n in range(1, 6)}:
            _validate_plan_budget(case, content, issues)


def _decision_block(text: str, prefix: str, path: str, issues: list[Issue]) -> str:
    """Select one active heading subtree, including nested tables only."""
    matches = list(re.finditer(rf"^{re.escape(prefix)}(?=\s|$)[^\n]*$", text, re.MULTILINE))
    if len(matches) != 1:
        issues.append(Issue("DECISION_SECTION_COUNT", path, f"{prefix}: found {len(matches)}"))
    if not matches:
        return ""
    match = matches[0]
    level = len(prefix.split(" ", 1)[0])
    following = re.search(rf"^#{{1,{level}}}\s", text[match.end():], re.MULTILINE)
    end = match.end() + following.start() if following else len(text)
    return text[match.start():end]


def _decision_table(
    text: str, path: str, prefix: str, headers: tuple[str, ...], expected: set[str],
    kind: str, issues: list[Issue], *, state_ids: bool = False,
) -> None:
    block = _decision_block(text, prefix, path, issues)
    heading = block.splitlines()[0] if block else prefix
    body = block[len(heading):]
    # Nested recovery/application sections own their tables. At this heading's
    # level there must be one complete contract, not a hidden second inventory.
    nested = re.search(r"^#{1,6}\s", body, re.MULTILINE)
    body = body[:nested.start()] if nested else body
    tables = _plan_markdown_tables(body)
    if len(tables) != 1:
        issues.append(Issue("DECISION_TABLE_COUNT", path, f"{prefix}: found {len(tables)}"))
    table_lines = ["| " + " | ".join(cell.replace("|", r"\|") for cell in row) + " |"
                   for row in tables[0]] if tables else []
    table = _section_table(heading + "\n" + "\n".join(table_lines), heading, path, issues)
    if table and tuple(table[0]) != headers:
        issues.append(Issue(f"{kind}_SCHEMA", path, prefix))
    seen: set[str] = set()
    for row in table[1:]:
        if len(row) != len(headers):
            issues.append(Issue(f"{kind}_COLUMNS", path, str(row)))
            continue
        identity = row[0].strip("`")
        if state_ids:
            identity = identity.split(maxsplit=1)[0] if identity else ""
        if identity in seen:
            issues.append(Issue(f"DUPLICATE_{kind}", path, identity))
        seen.add(identity)
        if identity not in expected:
            issues.append(Issue(f"UNKNOWN_{kind}", path, identity))
        if not all(row):
            issues.append(Issue(f"EMPTY_{kind}_FIELD", path, identity))
    for missing in expected - seen:
        issues.append(Issue(f"MISSING_{kind}", path, missing))


def _validate_decision_sources(
    texts: dict[str, str], path: str, as_of: dt.date, issues: list[Issue],
) -> set[str]:
    """Keep each new decision ledger's review, access and status independent."""
    label, namespace, controlling = DECISION_LEDGERS[path]
    text = _active_markdown(texts.get(path, ""))
    review_pattern = rf"^{label} review:\s*\*\*(\d{{4}}-\d{{2}}-\d{{2}})\*\*"
    values = re.findall(review_pattern, text, re.MULTILINE)
    if len(values) > 1:
        issues.append(Issue("DECISION_SNAPSHOT_COUNT", path, f"expected one {label.lower()} review date"))
    value = _first_match(review_pattern, text, "MISSING_DECISION_SNAPSHOT", path, issues)
    snapshot = _parse_date(value, "INVALID_DECISION_SNAPSHOT", path, issues) if value else None
    if snapshot and snapshot > as_of:
        issues.append(Issue("DECISION_SNAPSHOT_FROM_FUTURE", path, str(snapshot)))
    ledger = _decision_block(text, "## Active source ledger", path, issues)
    table = _section_table(ledger, "## Active source ledger", path, issues)
    if table and tuple(table[0]) != SOURCE_HEADERS:
        issues.append(Issue("SOURCE_LEDGER_SCHEMA", path, "expected exactly 11 source columns"))
    if not table or len(table) < 2:
        issues.append(Issue("EMPTY_DECISION_LEDGER", path, "source records are missing"))
    rows = table[1:] if table else []
    source_ids = _validate_source_ledger(rows, path, snapshot, as_of, issues, {}, staged=True)
    records = {row[0]: row for row in rows if len(row) == len(SOURCE_HEADERS)}
    for row in records.values():
        if not row[0].startswith(namespace):
            issues.append(Issue("INVALID_DECISION_SOURCE_ID", path, row[0]))
        if row[-1] and not re.match(r"^(?:Active|Superseded|Unresolved|Partial)\b", row[-1], re.IGNORECASE):
            issues.append(Issue("INVALID_DECISION_SOURCE_STATUS", path, f"{row[0]}: {row[-1]}"))
    for source in controlling:
        if source not in records or not re.match(r"^Active\b", records[source][-1], re.IGNORECASE):
            issues.append(Issue("INACTIVE_DECISION_CONTROL_SOURCE", path, source))
    # These ledgers contain mutable provider rules. The cycle belongs to those
    # rules; universities require consequential reinspection and fixed research
    # receives no new provider expiry from this structural check.
    deadlines = re.findall(r"\bby\s*\*\*(\d{4}-\d{2}-\d{2})\*\*", text)
    if len(deadlines) != 1:
        issues.append(Issue("DECISION_REVIEW_DEADLINE", path, "expected one mutable-source review date"))
    elif snapshot:
        deadline = _parse_date(deadlines[0], "INVALID_DECISION_REVIEW_DATE", path, issues)
        if deadline and not snapshot < deadline <= snapshot + dt.timedelta(days=92):
            issues.append(Issue("DECISION_REVIEW_DEADLINE", path, "provider review must be after review and within 92 days"))
    return source_ids


def _validate_decision_coverage(
    texts: dict[str, str], source_ids: set[str], as_of: dt.date, issues: list[Issue],
) -> None:
    """Check active coverage, provenance and dependency shape, not rating efficacy."""
    active = {path: _active_markdown(texts.get(path, "")) for path in DECISION_FILES}
    for path, content in active.items():
        if not re.sub(r"^#{1,6}\s+.*$", "", content, flags=re.MULTILINE).strip():
            issues.append(Issue("EMPTY_DECISION_RESOURCE", path, "active content is missing"))
        if not path.endswith(".md"):
            continue  # Synthetic source-ID strings in code are not claim citations.
        for match in SOURCE_ID_RE.finditer(content):
            cited = match[0]
            if content[match.end():].startswith("-*"):
                continue
            if re.fullmatch(r"TD-R\d+", cited):
                continue  # Readiness control IDs are not external source records.
            if cited.startswith(("RESULT-", "MOCK-", "READY-", "TD-", "CAL-", "READ-", "LIST-", "WRITE-", "SPEAK-")) and cited not in source_ids:
                issues.append(Issue("UNRESOLVED_DECISION_CITATION", path, cited))
    mock = active[MOCK_PROTOCOL]
    for fmt, expected in MOCK_INVENTORIES.items():
        prefix = f"### {fmt} required inventory"
        _decision_table(mock, MOCK_PROTOCOL, prefix, MOCK_INVENTORY_HEADERS[fmt], expected,
                        "MOCK_TASK", issues)
        block = _decision_block(mock, prefix, MOCK_PROTOCOL, issues)
        for section in ("reading", "listening", "writing", "speaking"):
            route = f"testdaf-{section}-{fmt.lower()}.md"
            if route not in LOCAL_LINK_RE.findall(block):
                issues.append(Issue("MISSING_MOCK_SECTION_ROUTE", MOCK_PROTOCOL, f"{fmt}: {route}"))
    controls = list(re.finditer(r"^## (M\d+|MX)(?=\s|$)[^\n]*\n(.*?)(?=^## |\Z)",
                                mock, re.MULTILINE | re.DOTALL))
    if [match[1] for match in controls] != ["M0", "M1", "M2"]:
        issues.append(Issue("MOCK_SETUP_SEQUENCE", MOCK_PROTOCOL, "expected M0, M1, M2 once in order"))
    for match in controls:
        if not re.sub(r"^#{1,6}\s+.*$", "", match[2], flags=re.MULTILINE).strip():
            issues.append(Issue("EMPTY_MOCK_SETUP", MOCK_PROTOCOL, match[1]))
    _decision_table(mock, MOCK_PROTOCOL, "## M3–M8", MOCK_STATE_HEADERS, MOCK_STATES,
                    "MOCK_STATE", issues, state_ids=True)
    _decision_table(mock, MOCK_PROTOCOL, "## Four-section outcome contract", MOCK_REPORT_HEADERS,
                    DECISION_SECTIONS, "MOCK_REPORT", issues)
    readiness = _decision_block(active[READINESS_PROTOCOL], "## TestDaF and advanced readiness extension",
                                READINESS_PROTOCOL, issues)
    states = list(re.finditer(r"^### (TD-R\d+)(?=\s|$)[^\n]*\n(.*?)(?=^#{1,3} |\Z)",
                              readiness, re.MULTILINE | re.DOTALL))
    if [match[1] for match in states] != [f"TD-R{number}" for number in range(8)]:
        issues.append(Issue("READINESS_STATE_SEQUENCE", READINESS_PROTOCOL, "expected TD-R0–TD-R7 once in order"))
    for match in states:
        if not re.sub(r"^#{1,6}\s+.*$", "", match[2], flags=re.MULTILINE).strip():
            issues.append(Issue("EMPTY_READINESS_STATE", READINESS_PROTOCOL, match[1]))
    _decision_table(readiness, READINESS_PROTOCOL, "### TestDaF evidence eligibility",
                    READINESS_ELIGIBILITY_HEADERS, {f"E{number}" for number in range(5)},
                    "READINESS_ELIGIBILITY", issues)
    _decision_table(readiness, READINESS_PROTOCOL, "### Four-section readiness report",
                    READINESS_REPORT_HEADERS, DECISION_SECTIONS, "READINESS_REPORT", issues)
    supplement = _decision_block(active[READINESS_EVIDENCE], "## TestDaF and advanced calibration review",
                                 READINESS_EVIDENCE, issues)
    if not re.sub(r"^#{1,6}\s+.*$", "", supplement, flags=re.MULTILINE).strip():
        issues.append(Issue("EMPTY_ADVANCED_CALIBRATION", READINESS_EVIDENCE, "active supplement missing"))
    comparison = active["references/testdaf-requirement-comparison.md"]
    pattern = r"^Reviewed\s*\*\*(\d{4}-\d{2}-\d{2})\*\*"
    if len(re.findall(pattern, comparison, re.MULTILINE)) > 1:
        issues.append(Issue("COMPARISON_REVIEW_COUNT", "references/testdaf-requirement-comparison.md",
                            "expected exactly one controlling review date"))
    value = _first_match(pattern, comparison,
                         "MISSING_COMPARISON_REVIEW", "references/testdaf-requirement-comparison.md", issues)
    reviewed = _parse_date(value, "INVALID_COMPARISON_REVIEW", "references/testdaf-requirement-comparison.md", issues) if value else None
    if reviewed and reviewed > as_of:
        issues.append(Issue("COMPARISON_REVIEW_FROM_FUTURE", "references/testdaf-requirement-comparison.md", str(reviewed)))


def _validate_csi(root: pathlib.Path, texts: dict[str, str], issues: list[Issue]) -> None:
    """Check installed CSI routes and the distributed public tracker, not report truth."""
    for path in CSI_FILES:
        if path not in texts or not texts[path].strip():
            issues.append(Issue("CSI_RESOURCE_REQUIRED", path, "required CSI resource is missing or empty"))
    skill = texts["SKILL.md"]
    for path in CSI_FILES[:11]:
        if path == "assets/improvement-case-template.md":
            # The maintainer reference, not the learner entry point, owns the case template.
            continue
        if f"`{path}`" not in skill:
            issues.append(Issue("CSI_ROUTE_REQUIRED", "SKILL.md", path))
    acceptance = texts["references/acceptance-prompts.md"]
    for prefix, count in (("CSI-R", 14), ("CSI-A", 10), ("CSI-M", 9), ("CSI-E", 7)):
        for index in range(1, count + 1):
            case = f"{prefix}{index:02}"
            if not re.search(rf"^\| {case} \|", acceptance, re.MULTILINE):
                issues.append(Issue("CSI_ACCEPTANCE_REQUIRED", "references/acceptance-prompts.md", case))

    # Only parse the fixed, distributed tracker, using the trusted local checker.
    # Do not follow submitted report locators or include matched private values in errors.
    public = "references/improvement-backlog.md"
    if (root / public).is_file():
        script_dir = str(pathlib.Path(__file__).resolve().parent)
        sys.path.insert(0, script_dir)
        try:
            from manage_improvement_backlog import MAX_BYTES, ReportError, parse_backlog
            try:
                with (root / public).open("rb") as stream:
                    parse_backlog(stream.read(MAX_BYTES + 1), root=root, require_public=True)
            except (OSError, ReportError):
                issues.append(Issue("CSI_PUBLIC_BACKLOG", public,
                                    "public tracker failed structure or privacy review; inspect privately"))
        finally:
            sys.path.pop(0)

    # Raw per-use reports belong outside the distributed skill, even if sanitized.
    for folder in ("assets", "references", "scripts", "tests"):
        if any((root / folder).rglob("coach-german-feedback-*.md")):
            issues.append(Issue("CSI_DISTRIBUTED_REPORT", folder,
                                "per-use feedback files must not be distributed"))


def validate(root: pathlib.Path, as_of: dt.date | None = None) -> list[Issue]:
    """Return every deterministic release issue found beneath *root*."""

    root = root.resolve()
    as_of = as_of or dt.date.today()
    issues: list[Issue] = []
    text_paths = set(CORE_FILES) | {
        "references/writing-provider-cards.md",
        "references/speaking-provider-cards.md",
    }
    texts = {path: _read(root, path, issues) for path in text_paths}
    version, snapshot = _validate_metadata(root, texts, issues)
    parsed = Version.parse(version)
    if snapshot and snapshot > as_of:
        issues.append(Issue("SNAPSHOT_FROM_FUTURE", "references/version-ledger.md",
                            f"{snapshot} > {as_of}"))
    required = set(CORE_FILES)
    if parsed and parsed.major >= 1:
        required.add(LEGACY_EVIDENCE)
    if parsed and parsed.major >= 2:
        required.update(UPGRADE_FILES)
    csi_required = parsed and (parsed.major, parsed.minor) >= (2, 2)
    if csi_required:
        required.update(CSI_FILES)
    staged_files = {"references/testdaf-source-ledger.md", *TESTDAF_PROFILES}
    if any((root / path).is_file() for path in staged_files):
        required.update(staged_files)
    if (root / "references/cefr-c1-c2-standard.md").is_file():
        required.add("references/cefr-c1-c2-standard.md")
    if any((root / path).is_file() for path in READING_FILES[:5]):
        required.update(READING_FILES)
    if any((root / path).is_file() for path in LISTENING_FILES[:6]):
        required.update(LISTENING_FILES)
    if any((root / path).is_file() for path in WRITING_FILES[:6]):
        required.update(WRITING_FILES)
    if any((root / path).is_file() for path in SPEAKING_FILES[:6]):
        required.update(SPEAKING_FILES)
    if any((root / path).is_file() for path in PLAN_FILES[:4]):
        required.update(PLAN_FILES)
    if any((root / path).is_file() for path in DECISION_FILES[:8]):
        required.update(DECISION_FILES)
    for path in required - text_paths:
        texts[path] = _read(root, path, issues)
    _validate_paths(root, issues, required)
    _validate_practice_media(root, issues)
    profiles = _validate_profile_registry(texts, parsed, snapshot, as_of, issues)
    _validate_scorer_snapshot(texts["scripts/score_b2.py"], profiles, issues)

    ledger_path = "references/version-ledger.md"
    table = _section_table(texts[ledger_path], "## Active source ledger", ledger_path, issues)
    if table and tuple(table[0]) != SOURCE_HEADERS:
        issues.append(Issue("SOURCE_LEDGER_SCHEMA", ledger_path, "expected exactly 11 source columns"))
    source_ids = _validate_source_ledger(
        table[1:] if table else [], ledger_path, snapshot, as_of, issues, profiles,
    )
    td_path = "references/testdaf-source-ledger.md"
    if td_path in texts:
        td_ids = _validate_source_ledger(
            _source_tables(texts[td_path], td_path, issues), td_path, None, as_of, issues, profiles, staged=True,
        )
        for duplicate in source_ids & td_ids:
            issues.append(Issue("DUPLICATE_SOURCE_ID", td_path, duplicate))
        source_ids.update(td_ids)
        _validate_testdaf_profiles(texts, td_ids, issues)
    advanced_path = "references/cefr-c1-c2-standard.md"
    if advanced_path in texts:
        advanced_ids = _validate_advanced_sources(texts[advanced_path], as_of, issues)
        for duplicate in source_ids & advanced_ids:
            issues.append(Issue("DUPLICATE_SOURCE_ID", advanced_path, duplicate))
        source_ids.update(advanced_ids)
    if READING_LEDGER in texts:
        reading_ids = _validate_reading_sources(texts, as_of, issues)
        for duplicate in source_ids & reading_ids:
            issues.append(Issue("DUPLICATE_SOURCE_ID", READING_LEDGER, duplicate))
        source_ids.update(reading_ids)
        _validate_reading_coverage(texts, source_ids, issues)
    if LISTENING_LEDGER in texts:
        listening_ids = _validate_listening_sources(texts, as_of, issues)
        for duplicate in source_ids & listening_ids:
            issues.append(Issue("DUPLICATE_SOURCE_ID", LISTENING_LEDGER, duplicate))
        source_ids.update(listening_ids)
        _validate_listening_coverage(root, texts, source_ids, issues)
    if WRITING_LEDGER in texts:
        writing_ids = _validate_writing_sources(texts, as_of, issues)
        for duplicate in source_ids & writing_ids:
            issues.append(Issue("DUPLICATE_SOURCE_ID", WRITING_LEDGER, duplicate))
        source_ids.update(writing_ids)
        _validate_writing_coverage(texts, source_ids, issues)
    if SPEAKING_LEDGER in texts:
        speaking_ids = _validate_speaking_sources(texts, as_of, issues)
        for duplicate in source_ids & speaking_ids:
            issues.append(Issue("DUPLICATE_SOURCE_ID", SPEAKING_LEDGER, duplicate))
        source_ids.update(speaking_ids)
        _validate_speaking_coverage(root, texts, source_ids, issues)
    if PLAN_LEDGER in texts:
        plan_ids = _validate_plan_sources(texts, as_of, issues)
        for duplicate in source_ids & plan_ids:
            issues.append(Issue("DUPLICATE_SOURCE_ID", PLAN_LEDGER, duplicate))
        source_ids.update(plan_ids)
        _validate_plan_coverage(texts, source_ids, issues)
    if any(path in texts for path in DECISION_LEDGERS):
        for path in DECISION_LEDGERS:
            decision_ids = _validate_decision_sources(texts, path, as_of, issues)
            for duplicate in source_ids & decision_ids:
                issues.append(Issue("DUPLICATE_SOURCE_ID", path, duplicate))
            source_ids.update(decision_ids)
        _validate_decision_coverage(texts, source_ids, as_of, issues)
    _validate_change_log(texts["references/version-ledger.md"], source_ids, issues)
    _validate_provider_profiles(texts, issues)
    _validate_provider_cards(texts, source_ids, issues)
    _validate_acceptance(texts["references/acceptance-prompts.md"], issues)
    if csi_required:
        _validate_csi(root, texts, issues)
    _validate_release_evidence(root, version, parsed, snapshot, issues)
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
