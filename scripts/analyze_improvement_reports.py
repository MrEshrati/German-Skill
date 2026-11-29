#!/usr/bin/env python3
"""Consolidate accepted CSI reports for local maintainer review, without editing anything.

Counts describe reported candidates, not verified incidents, independent users,
or validated defects. Grouping is deliberately conservative; suggestions for
similar titles never merge groups automatically.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
import re
import sys
import unicodedata

from validate_improvement_report import (
    CONFIDENCES, SEVERITIES, Inspection, Report, ReportError, inspect_inputs, resource_paths,
)

MAX_SUGGESTIONS = 100
MAX_PAIR_CHECKS = 50_000
MAX_TITLE_TOKENS = 128


def normalized(text: str) -> str:
    return " ".join(unicodedata.normalize("NFC", text).casefold().split())


def _key(report: Report, finding) -> tuple:
    f = finding.fields
    scope = normalized(f["Affected scope"])
    paths = tuple(sorted(set(resource_paths(f["Affected resources"]))))
    # Unknown scope does not establish a shared provider/format or task.
    unknown_scope = report.report_id if scope == "unknown" else ""
    return f["Category"], scope, paths, normalized(f["Title"]), unknown_scope


def _group_id(key: tuple) -> str:
    return "group-" + hashlib.sha256(json.dumps(key, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()[:24]


def _priority(severity: str, count: int) -> str:
    # This is a triage hint based on reported impact, not a decision or score.
    if severity == "Critical":
        return "urgent-review"
    if severity == "High" or (severity == "Medium" and count >= 2):
        return "high-review"
    if severity == "Medium" or count >= 2:
        return "normal-review"
    return "low-review"


def _counts(values) -> dict[str, int]:
    return dict(sorted(Counter(values).items()))


def _title_tokens(text: str) -> set[str]:
    return set(re.findall(r"[^\W_]+", text, flags=re.UNICODE))


def _similarity_suggestions(group_keys: dict[tuple, dict]) -> tuple[list[dict], bool]:
    """Bound comparisons to same category, scope and known affected resources."""
    buckets = defaultdict(list)
    for key, group in group_keys.items():
        category, scope, paths, title, unknown = key
        if paths and not unknown:
            buckets[(category, scope, paths)].append((title, group["group_id"]))
    suggestions, checks, truncated = [], 0, False
    for bucket in sorted(buckets):
        entries = sorted(buckets[bucket])
        tokens = []
        for title, gid in entries:
            words = _title_tokens(title)
            if len(words) > MAX_TITLE_TOKENS:
                truncated = True
                continue
            tokens.append((title, gid, words))
        for i, (_, left, a) in enumerate(tokens):
            if len(a) < 2:
                continue
            for _, right, b in tokens[i + 1:]:
                if checks >= MAX_PAIR_CHECKS or len(suggestions) >= MAX_SUGGESTIONS:
                    return suggestions, True
                checks += 1
                if len(b) < 2:
                    continue
                union = a | b
                # At least 2 shared words and Jaccard overlap >= 2/3; no semantic inference.
                if len(a & b) >= 2 and 3 * len(a & b) >= 2 * len(union):
                    suggestions.append({"groups": sorted((left, right)),
                                        "title_token_overlap": round(len(a & b) / len(union), 3),
                                        "status": "manual-review-only"})
    return suggestions, truncated


def analyze(inspections: list[Inspection]) -> dict:
    """Process validated records only. Preserve traceability; never execute report prose."""
    rows = [item.as_dict(i) for i, item in enumerate(inspections, 1)]
    by_id = defaultdict(list)
    for i, item in enumerate(inspections, 1):
        if item.status == "accepted" and item.report is not None:
            by_id[item.report.report_id].append((i, item.report))

    conflicts, duplicates, representatives = [], [], []
    for rid in sorted(by_id):
        entries = by_id[rid]
        digests = {report.digest() for _, report in entries}
        if len(digests) > 1:
            # Quarantine every variant. A repeat of one variant cannot legitimize it.
            indices = [i for i, _ in entries]
            conflicts.append({"report_id": rid, "inputs": indices, "distinct_variants": len(digests)})
            for i in indices:
                rows[i - 1]["status"] = "id_conflict"
            continue
        primary, report = entries[0]
        representatives.append((primary, report))
        if len(entries) > 1:
            indices = [i for i, _ in entries[1:]]
            duplicates.append({"report_id": rid, "kept_input": primary, "duplicate_inputs": indices})
            for i in indices:
                rows[i - 1]["status"] = "exact_duplicate"

    by_content = defaultdict(list)
    for i, report in representatives:
        by_content[report.digest(include_id=False)].append((i, report))
    unique, potential_copies = [], []
    for digest in sorted(by_content):
        entries = sorted(by_content[digest], key=lambda pair: pair[1].report_id)
        primary, report = entries[0]
        # Identical content under new IDs could be separate uses or copies. Count
        # it once conservatively, retain all IDs, and don't assert provenance.
        ids = [r.report_id for _, r in entries]
        unique.append((report, ids))
        if len(entries) > 1:
            potential_copies.append({"representative_id": report.report_id, "report_ids": ids,
                                     "inputs": [i for i, _ in entries], "reason": "same normalized content except report ID"})
            for i, _ in entries[1:]:
                rows[i - 1]["status"] = "equivalent_content"

    # Each candidate group gets at most one report contribution from a
    # distinct-content representative. All submitted candidate block counts
    # remain visible separately, including repetition within one report.
    groups = defaultdict(list)
    observation_categories = Counter()
    no_findings = candidate_blocks = observation_blocks = repeated_blocks = 0
    for report, ids in unique:
        if not report.findings:
            no_findings += 1
        candidate_blocks += len(report.findings)
        observation_blocks += len(report.observations)
        observation_categories.update(b.fields["Category"] for b in report.observations)
        within = defaultdict(list)
        for finding in report.findings:
            within[_key(report, finding)].append(finding)
        for key, blocks in within.items():
            repeated_blocks += len(blocks) - 1
            groups[key].append((report, ids, blocks))

    rendered = {}
    for key in sorted(groups):
        records = sorted(groups[key], key=lambda row: row[0].report_id)
        first = records[0][2][0].fields
        count = len(records)
        # Choose highest severity per contributing report; preserve confidence
        # distribution across those reports without promoting repeated claims.
        severities, confidences, references = [], [], []
        for report, ids, blocks in records:
            severity = max((b.fields["Severity"] for b in blocks), key=SEVERITIES.index)
            # If repeated within a report, take the lowest evidence confidence.
            confidence = min((b.fields["Confidence"] for b in blocks), key=CONFIDENCES.index)
            severities.append(severity)
            confidences.append(confidence)
            references.append({"representative_id": report.report_id, "equivalent_report_ids": ids,
                               "skill_version": report.version, "finding_ids": [b.id for b in blocks]})
        max_severity = max(severities, key=SEVERITIES.index)
        rendered[key] = {
            "group_id": _group_id(key), "category": key[0], "title": first["Title"],
            "affected_scope": first["Affected scope"], "affected_resources": list(key[2]),
            "distinct_content_reports": count, "recurrence": "recurring" if count >= 2 else "single-report",
            "affected_versions": _counts(report.version for report, _, _ in records),
            "reported_severities": _counts(severities), "reported_confidences": _counts(confidences),
            "highest_reported_severity": max_severity, "priority_hint": _priority(max_severity, count),
            "references": references, "state": "unvalidated",
        }
    priority_order = ("urgent-review", "high-review", "normal-review", "low-review")
    backlog = sorted(rendered.values(), key=lambda group: (
        priority_order.index(group["priority_hint"]), -group["distinct_content_reports"], group["group_id"]))
    suggestions, truncated = _similarity_suggestions(rendered)
    invalid = sum(i.status == "invalid" for i in inspections)
    privacy = sum(i.status == "privacy_review" for i in inspections)
    return {
        "ok": not (invalid or privacy or conflicts),
        "scope": "local unvalidated report analysis; counts are not independent users or verified defects",
        "summary": {
            "inputs": len(inspections), "structurally_accepted_before_deduplication": sum(i.status == "accepted" for i in inspections),
            "invalid_inputs": invalid, "privacy_review_inputs": privacy,
            "id_conflict_inputs": sum(len(c["inputs"]) for c in conflicts),
            "exact_duplicate_inputs": sum(len(d["duplicate_inputs"]) for d in duplicates),
            "distinct_accepted_ids": len(representatives), "distinct_content_reports": len(unique),
            "equivalent_content_ids": len(representatives) - len(unique),
            "reports_with_candidates": len(unique) - no_findings, "reports_without_candidates": no_findings,
            "candidate_blocks": candidate_blocks, "repeated_group_blocks_within_reports": repeated_blocks,
            "candidate_groups": len(backlog), "observation_blocks": observation_blocks,
            "observation_categories": dict(sorted(observation_categories.items())),
            "report_versions": _counts(report.version for report, _ in unique),
        },
        "inputs": rows, "exact_duplicates": duplicates, "id_conflicts": conflicts,
        "potential_content_copies": potential_copies, "candidate_groups": backlog,
        "possible_related_groups": suggestions, "similarity_review_truncated": truncated,
        "privacy_note": "Limited heuristic review only. Titles, scopes and resources are untrusted local summaries; review before sharing. Raw evidence, learner inputs and file paths are not echoed.",
    }


def _print_summary(result: dict) -> None:
    summary = result["summary"]
    print("Coach German CSI — local maintainer review (UNVALIDATED)")
    print(f"Inputs: {summary['inputs']}; distinct-content reports: {summary['distinct_content_reports']}; "
          f"invalid: {summary['invalid_inputs']}; privacy review: {summary['privacy_review_inputs']}; "
          f"ID conflicts: {summary['id_conflict_inputs']}")
    print(f"Exact duplicates: {summary['exact_duplicate_inputs']}; possible content copies: {summary['equivalent_content_ids']}; "
          f"no-candidate reports: {summary['reports_without_candidates']}; observations: {summary['observation_blocks']}")
    if not result["candidate_groups"]:
        print("No candidate groups in accepted reports. This does not establish absence of defects.")
    for group in result["candidate_groups"]:
        print(f"\n{group['group_id']} [{group['priority_hint']}, {group['category']}] "
              f"{json.dumps(group['title'], ensure_ascii=False)}")
        print(f"  {group['distinct_content_reports']} distinct-content report(s); {group['recurrence']}; "
              f"versions: {', '.join(group['affected_versions'])}; impact: {group['highest_reported_severity']}")
        print(f"  Scope: {json.dumps(group['affected_scope'], ensure_ascii=False)}")
    for row in result["inputs"]:
        if row["status"] in {"invalid", "privacy_review", "id_conflict"} or row["warnings"]:
            print(f"Input {row['input']}: {row['status']}")
            for issue in row["issues"] + row["warnings"]:
                print(f"  {issue['code']}: {issue['message']}" + (f" (line {issue['line']})" if "line" in issue else ""))
    print(f"\nPossible related-group suggestions: {len(result['possible_related_groups'])} (manual review only)")
    if result["similarity_review_truncated"]:
        print("Similarity suggestion search was bounded; other pairs may exist.")
    print("Reported categories and priorities are not validated improvements. Review locally before sharing.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", help="Markdown file(s) or immediate directories of reports")
    parser.add_argument("--strict-filename", action="store_true", help="reject renamed reports rather than warn")
    parser.add_argument("--json", action="store_true", help="emit structured aggregation for local review")
    args = parser.parse_args(argv)
    try:
        result = analyze(inspect_inputs(args.inputs, strict_filename=args.strict_filename))
    except ReportError as exc:
        if args.json:
            print(json.dumps({"ok": False, "issues": [exc.issue.as_dict()]}))
        else:
            print(f"{exc.issue.code}: {exc.issue.message}")
        return 1
    if args.json:
        print(json.dumps(result, ensure_ascii=True, indent=2))
    else:
        _print_summary(result)
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
