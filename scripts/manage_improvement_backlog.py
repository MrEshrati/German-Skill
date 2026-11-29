#!/usr/bin/env python3
"""Read-only CSI case drafting and backlog lifecycle checks.

Drafts are private, unvalidated Reported cases. This tool cannot establish
actual approval, evidence truth, test success, or publication permission. It
never writes files, executes report prose, opens issues, or changes the skill.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import re
import stat
import sys
import unicodedata
import uuid
from dataclasses import dataclass

from analyze_improvement_reports import analyze
from validate_improvement_report import (
    CATEGORIES, DATE_RE, SEMVER_RE, Issue, ReportError, _Cursor, _SOURCE_LOCATOR, _is_date,
    _linklike, inspect_inputs, privacy_flags, resource_paths,
)

ROOT = pathlib.Path(__file__).resolve().parents[1]
BACKLOG = ROOT / "references" / "improvement-backlog.md"
TITLE = "# Coach German Improvement Backlog"
MAX_BYTES = 1024 * 1024
MAX_ITEMS = 200
MAX_EVENTS = 99
MAX_TRACES = 5000
HEADER_FIELDS = ("Backlog schema", "Visibility")
ITEM_FIELDS = ("Title", "Category", "Affected scope", "Reported versions", "Affected resources",
               "Intake trace", "Current state", "Publication approval")
EVENT_FIELDS = ("Date", "State", "Decision")
VISIBILITIES = ("Private working", "Public sanitized")
ITEM_ID = re.compile(r"CSI-[0-9a-f]{24}")
GROUP_ID = re.compile(r"group-[0-9a-f]{24}")
TRACE_REF = re.compile(r"csi-[0-9a-f]{32}#F(?:0[1-9]|[1-9][0-9])")
PUBLIC_PRIVATE_TRACE = re.compile(r"\bcsi-[0-9a-f]{32}\b|\bgroup-[0-9a-f]{24}\b|\b(?:local-private|learner-data|\.release-evaluation)[/\\]", re.I)
IMPLEMENTATION_REF = re.compile(r"(?:commit:(?:[0-9a-f]{40}|[0-9a-f]{64})|PR #[1-9][0-9]*|https://github\.com/MrEshrati/German-Skill/pull/[1-9][0-9]*)")
STAGE_FIELDS = {
    "Reported": ("Origin", "Intake note"),
    "Under review": ("Review plan", "Review reference"),
    "Validated": ("Validation method", "Verified versions", "Confirmed scope", "Confirmed resources", "Supporting evidence", "Evidence reference", "Limits"),
    "Rejected": ("Reason", "Evidence reference"),
    "Planned": ("Approval", "Proposed improvement", "Acceptance criteria", "Regression plan", "Target version"),
    "Implemented": ("Implementation reference", "Changed resources", "Implementation summary"),
    "Tested": ("Test result", "Acceptance evidence", "Regression evidence", "Test reference", "Limits"),
    "Released": ("Released version", "Release evidence"),
}
TRANSITIONS = {
    "Reported": {"Under review"},
    "Under review": {"Validated", "Rejected"},
    "Rejected": {"Under review"},
    "Validated": {"Planned", "Under review"},
    "Planned": {"Implemented", "Under review"},
    "Implemented": {"Tested", "Planned", "Under review"},
    "Tested": {"Released", "Planned", "Under review"},
    "Released": set(),
}
VALIDATION_METHODS = {"Reproduction", "Source review", "Independent artifact review", "Combined"}
NON_SUBSTANTIVE = {"none", "unknown", "tbd", "pending", "not applicable", "not checked", "n/a"}


@dataclass(frozen=True)
class Event:
    id: str
    fields: dict[str, str]


@dataclass(frozen=True)
class Case:
    id: str
    fields: dict[str, str]
    events: tuple[Event, ...]


@dataclass(frozen=True)
class Backlog:
    visibility: str
    items: tuple[Case, ...]


def _fail(code: str, message: str, line: int | None = None) -> None:
    raise ReportError(code, message, line)


def _substantive(fields: dict, labels, positions: dict) -> None:
    for label in labels:
        if fields[label].casefold() in NON_SUBSTANTIVE:
            _fail("MISSING_GATE_EVIDENCE", f"{label!r} requires a substantive, sanitized record.", positions[label])


def _versions(value: str, *, allow_unknown: bool) -> tuple[str, ...]:
    values = tuple(value.split("; "))
    if len(set(values)) != len(values) or any(
        not SEMVER_RE.fullmatch(v) and not (allow_unknown and v == "unknown") for v in values
    ):
        _fail("INVALID_VERSION_LIST", "Expected unique semicolon-separated Semantic Versions (unknown only for reported versions).")
    return values


def _resources(value: str, *, require_known: bool, line: int) -> tuple[str, ...]:
    try:
        paths = resource_paths(value)
    except ReportError as exc:
        _fail(exc.issue.code, exc.issue.message, line)
    if require_known and not paths:
        _fail("RESOURCE_REQUIRED", "A confirmed or implementation-stage case needs identified resources.", line)
    return paths


def _validate_trace(value: str, visibility: str, line: int) -> None:
    if visibility == "Public sanitized":
        if value != "Withheld":
            _fail("PUBLIC_PRIVATE_TRACE", "Public case intake trace must be Withheld; retain the mapping privately.", line)
        return
    parts = value.split("; ")
    if (len(parts) < 2 or len(parts) - 1 > MAX_TRACES or not GROUP_ID.fullmatch(parts[0])
            or any(not TRACE_REF.fullmatch(ref) for ref in parts[1:])
            or len(set(parts[1:])) != len(parts) - 1):
        _fail("INVALID_INTAKE_TRACE", "Private trace requires a group ID and unique report-ID/finding references.", line)


def _release_record(version: str, evidence: str, event_date: str, root: pathlib.Path, line: int) -> None:
    if not SEMVER_RE.fullmatch(version) or "-" in version.split("+", 1)[0]:
        _fail("STABLE_RELEASE_REQUIRED", "Released requires an actual stable Semantic Version, not a development merge.", line)
    expected = f"references/release-evidence-{version}.md"
    if evidence != expected:
        _fail("RELEASE_EVIDENCE_MISMATCH", "Released version must name its own fixed release evidence record.", line)
    try:
        ledger = (root / "references/version-ledger.md").read_text(encoding="utf-8")
        history = ledger.split("## Release history\n", 1)[1].split("\n## ", 1)[0]
        match = re.search(rf"^\| {re.escape(version)} \| ([0-9]{{4}}-[0-9]{{2}}-[0-9]{{2}}) \| Complete \|", history, re.M)
        if not match or not _is_date(match.group(1)) or match.group(1) > event_date:
            _fail("RELEASE_NOT_RECORDED", "Stable version is not recorded as Complete by the event date.", line)
        record = (root / expected).read_text(encoding="utf-8")
        identity = record.split("## Release identity\n", 1)[1].split("\n## ", 1)[0]
        if (not re.search(rf"^\| Version \| `?{re.escape(version)}`? \|$", identity, re.M)
                or not re.search(r"^\| Evidence status \| Complete(?:[^|]*)\|$", identity, re.M)):
            _fail("RELEASE_NOT_RECORDED", "The corresponding stable release identity/evidence is incomplete.", line)
    except ReportError:
        raise
    except (OSError, UnicodeError, IndexError):
        _fail("RELEASE_NOT_RECORDED", "Required fixed release ledger/evidence is unavailable.", line)


def _validate_event(fields: dict, p: dict, previous: Event | None, root: pathlib.Path) -> None:
    state = fields["State"]
    if not _is_date(fields["Date"]):
        _fail("INVALID_DATE", "Event requires an actual calendar date.", p["Date"])
    if previous is None and state != "Reported":
        _fail("INITIAL_STATE", "First event must be Reported.", p["State"])
    if previous is not None:
        if fields["Date"] < previous.fields["Date"]:
            _fail("EVENT_DATE_ORDER", "Event dates may not move backwards.", p["Date"])
        if state not in TRANSITIONS[previous.fields["State"]]:
            _fail("ILLEGAL_TRANSITION", "Lifecycle transition is not allowed; record review or rework instead.", p["State"])
    _substantive(fields, ("Decision",) + STAGE_FIELDS[state], p)
    if state == "Reported" and fields["Origin"] != "Submitted reports":
        _fail("INVALID_ORIGIN", "This report-based backlog requires Submitted reports as origin.", p["Origin"])
    if state == "Validated":
        if fields["Validation method"] not in VALIDATION_METHODS:
            _fail("INVALID_VALIDATION_METHOD", "Choose a documented independent validation method.", p["Validation method"])
        _versions(fields["Verified versions"], allow_unknown=False)
        _resources(fields["Confirmed resources"], require_known=True, line=p["Confirmed resources"])
        if fields["Validation method"] == "Source review":
            evidence = fields["Supporting evidence"] + " " + fields["Evidence reference"]
            if not any(_is_date(m.group()) for m in DATE_RE.finditer(evidence)) or not _SOURCE_LOCATOR.search(evidence):
                _fail("SOURCE_REVIEW_RECORD", "A source-review validation needs a real ISO date and recognizable source locator.", p["Supporting evidence"])
    if state == "Planned":
        if fields["Approval"] != "Maintainer approved":
            _fail("PLAN_NOT_APPROVED", "Planning requires explicitly recorded maintainer approval.", p["Approval"])
        if not SEMVER_RE.fullmatch(fields["Target version"]):
            _fail("INVALID_TARGET", "Planning requires a target Semantic Version.", p["Target version"])
    if state == "Implemented":
        if not IMPLEMENTATION_REF.fullmatch(fields["Implementation reference"]):
            _fail("INVALID_IMPLEMENTATION_REF", "Use a commit reference or this repository's PR reference.", p["Implementation reference"])
        _resources(fields["Changed resources"], require_known=True, line=p["Changed resources"])
    if state == "Tested" and fields["Test result"] != "Passed":
        _fail("TEST_GATE", "Tested requires Passed; send failed or incomplete work back to Planned.", p["Test result"])
    if state == "Released":
        _release_record(fields["Released version"], fields["Release evidence"], fields["Date"], root, p["Released version"])


def _decode(data: bytes) -> str:
    if len(data) > MAX_BYTES:
        _fail("SIZE_LIMIT", "Backlog exceeds 1 MiB; review cases in smaller files.")
    try:
        text = data.decode("utf-8-sig").replace("\r\n", "\n")
    except UnicodeDecodeError:
        _fail("INVALID_UTF8", "Backlog must be valid UTF-8.")
    if any(ch != "\n" and unicodedata.category(ch) in {"Cc", "Cf", "Cs", "Zl", "Zp"} for ch in text):
        _fail("CONTROL_CHARACTER", "Backlog contains a forbidden control or format character.")
    return text


def parse_backlog(data: bytes, *, root: pathlib.Path = ROOT, require_public: bool = False) -> Backlog:
    """Check structure, legal event chains and gate records, not the truth of statements."""
    text = _decode(data)
    flags = privacy_flags(text)
    if flags:
        first = flags[0]
        _fail(first.code, first.message, first.line)
    c = _Cursor(text)
    c.expect(TITLE)
    c.separator()
    header, hp = c.fields(HEADER_FIELDS)
    if header["Backlog schema"] != "1.0":
        _fail("UNSUPPORTED_BACKLOG_SCHEMA", "Expected backlog schema 1.0.", hp["Backlog schema"])
    if header["Visibility"] not in VISIBILITIES:
        _fail("INVALID_VISIBILITY", "Expected Private working or Public sanitized.", hp["Visibility"])
    visibility = header["Visibility"]
    if require_public and visibility != "Public sanitized":
        _fail("PUBLIC_VISIBILITY_REQUIRED", "The public tracker must use Public sanitized visibility.", hp["Visibility"])
    if visibility == "Public sanitized" and PUBLIC_PRIVATE_TRACE.search(text):
        _fail("PUBLIC_PRIVATE_TRACE", "Public tracker must not contain private report/group IDs or private storage locators.")
    c.separator()
    c.expect("## Items")
    c.separator()
    if c.pos < len(c.lines) and c.lines[c.pos] == "None":
        c.expect("None")
        c.finish()
        return Backlog(visibility, ())
    items, seen = [], set()
    while c.pos < len(c.lines):
        if len(items) >= MAX_ITEMS:
            _fail("ITEM_LIMIT", "At most 200 cases per backlog file.", c.pos + 1)
        heading = c.lines[c.pos]
        ident = heading.removeprefix("### Item ")
        if not heading.startswith("### Item ") or not ITEM_ID.fullmatch(ident) or ident in seen:
            _fail("INVALID_ITEM_ID", "Expected a unique opaque CSI item heading.", c.pos + 1)
        seen.add(ident)
        c.expect(heading)
        c.separator()
        fields, p = c.fields(ITEM_FIELDS)
        _substantive(fields, ("Title",), p)
        if fields["Affected scope"] != "unknown":
            _substantive(fields, ("Affected scope",), p)
        if fields["Category"] not in CATEGORIES or fields["Current state"] not in STAGE_FIELDS:
            _fail("INVALID_ITEM_ENUM", "Case category or state is unsupported.", p["Category"])
        _versions(fields["Reported versions"], allow_unknown=True)
        _resources(fields["Affected resources"], require_known=False, line=p["Affected resources"])
        _validate_trace(fields["Intake trace"], visibility, p["Intake trace"])
        approval = fields["Publication approval"]
        approved = approval.startswith("Approved ") and _is_date(approval.removeprefix("Approved "))
        if not approved and (visibility == "Public sanitized" or approval != "Not approved"):
            _fail("PUBLICATION_APPROVAL", "Public cases require an explicit dated publication approval.", p["Publication approval"])
        c.separator()
        events = []
        while c.pos < len(c.lines) and c.lines[c.pos].startswith("#### Event "):
            if len(events) >= MAX_EVENTS:
                _fail("EVENT_LIMIT", "At most 99 events per case; maintain the history for review.", c.pos + 1)
            event_id = f"E{len(events) + 1:02}"
            c.expect(f"#### Event {event_id}")
            c.separator()
            common, cp = c.fields(EVENT_FIELDS)
            if common["State"] not in STAGE_FIELDS:
                _fail("INVALID_EVENT_STATE", "Event state is unsupported.", cp["State"])
            extra, ep = c.fields(STAGE_FIELDS[common["State"]])
            ef, epos = {**common, **extra}, {**cp, **ep}
            _validate_event(ef, epos, events[-1] if events else None, root)
            events.append(Event(event_id, ef))
            if c.pos < len(c.lines):
                c.separator()
        if not events or fields["Current state"] != events[-1].fields["State"]:
            _fail("CURRENT_STATE_MISMATCH", "Current state must match the last recorded event.", p["Current state"])
        if fields["Current state"] in {"Validated", "Planned", "Implemented", "Tested", "Released"}:
            confirmed = next(e.fields for e in reversed(events) if e.fields["State"] == "Validated")
            if (fields["Affected scope"] != confirmed["Confirmed scope"]
                    or set(resource_paths(fields["Affected resources"])) != set(resource_paths(confirmed["Confirmed resources"]))):
                _fail("VALIDATED_SCOPE_MISMATCH", "Current scope/resources must match the latest validation; reopen review before changing them.", p["Affected scope"])
        if approved and approval.removeprefix("Approved ") < events[0].fields["Date"]:
            _fail("PUBLICATION_APPROVAL", "Publication approval may not predate the reported case.", p["Publication approval"])
        if visibility == "Public sanitized" and approval.removeprefix("Approved ") < events[-1].fields["Date"]:
            _fail("PUBLICATION_APPROVAL", "Public approval must cover the latest event; reapprove the sanitized update.", p["Publication approval"])
        items.append(Case(ident, fields, tuple(events)))
    c.finish()
    if not items:
        _fail("EMPTY_ITEMS", "Use None for an empty tracker.")
    return Backlog(visibility, tuple(items))


def inspect_backlog(path: pathlib.Path, *, require_public: bool = False) -> dict:
    try:
        if path.suffix.casefold() != ".md" or _linklike(path) or not stat.S_ISREG(path.stat().st_mode):
            _fail("NOT_BACKLOG_FILE", "Expected a regular Markdown backlog file, not a link.")
        with path.open("rb") as handle:
            data = handle.read(MAX_BYTES + 1)
        checked = parse_backlog(data, require_public=require_public or path.resolve() == BACKLOG.resolve())
        return {"ok": True, "visibility": checked.visibility, "item_count": len(checked.items),
                "items": [{"id": x.id, "category": x.fields["Category"], "state": x.fields["Current state"],
                           "events": len(x.events)} for x in checked.items], "issues": []}
    except ReportError as exc:
        return {"ok": False, "issues": [exc.issue.as_dict()]}
    except (OSError, ValueError):
        return {"ok": False, "issues": [Issue("READ_ERROR", "Backlog input could not be read.").as_dict()]}


def draft_case(group: dict, date: str, ident: str | None = None) -> str:
    """Render a private Reported case from a selected analyzer group, never an approved task."""
    if not _is_date(date):
        _fail("INVALID_DATE", "Draft requires a valid calendar date.")
    ident = ident or "CSI-" + uuid.uuid4().hex[:24]
    if not ITEM_ID.fullmatch(ident):
        _fail("INVALID_ITEM_ID", "Invalid opaque item identifier.")
    if group.get("state") != "unvalidated" or not GROUP_ID.fullmatch(group.get("group_id", "")):
        _fail("INVALID_GROUP", "Draft requires a selected unvalidated analyzer group.")
    refs = sorted({f"{rid}#{finding}" for ref in group["references"]
                   for rid in ref["equivalent_report_ids"] for finding in ref["finding_ids"]})
    if not refs or len(refs) > MAX_TRACES:
        _fail("TRACE_LIMIT", "Too many or no report references; select a smaller reviewed batch.")
    fields = {
        "Title": group["title"], "Category": group["category"],
        "Affected scope": group["affected_scope"], "Reported versions": "; ".join(sorted(group["affected_versions"])),
        "Affected resources": "; ".join(group["affected_resources"]) or "unknown",
        "Intake trace": "; ".join([group["group_id"], *refs]), "Current state": "Reported",
        "Publication approval": "Not approved",
    }
    event = {"Date": date, "State": "Reported", "Decision": "Unvalidated candidate; maintainer review is required before any change.",
             "Origin": "Submitted reports", "Intake note": f"Selected analyzer group reports {group['distinct_content_reports']} distinct-content contribution(s); this does not establish independent evidence."}
    lines = [TITLE, "", "- Backlog schema: 1.0", "- Visibility: Private working", "", "## Items", "",
             f"### Item {ident}", "", *(f"- {k}: {fields[k]}" for k in ITEM_FIELDS), "", "#### Event E01", "",
             *(f"- {k}: {event[k]}" for k in EVENT_FIELDS + STAGE_FIELDS["Reported"]), ""]
    output = "\n".join(lines)
    parse_backlog(output.encode("utf-8"))  # Fail closed on unsafe or malformed draft values.
    return output


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check", help="check a selected private or public Markdown case tracker")
    check.add_argument("path", nargs="?", default=str(BACKLOG))
    check.add_argument("--json", action="store_true")
    check.add_argument("--public", action="store_true", help="require an approved sanitized public tracker, even for a draft copy")
    draft = sub.add_parser("draft", help="print a private Reported case for one explicitly selected group")
    draft.add_argument("group_id", help="group ID from a clean local analyzer result")
    draft.add_argument("inputs", nargs="+", help="same selected report files/directories")
    draft.add_argument("--date", default=dt.date.today().isoformat())
    draft.add_argument("--strict-filename", action="store_true")
    args = parser.parse_args(argv)
    if args.command == "check":
        result = inspect_backlog(pathlib.Path(args.path), require_public=args.public)
        if args.json:
            print(json.dumps(result, ensure_ascii=True, indent=2))
        elif result["ok"]:
            print(f"Backlog structure passes: {result['item_count']} case(s), {result['visibility']}. Human evidence/approval review remains required.")
            for item in result["items"]:
                print(f"{item['id']}: {item['state']} ({item['category']}, {item['events']} event(s))")
        else:
            for issue in result["issues"]:
                print(f"{issue['code']}: {issue['message']}" + (f" (line {issue['line']})" if "line" in issue else ""))
        return 0 if result["ok"] else 1
    try:
        if not GROUP_ID.fullmatch(args.group_id):
            _fail("INVALID_GROUP", "Select an analyzer group ID explicitly.")
        result = analyze(inspect_inputs(args.inputs, strict_filename=args.strict_filename))
        if not result["ok"]:
            _fail("INTAKE_NOT_CLEAN", "Resolve or exclude invalid, privacy-review or conflicting inputs explicitly before drafting.")
        group = next((g for g in result["candidate_groups"] if g["group_id"] == args.group_id), None)
        if group is None:
            _fail("GROUP_NOT_FOUND", "Selected group is not present in the eligible batch.")
        sys.stdout.write(draft_case(group, args.date))
        return 0
    except ReportError as exc:
        # Keep stdout exclusively the draft on successful runs, so redirection is safe.
        print(f"{exc.issue.code}: {exc.issue.message}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
