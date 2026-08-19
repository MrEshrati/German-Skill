#!/usr/bin/env python3
"""Deterministic pass checks for the bundled B2 provider snapshots.

This calculator applies published arithmetic to scores already established by
official marking or a separate rubric-based estimate. It does not assess learner
language, resolve invalid examinations, or issue official results.
"""

from __future__ import annotations

import argparse
import json
import sys
from decimal import Decimal, InvalidOperation
from typing import Any


SNAPSHOT_DATE = "2026-08-19"
GOETHE_RAW_TO_RESULT = {
    30: 100, 29: 97, 28: 93, 27: 90, 26: 87, 25: 83,
    24: 80, 23: 77, 22: 73, 21: 70, 20: 67, 19: 63,
    18: 60, 17: 57, 16: 53, 15: 50, 14: 47, 13: 43,
    12: 40, 11: 37, 10: 33, 9: 30, 8: 27, 7: 23,
    6: 20, 5: 17, 4: 13, 3: 10, 2: 7, 1: 3, 0: 0,
}
TELC_WRITING_RESULTS = {
    Decimal(3 * total) for total in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15)
}
TELC_SPEAKING_RESULTS = {Decimal(total) for total in range(74)} | {Decimal(75)}


def _decimal(value: Any, name: str) -> Decimal:
    try:
        number = Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"{name} must be numeric") from exc
    if not number.is_finite():
        raise ValueError(f"{name} must be finite")
    return number


def _bounded(value: Any, name: str, maximum: int, *, step: str = "1") -> Decimal:
    number = _decimal(value, name)
    if number < 0 or number > maximum:
        raise ValueError(f"{name} must be between 0 and {maximum}")
    increment = Decimal(step)
    quotient = number / increment
    if quotient != quotient.to_integral_value():
        raise ValueError(f"{name} must use {step}-point increments")
    return number


def _json_number(number: Decimal) -> int | float:
    if number == number.to_integral_value():
        return int(number)
    return float(number)


def _osd_grade(points: Decimal, kind: str, passed: bool) -> str:
    if not passed:
        return "fail"
    bands = {
        "written": ((62, "very good"), (53, "good"), (42, "pass")),
        "oral": ((27, "very good"), (23, "good"), (18, "pass")),
        "overall": ((88, "very good"), (75, "good"), (60, "pass")),
    }
    for floor, label in bands[kind]:
        if points >= floor:
            return label
    return "fail"


def score_osd(
    reading: Any,
    listening: Any,
    writing: Any,
    speaking: Any,
    *,
    oral_global_zero: bool = False,
) -> dict[str, Any]:
    """Apply the ÖSD ZB2 module minima and speaking knockout."""
    r = _bounded(reading, "reading", 20)
    l = _bounded(listening, "listening", 20)
    w = _bounded(writing, "writing", 30)
    s = _bounded(speaking, "speaking", 30)
    written = r + l + w
    total = written + s
    written_pass = r >= 10 and l >= 10 and w >= 15 and written >= 42
    oral_pass = s >= 18 and not oral_global_zero
    full_pass = written_pass and oral_pass
    return {
        "provider": "osd-zb2",
        "snapshot": SNAPSHOT_DATE,
        "inputs": {
            "reading": _json_number(r), "listening": _json_number(l),
            "writing": _json_number(w), "speaking": _json_number(s),
            "oral_global_zero": oral_global_zero,
        },
        "written": {
            "points": _json_number(written), "pass": written_pass,
            "grade": _osd_grade(written, "written", written_pass),
        },
        "oral": {
            "points": _json_number(s), "pass": oral_pass,
            "grade": _osd_grade(s, "oral", oral_pass),
        },
        "overall": {
            "points": _json_number(total), "pass": full_pass,
            "grade": _osd_grade(total, "overall", full_pass),
        },
        "official_result": False,
    }


def _goethe_grade(points: Decimal) -> str:
    if points >= 90:
        return "very good"
    if points >= 80:
        return "good"
    if points >= 70:
        return "satisfactory"
    if points >= 60:
        return "sufficient"
    return "fail"


def _goethe_receptive(raw: Any, name: str) -> Decimal:
    count = _bounded(raw, name, 30)
    return Decimal(GOETHE_RAW_TO_RESULT[int(count)])


