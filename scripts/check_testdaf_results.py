#!/usr/bin/env python3
"""Compare recorded TestDaF results with explicit targets, without grading language.

Rules reviewed 2026-10-12. This offline helper cannot authenticate a certificate,
verify institutional acceptance, create a combined certificate or predict a pass.
Whole-number transformed inputs are a conservative supported schema, not a claim
that the issuer has published every possible mathematical score value.
"""

from __future__ import annotations

import argparse
import calendar
import datetime as dt
import json
import re
import sys
import urllib.parse
from collections.abc import Mapping
from typing import Any


REVIEW_DATE = "2026-10-12"
REVIEW_DUE = "2027-01-12"
SECTIONS = ("reading", "listening", "writing", "speaking")
BELOW_TDN3 = "<3"
PAYLOAD_FIELDS = {"format", "evidence", "score_kind", "results", "targets",
                  "minimum_tdn5_sections", "provenance"}


def _object(value: Any, name: str) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise ValueError(f"{name} must be an object")
    return value


def _integer(value: Any, name: str, low: int, high: int) -> int:
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"{name} must be a whole-number JSON integer in {low}..{high}; no rounding")
    return value


def _date(value: Any, name: str) -> dt.date:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError(f"{name} must be YYYY-MM-DD")
    try:
        return dt.date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"{name} is not a valid calendar date") from exc


