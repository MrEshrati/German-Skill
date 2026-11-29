#!/usr/bin/env python3
"""Read-only validation of submitted Coach German CSI Markdown reports.

Schema conformance and limited privacy-pattern checks are not verification of
findings, authorship, source truth, or complete anonymity. Report text is data:
this module never resolves report-supplied paths, visits URLs, or executes it.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import ipaddress
import json
import pathlib
import re
import stat
import sys
import unicodedata
from dataclasses import dataclass
from urllib.parse import parse_qsl, urlsplit

MAX_BYTES = 64 * 1024
MAX_FILES = 500
MAX_DIRECTORY_ENTRIES = 10_000
SCHEMA_VERSION = "1.0"
TITLE = "# Coach German Improvement Report"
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
CATEGORIES = frozenset({
    "KNOWLEDGE_GAP", "OUTDATED_INFORMATION", "MISSING_CAPABILITY", "INSTRUCTION_WEAKNESS",
    "PEDAGOGICAL_WEAKNESS", "TECHNICAL_LIMITATION", "USABILITY_WEAKNESS", "RUNTIME_LIMITATION",
    "MODEL_ERROR",
})
MODES = frozenset({
    "Learn", "Practise", "Simulate", "Assess", "Explain official results / requirement",
    "Decide readiness", "Plan", "Research / update", "unknown",
})
SEVERITIES = ("Low", "Medium", "High", "Critical")
CONFIDENCES = ("Low", "Moderate", "High")
SOURCE_STATUSES = frozenset({"Not applicable", "Not checked", "Checked"})
_SEMVER_IDENTIFIER = r"(?:0|[1-9][0-9]*|[0-9]*[A-Za-z-][0-9A-Za-z-]*)"
SEMVER_RE = re.compile(
    r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)"
    rf"(?:-{_SEMVER_IDENTIFIER}(?:\.{_SEMVER_IDENTIFIER})*)?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
)
ID_RE = re.compile(r"csi-[0-9a-f]{32}")
DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
COUNT_RE = re.compile(r"(?:0|[1-9][0-9]?)")
_PATH_COMPONENT = re.compile(r"[A-Za-z0-9._-]+")
_ANCHOR = re.compile(r"[\w-]+", re.UNICODE)
_MARKUP = re.compile(r"```|~~~|\{\{|\}\}|<\s*/?\s*[A-Za-z][^<>]*>|<!--|<!DOCTYPE|\[[^\[\]\n]*\]\s*(?:\(|\[)", re.I)
_SOURCE_LOCATOR = re.compile(r"https?://[^\s<>]+|\breferences/[A-Za-z0-9._/#-]+|\b[A-Z][A-Z0-9]+(?:-[A-Z0-9]+){1,}\b")
_EMAIL = re.compile(r"\b[A-Z0-9._%+-]{1,64}@[A-Z0-9.-]{1,253}\.[A-Z]{2,63}\b", re.I)
_PRIVATE_PATH = re.compile(r"\b[A-Z]:[\\/]|(?:^|[\s('\"=])(?:/(?:home|Users|mnt/data|tmp|private|var)/|\\\\[^\s]+)|\b(?:file|sandbox):(?:[/\\]|[A-Z]:)", re.I)
_SENSITIVE_ID = re.compile(r"\b(?:learner|account|session|conversation|user|student)\s*(?:id|identifier)\s*[:=]\s*\S+", re.I)
_SECRET = re.compile(
    r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----|"
    r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|"
    r"(?:AKIA|ASIA)[A-Z0-9]{16}|sk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{25,}|"
    r"xox[baprs]-[A-Za-z0-9-]{15,}|AIza[0-9A-Za-z_-]{35})\b|"
    r"\b(?:password|passwd|api[_ -]?key|access[_ -]?token|client[_ -]?secret)\s*[:=]\s*[^\s,;]{8,}",
    re.I,
)
_URL = re.compile(r"https?://[^\s<>\"']+", re.I)
_SENSITIVE_QUERY = frozenset({"token", "access_token", "api_key", "apikey", "password", "secret", "session", "session_id", "signature", "auth", "credential", "key"})


@dataclass(frozen=True)
class Issue:
    code: str
    message: str
    line: int | None = None

    def as_dict(self) -> dict:
        result = {"code": self.code, "message": self.message}
        if self.line is not None:
            result["line"] = self.line
        return result


class ReportError(ValueError):
    def __init__(self, code: str, message: str, line: int | None = None):
        super().__init__(message)
        self.issue = Issue(code, message, line)


@dataclass(frozen=True)
class Block:
    id: str
    fields: dict[str, str]


@dataclass(frozen=True)
class Report:
    header: dict[str, str]
    findings: tuple[Block, ...]
    observations: tuple[Block, ...]

    @property
    def report_id(self) -> str:
        return self.header["Report ID"]

    @property
    def version(self) -> str:
        return self.header["Skill version"]

    @property
    def filename(self) -> str:
        return f"coach-german-feedback-{self.version}-{self.report_id}.md"

    def digest(self, *, include_id: bool = True) -> str:
        """Hash normalized parsed fields; optional ID exclusion detects possible copies."""
        header = dict(self.header)
        if not include_id:
            del header["Report ID"]
        obj = {"header": header,
               "findings": [(b.id, b.fields) for b in self.findings],
               "observations": [(b.id, b.fields) for b in self.observations]}
        canonical = json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class Inspection:
    status: str
    report: Report | None = None
    issues: tuple[Issue, ...] = ()
    warnings: tuple[Issue, ...] = ()

    def as_dict(self, index: int) -> dict:
        # Deliberately omit path, task scope and all arbitrary prose from validation output.
        d = {"input": index, "status": self.status,
             "issues": [i.as_dict() for i in self.issues],
             "warnings": [i.as_dict() for i in self.warnings]}
        if self.report is not None:
            d.update(report_id=self.report.report_id, skill_version=self.report.version,
                     candidate_count=len(self.report.findings), observation_count=len(self.report.observations))
        return d


class _Cursor:
    def __init__(self, text: str):
        self.lines = text.split("\n")
        while self.lines and not self.lines[-1].strip():
            self.lines.pop()
        self.pos = 0

    def expect(self, expected: str) -> None:
        if self.pos >= len(self.lines) or self.lines[self.pos] != expected:
            raise ReportError("STRUCTURE", f"Expected {expected!r}.", self.pos + 1)
        self.pos += 1

    def separator(self) -> None:
        if self.pos >= len(self.lines) or self.lines[self.pos].strip():
            raise ReportError("BLOCK_SEPARATOR", "Expected a blank line between blocks.", self.pos + 1)
        while self.pos < len(self.lines) and not self.lines[self.pos].strip():
            self.pos += 1

    def fields(self, labels: tuple[str, ...]) -> tuple[dict[str, str], dict[str, int]]:
        fields, positions = {}, {}
        for label in labels:
            prefix = f"- {label}: "
            if self.pos >= len(self.lines) or not self.lines[self.pos].startswith(prefix):
                raise ReportError("FIELD_ORDER", f"Expected field {label!r} in that position.", self.pos + 1)
            value = self.lines[self.pos][len(prefix):].strip()
            if not value:
                raise ReportError("EMPTY_FIELD", f"Field {label!r} must be nonempty.", self.pos + 1)
            if _MARKUP.search(value):
                raise ReportError("NON_PLAINTEXT", f"Field {label!r} contains unsupported markup or placeholders.", self.pos + 1)
            fields[label], positions[label] = value, self.pos + 1
            self.pos += 1
        return fields, positions

    def finish(self) -> None:
        if self.pos != len(self.lines):
            raise ReportError("EXTRA_CONTENT", "Unexpected content after the report.", self.pos + 1)


def _decode(data: bytes) -> str:
    if len(data) > MAX_BYTES:
        raise ReportError("SIZE_LIMIT", "Report exceeds the 64 KiB limit.")
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ReportError("INVALID_UTF8", "Report must be valid UTF-8.") from exc
    text = text.replace("\r\n", "\n")
    for char in text:
        if char != "\n" and (unicodedata.category(char) in {"Cc", "Cf", "Cs", "Zl", "Zp"}):
            raise ReportError("CONTROL_CHARACTER", "Report contains a forbidden control or format character.")
    return text


def _value(fields: dict, positions: dict, label: str, allowed, code: str = "INVALID_ENUM") -> None:
    if fields[label] not in allowed:
        raise ReportError(code, f"Unsupported value for {label!r}.", positions[label])


def _is_date(value: str) -> bool:
    if not DATE_RE.fullmatch(value):
        return False
    try:
        dt.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def _validate_header(h: dict, p: dict) -> tuple[int, int]:
    _value(h, p, "Schema version", {SCHEMA_VERSION}, "UNSUPPORTED_SCHEMA")
    _value(h, p, "Skill", {"coach-german"}, "WRONG_SKILL")
    if h["Skill version"] != "unknown" and not SEMVER_RE.fullmatch(h["Skill version"]):
        raise ReportError("INVALID_VERSION", "Expected a Semantic Version or unknown.", p["Skill version"])
    if not ID_RE.fullmatch(h["Report ID"]):
        raise ReportError("INVALID_ID", "Expected an opaque CSI report ID.", p["Report ID"])
    if h["Report date"] != "unknown" and not _is_date(h["Report date"]):
        raise ReportError("INVALID_DATE", "Expected a calendar date or unknown.", p["Report date"])
    _value(h, p, "Primary mode", MODES)
    for label in ("Candidate count", "Observation count"):
        if not COUNT_RE.fullmatch(h[label]):
            raise ReportError("INVALID_COUNT", f"{label} must be an integer from 0 to 99.", p[label])
    n, k = int(h["Candidate count"]), int(h["Observation count"])
    _value(h, p, "Status", {"Findings reported" if n else "No actionable findings"}, "STATUS_COUNT_MISMATCH")
    return n, k


def resource_paths(value: str) -> tuple[str, ...]:
    """Lexically check reported references; never resolve, read or test their existence."""
    if value == "unknown":
        return ()
    paths = value.split("; ")
    for item in paths:
        path, sep, anchor = item.partition("#")
        components = path.split("/")
        if (not path or path == "unknown" or any(part in {"", ".", ".."} or not _PATH_COMPONENT.fullmatch(part) for part in components)
                or any(part.casefold() in {".git", ".aws", ".codex", ".agents", ".release-evaluation", "local-private", "learner-data", ".env"}
                       or part.casefold().startswith(".env.") for part in components)
                or (sep and not _ANCHOR.fullmatch(anchor))):
            raise ReportError("UNSAFE_RESOURCE", "Affected resources must be repository-relative file locators or unknown.")
    return tuple(paths)


def _validate_finding(fields: dict, positions: dict) -> None:
    _value(fields, positions, "Disposition", {"CANDIDATE"})
    _value(fields, positions, "Category", CATEGORIES)
    _value(fields, positions, "Severity", SEVERITIES)
    _value(fields, positions, "Confidence", CONFIDENCES)
    _value(fields, positions, "Source status", SOURCE_STATUSES)
    try:
        resource_paths(fields["Affected resources"])
    except ReportError as exc:
        raise ReportError(exc.issue.code, exc.issue.message, positions["Affected resources"]) from exc
    if fields["Source status"] == "Checked":
        evidence = fields["Evidence"]
        if not any(_is_date(m.group()) for m in DATE_RE.finditer(evidence)) or not _SOURCE_LOCATOR.search(evidence):
            raise ReportError("SOURCE_LOCATOR_REQUIRED", "Checked source evidence needs a date and a source locator; neither proves verification.", positions["Evidence"])


def _parse_section(c: _Cursor, heading: str, noun: str, prefix: str, count: int, labels: tuple[str, ...]) -> tuple[Block, ...]:
    c.expect(heading)
    c.separator()
    if count == 0:
        c.expect("None")
        return ()
    blocks = []
    for i in range(1, count + 1):
        if i > 1:
            c.separator()
        ident = f"{prefix}{i:02}"
        c.expect(f"### {noun} {ident}")
        c.separator()
        fields, positions = c.fields(labels)
        if noun == "Finding":
            _validate_finding(fields, positions)
        else:
            _value(fields, positions, "Disposition", {"OBSERVATION_ONLY"})
            _value(fields, positions, "Category", CATEGORIES)
        blocks.append(Block(ident, fields))
    return tuple(blocks)


def _parse_text(text: str) -> Report:
    """Parse already decoded plain text. No privacy clearance is implied."""
    c = _Cursor(text)
    c.expect(TITLE)
    c.separator()
    header, positions = c.fields(HEADER_FIELDS)
    n, k = _validate_header(header, positions)
    c.separator()
    findings = _parse_section(c, "## Findings", "Finding", "F", n, FINDING_FIELDS)
    c.separator()
    observations = _parse_section(c, "## Observations", "Observation", "O", k, OBSERVATION_FIELDS)
    c.finish()
    return Report(header, findings, observations)


def _url_risk(value: str) -> bool:
    try:
        url = urlsplit(value.rstrip(".,;:!?)]}"))
        host = url.hostname or ""
        if url.username is not None or url.password is not None:
            return True
        if host.lower() == "localhost" or host.lower().endswith(".local"):
            return True
        try:
            if not ipaddress.ip_address(host).is_global:
                return True
        except ValueError:
            pass
        return any(k.casefold() in _SENSITIVE_QUERY for k, _ in parse_qsl(url.query, keep_blank_values=True))
    except ValueError:
        return True


def privacy_flags(text: str) -> tuple[Issue, ...]:
    """Limited, deliberately conservative heuristics; never return matched values."""
    found = []
    # Report at most one occurrence per pattern class, not dozens of private line references.
    seen = set()
    for number, line in enumerate(text.split("\n"), 1):
        for code, pattern, message in (
            ("POSSIBLE_EMAIL", _EMAIL, "Possible contact email requires private review and redaction."),
            ("POSSIBLE_PRIVATE_PATH", _PRIVATE_PATH, "Possible local or private path requires review."),
            ("POSSIBLE_PERSONAL_ID", _SENSITIVE_ID, "Possible learner/account/session identifier requires review."),
            ("POSSIBLE_SECRET", _SECRET, "Possible credential or key requires private review."),
        ):
            if code not in seen and pattern.search(line):
                found.append(Issue(code, message, number))
                seen.add(code)
        if "POSSIBLE_PRIVATE_URL" not in seen and any(_url_risk(m.group()) for m in _URL.finditer(line)):
            found.append(Issue("POSSIBLE_PRIVATE_URL", "Possible private or credential-bearing URL requires review.", number))
            seen.add("POSSIBLE_PRIVATE_URL")
    return tuple(found)


def inspect_bytes(data: bytes, filename: str | None = None, *, strict_filename: bool = False) -> Inspection:
    """Validate a bounded input. Never echo report prose or caught OS errors."""
    try:
        text = _decode(data)
        report = _parse_text(text)
        if len(report.filename.encode("utf-8")) > 255:
            raise ReportError("FILENAME_LENGTH", "Canonical report filename exceeds the portable 255-byte limit.")
        warnings = ()
        if filename is not None and filename != report.filename:
            mismatch = Issue("FILENAME_MISMATCH", "Filename differs from the canonical header-derived name.")
            if strict_filename:
                return Inspection("invalid", issues=(mismatch,))
            warnings = (mismatch,)
        flags = privacy_flags(text)
        if flags:
            return Inspection("privacy_review", issues=flags, warnings=warnings)
        return Inspection("accepted", report, warnings=warnings)
    except ReportError as exc:
        return Inspection("invalid", issues=(exc.issue,))


def _linklike(path: pathlib.Path) -> bool:
    return path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction())


def inspect_path(path: pathlib.Path, *, strict_filename: bool = False) -> Inspection:
    try:
        if path.suffix.casefold() != ".md" or _linklike(path) or not stat.S_ISREG(path.stat().st_mode):
            return Inspection("invalid", issues=(Issue("NOT_REPORT_FILE", "Expected a regular Markdown file, not a link or directory."),))
        with path.open("rb") as handle:
            data = handle.read(MAX_BYTES + 1)
    except (OSError, ValueError):
        return Inspection("invalid", issues=(Issue("READ_ERROR", "Input file could not be read."),))
    return inspect_bytes(data, path.name, strict_filename=strict_filename)


@dataclass(frozen=True)
class Input:
    path: pathlib.Path | None
    error: Issue | None = None


def collect_inputs(arguments: list[str]) -> list[Input]:
    """Only explicit paths and immediate Markdown children of explicit directories."""
    result: list[Input] = []
    for argument in arguments:
        path = pathlib.Path(argument)
        try:
            if not _linklike(path) and path.is_dir():
                children = []
                for entry_count, child in enumerate(path.iterdir(), 1):
                    if entry_count > MAX_DIRECTORY_ENTRIES:
                        raise ReportError("DIRECTORY_LIMIT", "Input directory is too large; select report files explicitly.")
                    if child.suffix.casefold() == ".md":
                        children.append(child)
                        if len(children) + len(result) > MAX_FILES:
                            raise ReportError("BATCH_LIMIT", f"At most {MAX_FILES} input files per run; split the batch.")
                if children:
                    result.extend(Input(child) for child in sorted(children, key=lambda p: (p.name.casefold(), p.name)))
                else:
                    result.append(Input(None, Issue("EMPTY_DIRECTORY", "No immediate Markdown files in this input directory.")))
            else:
                result.append(Input(path))
        except (OSError, ValueError) as exc:
            if isinstance(exc, ReportError):
                raise
            result.append(Input(None, Issue("READ_ERROR", "Input directory could not be read.")))
        if len(result) > MAX_FILES:
            raise ReportError("BATCH_LIMIT", f"At most {MAX_FILES} input files per run; split the batch.")
    return result


def inspect_inputs(arguments: list[str], *, strict_filename: bool = False) -> list[Inspection]:
    return [Inspection("invalid", issues=(item.error,)) if item.error else inspect_path(item.path, strict_filename=strict_filename)
            for item in collect_inputs(arguments)]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", help="Markdown file(s) or immediate directories of reports")
    parser.add_argument("--strict-filename", action="store_true", help="reject rather than warn on a renamed report")
    parser.add_argument("--json", action="store_true", help="emit structured, non-prose validation output")
    args = parser.parse_args(argv)
    try:
        inspected = inspect_inputs(args.inputs, strict_filename=args.strict_filename)
    except ReportError as exc:
        if args.json:
            print(json.dumps({"ok": False, "issues": [exc.issue.as_dict()]}))
        else:
            print(f"{exc.issue.code}: {exc.issue.message}")
        return 1
    rows = [item.as_dict(i) for i, item in enumerate(inspected, 1)]
    ok = all(item.status == "accepted" for item in inspected)
    if args.json:
        print(json.dumps({"ok": ok, "inputs": rows}, ensure_ascii=True, indent=2))
    else:
        for row in rows:
            print(f"Input {row['input']}: {row['status']}" + (f" ({row['report_id']})" if "report_id" in row else ""))
            for issue in row["issues"] + row["warnings"]:
                print(f"  {issue['code']}: {issue['message']}" + (f" (line {issue['line']})" if "line" in issue else ""))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