def score_goethe(
    reading_raw: Any = None,
    listening_raw: Any = None,
    writing: Any = None,
    speaking: Any = None,
) -> dict[str, Any]:
    """Convert and report any selected independent Goethe module results."""
    supplied: list[tuple[str, Decimal]] = []
    raw_inputs: dict[str, int] = {}
    if reading_raw is not None:
        supplied.append(("reading", _goethe_receptive(reading_raw, "reading_raw")))
        raw_inputs["reading"] = int(_decimal(reading_raw, "reading_raw"))
    if listening_raw is not None:
        supplied.append(("listening", _goethe_receptive(listening_raw, "listening_raw")))
        raw_inputs["listening"] = int(_decimal(listening_raw, "listening_raw"))
    if writing is not None:
        supplied.append(("writing", _bounded(writing, "writing", 100)))
    if speaking is not None:
        supplied.append(("speaking", _bounded(speaking, "speaking", 100)))
    if not supplied:
        raise ValueError("at least one Goethe module score is required")

    modules = {}
    for name, points in supplied:
        modules[name] = {
            "points": _json_number(points),
            "pass": points >= 60,
            "grade": _goethe_grade(points),
        }
    return {
        "provider": "goethe-b2",
        "snapshot": SNAPSHOT_DATE,
        "raw_inputs": raw_inputs,
        "modules": modules,
        "all_four_pass": all(module["pass"] for module in modules.values()) if len(modules) == 4 else None,
        "overall_total": None,
        "official_result": False,
    }


def _telc_grade(total: Decimal, passed: bool) -> str:
    if not passed:
        return "fail"
    if total >= 270:
        return "very good"
    if total >= 240:
        return "good"
    if total >= 210:
        return "satisfactory"
    return "sufficient"


def score_telc(reading: Any, language_elements: Any, listening: Any, writing: Any, speaking: Any) -> dict[str, Any]:
    """Apply the telc Deutsch B2 written/oral component thresholds."""
    r = _bounded(reading, "reading", 75, step="2.5")
    le = _bounded(language_elements, "language_elements", 30, step="1.5")
    l = _bounded(listening, "listening", 75, step="2.5")
    w = _bounded(writing, "writing", 45, step="3")
    if w not in TELC_WRITING_RESULTS:
        raise ValueError("writing is not attainable from the published rubric values")
    s = _bounded(speaking, "speaking", 75)
    if s not in TELC_SPEAKING_RESULTS:
        raise ValueError("speaking is not attainable from the published rubric values")
    written = r + le + l + w
    total = written + s
    written_pass = written >= 135
    oral_pass = s >= 45
    full_pass = written_pass and oral_pass
    return {
        "provider": "telc-deutsch-b2",
        "snapshot": SNAPSHOT_DATE,
        "inputs": {
            "reading": _json_number(r), "language_elements": _json_number(le),
            "listening": _json_number(l), "writing": _json_number(w),
            "speaking": _json_number(s),
        },
        "written": {"points": _json_number(written), "pass": written_pass},
        "oral": {"points": _json_number(s), "pass": oral_pass},
        "overall": {
            "points": _json_number(total), "pass": full_pass,
            "grade": _telc_grade(total, full_pass),
        },
        "official_result": False,
    }


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="provider", required=True)

    osd = sub.add_parser("osd", help="ÖSD Zertifikat B2")
    for name, maximum in (("reading", 20), ("listening", 20), ("writing", 30), ("speaking", 30)):
        osd.add_argument(f"--{name}", required=True, metavar=f"0-{maximum}")
    osd.add_argument("--oral-global-zero", action="store_true")

    goethe = sub.add_parser("goethe", help="Goethe-Zertifikat B2")
    goethe.add_argument("--reading-raw", metavar="0-30")
    goethe.add_argument("--listening-raw", metavar="0-30")
    goethe.add_argument("--writing", metavar="0-100")
    goethe.add_argument("--speaking", metavar="0-100")

    telc = sub.add_parser("telc", help="telc Deutsch B2")
    for name, maximum in (("reading", 75), ("language-elements", 30), ("listening", 75), ("writing", 45), ("speaking", 75)):
        telc.add_argument(f"--{name}", required=True, metavar=f"0-{maximum}")
    return parser


def main() -> int:
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    args = _parser().parse_args()
    try:
        if args.provider == "osd":
            result = score_osd(args.reading, args.listening, args.writing, args.speaking, oral_global_zero=args.oral_global_zero)
        elif args.provider == "goethe":
            result = score_goethe(args.reading_raw, args.listening_raw, args.writing, args.speaking)
        else:
            result = score_telc(args.reading, args.language_elements, args.listening, args.writing, args.speaking)
    except ValueError as exc:
        raise SystemExit(f"input error: {exc}") from exc
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