def _text(value: Any, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a nonempty source/reference string")
    return value.strip()


def _choice(value: Any, name: str, choices: set[str]) -> str:
    if not isinstance(value, str) or value not in choices:
        raise ValueError(f"{name} must be one of {', '.join(sorted(choices))}")
    return value


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _artifact_reference(value: Any, name: str) -> str:
    reference = _text(value, name)
    url = urllib.parse.urlsplit(reference)
    path = url.path.rstrip("/").casefold()
    if url.hostname and url.hostname.casefold() in {"testdaf.de", "www.testdaf.de"}:
        if ("/auswertung-des-" in path or "/faq/" in path or path.endswith("/faq") or
                "verifikation-des-testdaf-zertifikats" in path or
                path.endswith("/agb") or
                (path.endswith(".png") and "muster" in path)):
            raise ValueError(f"{name} is public guidance or a specimen, not an individual result reference")
    return reference


def _calendar_months_after(start: dt.date, months: int) -> dt.date:
    month_index = start.year * 12 + start.month - 1 + months
    year, month_zero = divmod(month_index, 12)
    return dt.date(year, month_zero + 1, min(start.day, calendar.monthrange(year, month_zero + 1)[1]))


def _section_values(value: Any, name: str, *, complete: bool) -> dict[str, Any]:
    if isinstance(value, list):
        if len(value) != 4:
            raise ValueError(f"{name} list must have four entries in reading/listening/writing/speaking order")
        value = dict(zip(SECTIONS, value, strict=True))
    obj = _object(value, name)
    if set(obj) - set(SECTIONS):
        raise ValueError(f"{name} has unknown section names")
    if complete and set(obj) != set(SECTIONS):
        raise ValueError(f"{name} must specify every section")
    return {section: obj.get(section) for section in SECTIONS}


def _level(value: Any, kind: str, section: str) -> int | str | None:
    if value is None:
        return None
    if kind == "tdn":
        if value == BELOW_TDN3 and isinstance(value, str):
            return BELOW_TDN3
        return _integer(value, section, 3, 5)
    points = _integer(value, section, 0, 20)
    if points <= 4:
        return BELOW_TDN3
    if points <= 9:
        return 3
    if points <= 15:
        return 4
    return 5


def _provenance(payload: Mapping[str, Any], as_of: dt.date) -> dict[str, Any]:
    evidence = payload["evidence"]
    prov = _object(payload.get("provenance", {}), "provenance")
    allowed = {"record_kind", "source", "sitting_date", "sittings", "section_sitting_dates"}
    if set(prov) - allowed:
        raise ValueError("provenance has unknown fields")
    result: dict[str, Any] = {"status": "missing", "authenticated": False,
                              "institution_acceptance": "not_checked"}
    if not prov:
        return result
    kind = _choice(prov.get("record_kind"), "provenance.record_kind",
                   {"single_sitting", "partial_official", "combined_digital"})
    source = _artifact_reference(prov.get("source"), "provenance.source")
    result.update(record_kind=kind, source=source)
    if kind != "combined_digital":
        if "sittings" in prov or "section_sitting_dates" in prov:
            raise ValueError("a single/partial record cannot contain combined-sitting fields")
        date = _date(prov.get("sitting_date"), "provenance.sitting_date")
        if date > as_of:
            raise ValueError("an established result cannot have a future sitting date")
        result.update(sitting_date=date.isoformat(), status="recorded_not_authenticated")
    else:
        if payload["format"] != "digital" or evidence != "official_certificate":
            raise ValueError("combined_digital requires digital format and an issued official_certificate reference")
        if "sitting_date" in prov:
            raise ValueError("combined_digital uses source sittings and per-section dates")
        sittings = prov.get("sittings")
        if not isinstance(sittings, list) or len(sittings) < 2:
            raise ValueError("combined_digital requires at least two recorded source sittings")
        dates: set[dt.date] = set()
        participant_refs: set[str] = set()
        sources: list[dict[str, str]] = []
        for item in sittings:
            item = _object(item, "source sitting")
            if set(item) != {"date", "format", "participant_ref", "source"}:
                raise ValueError("source sitting requires exactly date, format, participant_ref and source")
            date = _date(item["date"], "source sitting date")
            if item["format"] != "digital" or date < dt.date(2025, 11, 1):
                raise ValueError("combined source sittings must be digital from November 2025 onward")
            if date > as_of or date in dates:
                raise ValueError("source sitting dates must be distinct and not in the future")
            dates.add(date)
            participant_refs.add(_text(item["participant_ref"], "participant_ref"))
            sources.append({"date": date.isoformat(), "format": "digital",
                            "source": _artifact_reference(item["source"], "source sitting reference")})
        if len(participant_refs) != 1:
            raise ValueError("combined source sittings must record the same participant reference")
        section_dates = _section_values(prov.get("section_sitting_dates"), "section_sitting_dates", complete=True)
        for section, value in section_dates.items():
            if _date(value, f"{section} sitting date") not in dates:
                raise ValueError("every combined section date must refer to a recorded source sitting")
        first, last = min(dates), max(dates)
        limit = _calendar_months_after(first, 6)
        # A full additional calendar month is a conservative obvious-contradiction
        # guard, never an alternative eligibility window. Every marginal case
        # still requires issuer confirmation; nothing outside six is approved.
        if last >= _calendar_months_after(first, 7):
            raise ValueError("combined source span clearly exceeds the six-month maximum; verify the actual issuer artifact")
        span = "before_calendar_boundary" if last < limit else (
            "on_calendar_boundary" if last == limit else "beyond_calendar_boundary")
        result.update(status="recorded_combined_requires_verification", sittings=sources,
                      section_sitting_dates=section_dates, same_participant_reference_recorded=True,
                      six_month_span={"first": first.isoformat(), "last": last.isoformat(),
                                     "calendar_limit": limit.isoformat(), "comparison": span,
                                     "issuer_boundary_definition": "not_verified",
                                     "eligibility": "issuer_confirmation_required"})
    if evidence == "learner_report":
        result["status"] = "learner_report_only"
    return result


def _comparison(levels: Mapping[str, Any], targets: Mapping[str, int], required_fives: int) -> tuple[bool | None, dict[str, Any]]:
    unknown = sum(value is None for value in levels.values())
    fives = sum(value == 5 for value in levels.values())
    distribution: bool | None = True if fives >= required_fives else (
        False if fives + unknown < required_fives else None)
    failure = any(value is not None and (value == BELOW_TDN3 or value < targets[section])
                  for section, value in levels.items())
    met = False if failure or distribution is False else (None if unknown else True)
    return met, {"minimum_tdn5_sections": required_fives, "observed_tdn5_sections": fives,
                 "unknown_sections": unknown, "met": distribution}


def check_results(payload: Mapping[str, Any], *, as_of: dt.date | None = None) -> dict[str, Any]:
    """Return a scoped numeric comparison; malformed/unsupported inputs raise ValueError."""
    payload = _object(payload, "input")
    if set(payload) - PAYLOAD_FIELDS:
        raise ValueError("input has unknown fields; practice/raw scores are not supported")
    _choice(payload.get("format"), "format", {"digital", "paper"})
    _choice(payload.get("evidence"), "evidence", {"official_certificate", "official_report", "learner_report"})
    kind = _choice(payload.get("score_kind"), "score_kind", {"tdn", "transformed"})
    if kind == "transformed" and payload["format"] != "digital":
        raise ValueError("score_kind must be tdn, or transformed for digital only; paper raw counts cannot be converted")
    as_of = dt.date.today() if as_of is None else as_of
    if type(as_of) is not dt.date or as_of < _date(REVIEW_DATE, "rule review"):
        raise ValueError("as_of must be a date on or after the bundled rule review")
    raw = _section_values(payload.get("results"), "results", complete=False)
    levels = {section: _level(value, kind, section) for section, value in raw.items()}
    target_values = _section_values(payload.get("targets", {s: 4 for s in SECTIONS}), "targets", complete=True)
    targets = {section: _integer(value, f"{section} target", 3, 5) for section, value in target_values.items()}
    required = _integer(payload.get("minimum_tdn5_sections", 0), "minimum_tdn5_sections", 0, 4)
    provenance = _provenance(payload, as_of)
    if provenance.get("record_kind") == "partial_official" and all(v is not None for v in levels.values()):
        raise ValueError("partial_official needs its unreported section left unknown; do not assemble a complete result")
    met, distribution = _comparison(levels, targets, required)
    default_met, _ = _comparison(levels, {s: 4 for s in SECTIONS}, 0)
    fresh = as_of <= _date(REVIEW_DUE, "review due")
    scope = "conditional_numeric_comparison"
    if provenance["status"] == "recorded_not_authenticated" and payload["evidence"] != "learner_report":
        scope = "recorded_official_results_not_authenticated"
    if not fresh:
        scope = "historical_rule_comparison_requires_refresh"
    sections = {}
    for section, level in levels.items():
        sections[section] = {"reported_value": raw[section], "tdn": level, "target": targets[section],
                             "met": None if level is None else level != BELOW_TDN3 and level >= targets[section],
                             "ordinal_gap": None if level is None or level == BELOW_TDN3 else max(0, targets[section] - level)}
    return {"format": payload["format"], "evidence": payload["evidence"], "score_kind": kind,
            "rule_review": REVIEW_DATE, "mutable_review_due": REVIEW_DUE, "as_of": as_of.isoformat(),
            "rule_freshness": "within_review_interval" if fresh else "review_due",
            "source_ledger": "references/testdaf-result-source-ledger.md",
            "status": "incomplete_result" if any(v is None for v in levels.values()) else "complete_numeric_result",
            "comparison_scope": scope, "sections": sections, "target_met": met,
            "default_4x4_met": default_met, "additional_constraint": distribution, "provenance": provenance,
            "limits": ["Caller-provided provenance is recorded, not authenticated; institution acceptance is not checked.",
                       "This comparison does not assign productive grades, a whole CEFR level, overall TDN, future readiness, admission or a pass probability.",
                       "Transformed integer input is a conservative supported schema; no decimal rounding or practice/raw conversion.",
                       "Combined six-month calendar arithmetic is a disclosed convention; issuer cutoff/eligibility needs confirmation.",
                       "Verify current controlling sources before consequential use, including within the review interval."]}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default="-", help="JSON input file, or - for stdin")
    parser.add_argument("--as-of", help="validation date YYYY-MM-DD (defaults to execution date)")
    args = parser.parse_args(argv)
    try:
        if args.input == "-":
            payload = json.load(sys.stdin, object_pairs_hook=_unique_object)
        else:
            with open(args.input, encoding="utf-8") as handle:
                payload = json.load(handle, object_pairs_hook=_unique_object)
        result = check_results(payload, as_of=_date(args.as_of, "as_of") if args.as_of else None)
    except (ValueError, OSError) as exc:
        print(f"Unsupported or malformed result input: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
