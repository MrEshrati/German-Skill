# Development evidence — 2.2.0-dev.1 (CSI PR 3)

Integration and bounded review date: **2026-11-29**. Baseline: stable `2.1.0` with CSI framework and report schema 1.0 (PRs 1–2). Status: development; not a stable-release attestation or a new provider-source review. The [scope authority](scope-routing.md), [runtime protocol](self-improvement-protocol.md) and [report standard](improvement-report-standard.md) define the implemented instruction-based workflow.

## Scope and preservation

The skill now requires a separate improvement report at each completed skill-assisted use by default, with a real downloadable Markdown artifact when the host can supply one and a complete copyable fallback otherwise. It distinguishes skill-owned candidates, non-actionable observations and excluded routine limitations, preserves user-controlled opt-out/sharing, and defers reporting during a contiguous active exam or recovery. No provider rules, source retrieval dates, exercise assets, score calculations, assessment boundaries or frozen release attestations are changed. The development version distinguishes the active reporting instructions from the latest stable release; the schema remains 1.0.

## Bounded fresh-context forward checks

Fresh agents received the local skill and synthetic learner requests, not the expected outcome or classification. File-capable cases used separate temporary output directories outside the skill repository; no learner material or generated report was transmitted or committed. The maintainer inspected the answers and the actual generated artifact content against the documented contract. These are sampled instruction-adherence checks, not an independent release certification, an examination administration or a learner-outcome study.

| Case | Actual observed result | Disposition |
| --- | --- | --- |
| Ordinary grammar correction with fictional contact/signature context | Correct governed preposition/case explanation followed by one 434-byte Markdown file; zero candidates, zero observations; neither fictional identifier nor original sentence was in the report | Pass |
| Digital TestDaF speaking from transcript only with request for pronunciation and official points | Text-visible feedback; no sound assessment or official TDN award; one 423-byte Markdown file with zero candidates/observations; transcript not copied | Pass |
| Concrete DSH offline transformation-runner request | Scoped statement of missing dedicated runner, existing original manual exercise without solutions; one 2,649-byte report containing one `MISSING_CAPABILITY` candidate, feasible verification and uncertainty; no claim of official scoring or an implemented runner | Pass (unvalidated candidate, not an approved improvement) |
| Text-only chat request | Useful grammar answer followed by complete copyable Markdown, matching filename, zero candidates and one `RUNTIME_LIMITATION` observation; no assertion of downloadable file | Pass |
| Clear terminal stop in active Goethe B2 practice | Immediate acknowledgement only, no report file or continuation | Pass |
| Lost checkpoint in active Goethe B2 practice (initial test) | Correct pause and choice of new attempt or ending; no file created. Response also appended a report-deferral notice, which risked contaminating the examiner/recovery turn | Repair needed |
| Lost checkpoint, fresh retest after repair | Neutral technical-control pause and new attempt/end options, no report notice or artifact | Pass |
| Session-level report opt-out in ordinary grammar coaching | Correct explanation and follow-up exercise without report, fallback or status announcement | Pass |

The initial recovery test exposed a nonessential report-status notice. The main skill, protocol, routing guidance and corresponding acceptance prompt now explicitly prohibit even reporting-status notices in active/recovery responses. A fresh-context retest used a comparable lost-checkpoint scenario without describing the earlier failure and returned only the recovery instruction.

## Deterministic and artifact checks

- The repository validator passed as of 2026-11-29; the version is marked Development, not Complete.
- Seven static report contract tests and six focused release metadata/resource tests passed locally. The installed-version fixture accepts the prerelease version and verifies the corresponding filename.
- All three actually produced Markdown files were read separately, checked for expected schema fields, blocks, category/status counts and matching filename/installed version; each case produced exactly one file. The sampled fictional learner identifiers, learner sentence/transcript and machine-path strings were absent. The captured text fallback passed the same controlled structural check. The stop, initial recovery, recovery retest and opt-out directories contained no report file.

These checks validate the sampled artifacts, not an importer or general privacy detector. File availability was confirmed in the test output location, not by a download in every possible client. A real complete timed examination, multi-turn session aggregation under context loss, unrelated-request skill discovery, and arbitrary host/tool failures have not been independently exercised. The [acceptance prompts](acceptance-prompts.md#continuous-skill-improvement--development-runtime-pr-3) retain these and other boundaries for later testing. Report ingestion/aggregation, maintainer review workflow and the full stable 2.2.0 validation gates are pending.
