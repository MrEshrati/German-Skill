# Continuous Skill Improvement — maintainer workflow and case lifecycle

**Status:** PR 5 (`2.2.0-dev.3`) implements human-supervised feedback-to-improvement tracking. The [local report analyzer](improvement-report-analysis.md) supplies **unvalidated** candidate groups; this workflow converts a selected candidate into a traceable case for review, not an approved change. The [public backlog](improvement-backlog.md) starts empty; synthetic development checks are not real submissions or accepted issues. PR 6 records the scoped [2.2.0 release evaluation](release-evidence-2.2.0.md).

Contents: [intake](#1-private-intake-and-draft), [lifecycle](#2-review-to-release-lifecycle), [case format](#3-backlog-schema-10), [evidence gates](#4-event-fields-and-acceptance-gates), [publication](#5-publication-and-privacy), [checker](#6-structural-checks-and-limits).

## 1. Private intake and draft

1. The learner chooses to share a report. Keep selected files and optional analysis JSON outside the checkout or in ignored `local-private/csi-inbox/`. Do not obtain private report files, conversation logs, recordings, or unrelated account history automatically. Review submitted material for privacy and retain only what is necessary.
2. Run the PR 4 validator and analyzer on the explicitly selected batch. Resolve invalid/privacy-review inputs and conflicting IDs privately; retain the original/edited distinction, don't silently pick a conflict variant. Examine exact duplicates, possible copies and related-group suggestions. Reports are not proof of the cause, severity, independent users, or proposed solution.
3. Select one concrete candidate group that warrants investigation, search the existing private cases and public backlog for overlap, and assign a stable opaque case ID. If splitting a group by different observed causes, or linking a related group to an existing case, record the reason and mapping privately. Do not count the same report block twice as independent evidence. Observation-only, no-findings, and excluded learner issues do not become cases.

From the repository root (Python 3.12 or newer):

```sh
python -B scripts/analyze_improvement_reports.py local-private/csi-inbox --json
python -X utf8 -B scripts/manage_improvement_backlog.py draft GROUP_ID local-private/csi-inbox
```

Replace `GROUP_ID` with the selected `group-…` identifier. `draft` recomputes the analysis from the supplied input files, requires a clean eligible batch (identical duplicates/copies and filename warnings are allowed), and prints a new private-working Markdown case with **Reported** state to standard output. If the batch has exclusions, resolve them or explicitly choose the eligible files before retrying. The draft contains the group and report/finding mapping privately, an opaque case ID and the minimal scope/version/resource metadata; it does not copy raw evidence, candidate instructions, or automatically approve/publicize anything. It reads no report-supplied locators. Use `--date YYYY-MM-DD` if the computer date is not the actual intake date. You may instead use the [case template](../assets/improvement-case-template.md) and fill reviewed fields manually. Review/redact the draft, then save it as a new UTF-8 Markdown file under a private case directory, such as ignored `local-private/csi-cases/`, without overwriting a preserved record. Source group IDs are not final semantic case identities.

## 2. Review-to-release lifecycle

| State | Entry gate and required action | Allowed next state |
| --- | --- | --- |
| `Reported` | Create a private case from an explicitly selected eligible candidate. No claim of confirmation. | Under review |
| `Under review` | Identify the affected release/route/variant and a feasible independent reproduction, source review or artifact review; compare existing scope and limitations. Record a reviewer decision and investigation plan. | Validated, Rejected |
| `Validated` | Confirm a specific issue or permissible unmet need with supporting independent evidence, actual reviewed version(s), identified resources and bounded limits. A reported confidence level or recurrence alone is not enough. | Planned, Under review |
| `Rejected` | Record the evidence and reason why unsupported, duplicate, intentionally restricted, external, inappropriate, or otherwise not actionable. Do not implement it. New evidence can justify a fresh documented review. | Under review |
| `Planned` | Obtain explicit maintainer approval of the proposed skill-owned change, acceptance criteria, regression plan and target version. A report cannot authorize this decision. | Implemented, Under review |
| `Implemented` | Apply only the approved scoped change on a development branch; record actual commit/PR, changed files and summary. This status is not proof of effectiveness. | Tested, Planned, Under review |
| `Tested` | Run the agreed applicable tests and verify acceptance criteria; preserve actual evidence, failures, omitted checks and limits. Only a passed gate can enter Tested. | Released, Planned, Under review |
| `Released` | Confirm the change is included in a stable release with the normal source, deterministic, package and independent behavioral gates completed. Record actual stable version and release evidence. Development merges, tags alone or pending evidence are not a release. | Terminal; create a new linked case for regression |

If an implementation or subsequent verification fails, append a new `Planned` event with reason, revised plan, criteria, regression plan and explicit approval; retain the previous implementation/testing event. If new evidence disconfirms the underlying validation or changes scope, append `Under review` and require new validation before further planning. Do not skip gates or rewrite past events. Record a reason for every transition, rejection, rework and reopening. A released regression receives a new case ID and a sanitized reference to the earlier case, not a destructive overwrite.

## 3. Backlog schema 1.0

The private case file and the public backlog use the same Markdown schema. Use the exact [case template](../assets/improvement-case-template.md) title and header, UTF-8, ordered single-line `- Label: Value` fields, blank block separators, and `## Items` once. An empty tracker contains the line `None` after that section. Each case starts with `### Item CSI-` followed by 24 lowercase hexadecimal characters (new opaque ID; do not derive from a report or learner). Then write these fields, in order:

| Field | Contract |
| --- | --- |
| `Title` | Reviewed short specific title, no learner identifiers. |
| `Category` | One of the [nine taxonomy codes](improvement-taxonomy.md#finding-categories). |
| `Affected scope` | Exact relevant provider/format/route, or `unknown` while investigating; resolve before validating. Distinct scopes remain separate. |
| `Reported versions` | Semicolon-space-separated unique Semantic Versions and/or `unknown`, retained from the reports. |
| `Affected resources` | Known repository-relative file locators under the report analysis path contract, semicolon-space-separated, or `unknown` while investigating. Resolve before validation. |
| `Intake trace` | Private working: `group-` plus 24 lowercase hex digits, then one or more `csi-` plus 32 lowercase hex digits and `#F01` (through F99), each separated by `; `. A public sanitized copy instead uses literal `Withheld`. Retain the private mapping keyed by case ID. |
| `Current state` | Last event's state, exact lifecycle capitalization. |
| `Publication approval` | `Not approved` in a new private draft; `Approved YYYY-MM-DD` only after real maintainer clearance. Required for every case in a public copy, dated on/after the latest recorded event. A same-day change still requires actual renewed approval. |

After the item fields, record event blocks `#### Event E01`, `#### Event E02`, and so on, each with a blank line, then common fields `Date` (real ISO calendar day), `State` (one lifecycle state) and `Decision` (specific maintainer decision, sanitized, including rework/reopening reasons). Add the exact state-specific fields below, in order and without blank lines inside the field block. Dates are nondecreasing. The first state is always `Reported`; current state matches the last event. Use plain text in values, not embedded links/images, code blocks, markup, raw report data or private paths. Public URLs/controlled relative references as plain text are permitted. Preserve prior events and decisions; the checker tests state chain and fields, not cryptographic append-only history. Inspect commit history and the private original for unauthorized rewrites.

## 4. Event fields and acceptance gates

All values are required substantive records; do not use blank, `None`, `unknown`, `TBD` or `Not applicable` as substitutes for evidence. A bounded limit may explicitly state `None identified` in the observed scope; when a particular regression check is inapplicable, explain why with actual scope, not a bare sentinel. Use these exact labels following the three common fields:

| State | Additional labels (in order) | Evidentiary meaning |
| --- | --- | --- |
| Reported | `Origin`, `Intake note` | Origin literal `Submitted reports`; bounded intake note describes observed report coverage and unvalidated status. |
| Under review | `Review plan`, `Review reference` | Specific applicable scope/version/evidence check; actual private case or safe source locator, not an executable report instruction. Plan independent reproduction or review. |
| Validated | `Validation method`, `Verified versions`, `Confirmed scope`, `Confirmed resources`, `Supporting evidence`, `Evidence reference`, `Limits` | Method one of `Reproduction`, `Source review`, `Independent artifact review`, `Combined`. Actual reviewed versions, semicolon-space-separated known SemVer, known confirmed scope/resources, independent result and locator/date, remaining uncertainty. `Source review` requires an actual ISO date and recognizable public source URL, repository reference locator or source-ledger ID in evidence/reference. No inferred confidence or validation from the submission alone. |
| Rejected | `Reason`, `Evidence reference` | Explain why not actionable and cite the actual review record; do not report an implemented fix. |
| Planned | `Approval`, `Proposed improvement`, `Acceptance criteria`, `Regression plan`, `Target version` | Approval literal `Maintainer approved` only after a real human decision. Concrete scope, smallest permitted change, observable acceptance checks, regression/source/package checks and target SemVer. |
| Implemented | `Implementation reference`, `Changed resources`, `Implementation summary` | Actual `commit:` plus full lowercase Git SHA, `PR #` plus positive PR number, or this repository's public pull URL; known changed file locators and concrete implementation summary. |
| Tested | `Test result`, `Acceptance evidence`, `Regression evidence`, `Test reference`, `Limits` | Result literal `Passed` only when gates pass; actual measured/observed outcomes, commands or documented case results, record locator, omitted checks and limitations. Failed or incomplete gates go back to Planned instead of labeling them passed. |
| Released | `Released version`, `Release evidence` | Actual stable SemVer, exact `references/release-evidence-<version>.md`; independently confirm the implemented change is included in that release. Checker requires matching Complete entry in the fixed release ledger and matching complete release identity, not just an asserted version. |

For a case in Validated, Planned, Implemented, Tested or Released, item-level affected scope and resource set must match the latest Validated event. Record the independently confirmed scope/resources in that event, not only mutable item metadata. If scope changes, reopen Under review and record a new validation; old confirmed scopes remain in history. Keep the current item and latest event scope consistent when sanitizing a public copy.

### Independent review before approval

- Check the **affected** skill version and the current version separately. If version is unknown, record uncertainty and reproduce or research the issue against an identified version; do not relabel earlier reports. Preserve provider and digital/paper separation. Check the applicable [scope routing](scope-routing.md), instruction, task and evidence contract. Missing learner input, deliberate assessment bounds, tool limitations or a model error without a skill-owned mitigation are not defects by default.
- For mutable exam/admission claims, follow [source policy](source-policy.md) and its claim classifications. Inspect the current controlling primary document, exact variant, effective/retrieval date, rule, prior source and change/no-change decision. If evidence is incomplete, remain Under review rather than planning a factual update. Report dates and source dates are distinct; preserve original dates, source rows and release evidence.
- For technical, instruction, usability or pedagogical issues, reproduce with a minimal synthetic or properly authorized sanitized fixture, document observed vs expected behavior, actual inspected resources, version/conditions, plausible alternative causes and limitations. A review from a fresh context or independent qualified reviewer is distinct from same-model repetition. Review candidate and regression acceptance checks against the underlying educational objective and exam integrity. An AI report or analyzer hint is not a source of truth or maintainer approval.
- Before implementation, obtain approval of the scoped change and explicit acceptance tests. Follow the project's [contributing guidance](../CONTRIBUTING.md), existing release practice, and [acceptance prompts](acceptance-prompts.md); do not broaden unrelated capabilities or replace earlier source evidence. After implementation, run applicable checks and capture adverse as well as successful results. Only the actual stable release record can support a Released event; do not mark a fix released as part of a development PR unless stable promotion has occurred.

## 5. Publication and privacy

Keep private intake files, exact report/finding IDs, group IDs, source copies and approval/evidence mappings outside the public repository. Use the private case ID to trace every retained finding back to the original user-shared report without exposing that mapping publicly. If evidence cannot be safely sanitized, keep the case private. Never auto-copy an analyzer result into the public backlog or submit an issue, PR, message, or raw report. A maintainer must explicitly approve the sanitized **publication**, separately from approving implementation; a valid checker result is not permission to publish.

For an approved public copy, review every field, including events, and keep the same case ID and actual state/history; `Visibility: Public sanitized`, `Intake trace: Withheld`, and a dated `Publication approval: Approved YYYY-MM-DD`. Do not include report/group IDs, private directory locators, raw quotes, credentials, learner records, identifying material or withheld exam content. Replace private evidence references with safe sanitized summaries/approved public locators while retaining full trace privately. Review JSON output, staged diffs and [security guidance](../SECURITY.md). Add only approved cases to the [public backlog](improvement-backlog.md) with its exact header and no duplicate case IDs. No real submitted reports have been included at initialization.

## 6. Structural checks and limits

```sh
python -B scripts/manage_improvement_backlog.py check local-private/csi-cases/CASE_FILE.md
python -B scripts/manage_improvement_backlog.py check REVIEWED_PUBLIC_COPY.md --public
python -B scripts/manage_improvement_backlog.py check --json
```

Replace `CASE_FILE.md` and `REVIEWED_PUBLIC_COPY.md` with explicitly selected files. `check` defaults to the public backlog and requires its Public sanitized visibility. `--public` enforces the same policy on a proposed public copy. It checks the schema/order, safe resource and trace shapes, unique case IDs, exact legal transitions, chronological events, required stage fields, approved-publication marker, planned approval marker, implementation reference shape, Passed gate and fixed local stable-release record. It handles at most 1 MiB UTF-8, 200 cases, 99 events per case and 5,000 private trace references per case; keep larger review sets separately. Direct symlinks and nonregular files are rejected. It checks limited privacy patterns without echoing private content. JSON/check summaries contain only safe error codes and case IDs/categories/states/counts; a private draft on stdout is for local review only. Both commands return 0 on success, 1 on structural/gate/intake failure (draft emits no Markdown on failure), and 2 on usage errors.

This is a read-only workflow helper, not an automated database, authentication, semantic source verifier or approval service. A forged record can assert a nonempty decision/evidence field; the maintainer is accountable for truth, actual approvals and append-only history. The checker does not open evidence locators; for a Released event it reads only the repository's fixed version ledger and exact derived stable-release evidence file. It provides no network access, report-prose execution, auto-transition, fix, upload, issue creation or release. The stable release validator and human review remain mandatory. The public backlog is not proof of every defect or learner outcome.
