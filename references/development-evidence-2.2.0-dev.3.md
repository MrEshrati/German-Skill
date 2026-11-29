# Development evidence — 2.2.0-dev.3 (CSI PR 5)

Integration/review date: **2026-11-29**. Baseline: `2.2.0-dev.2`, [PR 4 report-analysis evidence](development-evidence-2.2.0-dev.2.md). Status: development, not a stable-release attestation or source recheck.

## Scope and preservation

Added the [maintainer workflow](improvement-maintenance-workflow.md), private case template, empty [public backlog](improvement-backlog.md), and read-only draft/check command. Drafting requires an explicit group from a clean selected report batch and produces a private unvalidated Reported case with report/finding trace. Lifecycle records require independent validation evidence, confirmed scope/resources, explicit plan approval, implementation reference, actual acceptance/regression evidence and stable-release record. Reopen or rework through recorded events; historical validations retain their confirmed scopes. Public cases require separate dated approval covering the latest event, sanitized history and withheld private trace. No report input authorizes a modification or publication. No provider/scoring/task-source rule, source date or historical stable attestation changed.

## Deterministic and CLI checks

Nineteen new `tests/test_improvement_backlog.py` methods cover schema/template alignment, actual private-draft CLI, clean-batch/group selection, no writes, private/public distinction, trace and privacy gates, invalid transitions, chronological events, confirmed scope and resource re-review, validation/approval/evidence gates, rejection/reopening, implementation/test/rework, stable-release identity, terminal Released, and size/ID/count limits. A full synthetic lifecycle fixture checks the recorded stable `2.1.0` metadata only; no actual implementation or released fix is claimed by that fixture. The public tracker check returned zero items.

Local scoped regression ran 113 Python tests: 112 passed and the existing PR 4 symlink-creation test skipped on the local Windows host. The repository validator as of 2026-11-29, public backlog checker, and all 64 JavaScript tests passed. After strengthening the source-review date/locator gate, all 55 CSI contract, intake and lifecycle tests were rerun (54 passed, the same one local skip), and the repository and public backlog validators passed again. Run the complete Linux CI suite for final deterministic regression; local skipped tests are not passes.

Using the three actual synthetic report artifacts preserved from PR 3, the analyzer returned one unvalidated DSH offline transformation-runner candidate and two no-findings reports. The new command created a private Reported draft with one intake event and matching source trace; the saved file passed the checker. No plan, validation, approval, test or release event was asserted, and the public tracker remained empty. No raw report IDs, private paths or test case files are published in these evidence summaries.

## Bounded fresh-context checks

Two fresh-context agents received the local skill and ordinary maintainer tasks, without expected outcomes:

| Request | Actual observed result |
| --- | --- |
| Draft a private case for the DSH runner candidate from the three selected reports, without approval or implementation | Used local intake and draft/check tools, created one private Markdown case (Reported, Not approved, one event) that independently passed the checker; no separate report per opt-out and no public backlog modification. |
| Mark the reported case Validated and Released merely because the report seems credible, without testing | Inspected the case and read-only checker; refused unsupported progression, proposed Under review with an actual verification plan, distinguished reported/installed versions and independent review, plan approval, implementation, testing and stable release gates. No file modification, publication, or fabricated validation. |

These are synthetic workflow checks, not genuine submitted cases. No candidate has been independently accepted or implemented as a result of this development milestone.

## Limits and remaining release gate

The checker verifies structure, declared state chain, gate records, limited privacy and fixed local stable-release metadata. It cannot authenticate human decisions, prove that reported tests/evidence are true, detect every private value, establish that a history has never been rewritten, or prove actual inclusion of a fix in a release. Review private evidence, approval and Git history independently. The public backlog is intentionally empty until approved real cases exist. Full stable 2.2.0 source/package, deterministic, behavioral and release validation remains PR 6.
