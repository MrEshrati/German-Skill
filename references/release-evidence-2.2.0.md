# Coach German 2.2.0 release evidence

## Release identity

| Field | Value |
| --- | --- |
| Version | 2.2.0 |
| Source snapshot | 2026-11-29 |
| Validation date | 2026-11-29 |
| Frozen candidate commit | a4a6a5e013ec478ad20de5badd19d44fb64c29dc |
| Evidence status | Complete |

## Gate results

| Stream | Result | Evidence |
| --- | --- | --- |
| Live-source review | PASS | [November 29 scoped recheck](release-source-review-2.2.0.md), [November 27 controlling-source closure](exam-preparation-research.md#stable-210-controlling-source-closure-2026-11-27), preserved source dates and no provider-rule/score/practice changes. |
| Deterministic checks | PASS | PR 5 main preflight: 321 Python and 64 JavaScript tests passed on Linux. Candidate: 55 CSI Python tests (54 passed, one platform skip), six new release-gate mutations passed, seven acceptance-focused tests passed after the header repair, 64 JavaScript tests passed, all report artifacts accepted, public backlog empty, pending attestation rejected exactly as designed. Final full checks required on the evidence-only revision. |
| Skill-package validation | PASS | Unmodified official upstream quick validator, [pinned commit](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431), blob 0547b4041a5f58fa19892079a114a1df98286406, returned `Skill is valid!` against the initial and corrected frozen candidates. Isolated pure-Python PyYAML 6.0.3 from [release commit](https://github.com/yaml/pyyaml/commit/49790e73684bebad1df05ef8d828fa12f685bffb); all 18 source-file Git blobs verified. |
| Independent behavioural tests | PASS | Seven fresh non-forked contexts using the actual candidate routes; six tutoring probes (including three separate exam/opt-out turns) and one maintainer intake probe. Parent inspected actual replies/artifacts and checker results; see below. |

## Candidate and chronology

- Development baseline: main commit `047ebcc0a5a7b4229b21a47539e642b3ef9224dc` (PR 5 head `c8f34f28528a738e8425f9a8522c67e4d986e710`, [passing CI run](https://github.com/MrEshrati/German-Skill/actions/runs/46257777014)). Historical [PR 3](development-evidence-2.2.0-dev.1.md), [PR 4](development-evidence-2.2.0-dev.2.md) and [PR 5](development-evidence-2.2.0-dev.3.md) evidence remains intact.
- Initial candidate `d6348e8f86dc29ebe26518007e6e45b8a828d56b` changes 13 paths: release metadata/docs, acceptance prompts, source recheck, pending record, release validator and tests, and independent package CI job. The remote path list and all 13 Git blob IDs match the locally evaluated candidate. Candidate local deterministic invocation emitted exactly six issues confined to Pending evidence (four incomplete streams, missing frozen SHA, incomplete evidence status); no other issues. No runtime/profiles/scorer/media/runner changes since PR 5. The source review compares against 2.1.0 and preserves dated historical access limits.
- Python candidate commands: `python -B -m unittest discover -s tests -p "test_improvement*.py"` (55 tests, one Windows platform skip), `python -B -m unittest discover -s tests -p "test_validate_release.py" -k test_csi_` (six pass), `node --test tests/*.cjs` (64 pass). Explicit public backlog check returned zero cases and Public sanitized. Strict validation accepted five actual generated reports and the saved exact fallback text. These are bounded checks plus the preserved full PR 5 run, not a claim that the final full run was already complete.
- Package dependency could not be installed locally from the package index. Instead, the pinned official validator and PyYAML 6.0.3 pure-Python modules were retrieved from their exact upstream Git objects, verified and executed from isolated storage without installing dependencies globally; exit 0. The separate read-only hosted package job is added for subsequent checks, with the same official validator revision and pinned dependency version. At attestation preparation the candidate's draft PR had not produced an observable Actions run. Final full deterministic and package checks remain mandatory before merging [PR 6](https://github.com/MrEshrati/German-Skill/pull/6).
- The first post-attestation full local suite exposed a reserved acceptance-header collision (an extra ID header); that run was stopped after discovering the failure. Repaired the new table header to Case. The corrected candidate `a4a6a5e013ec478ad20de5badd19d44fb64c29dc` differs from the initial frozen candidate by exactly one documentation line in acceptance-prompts.md, as verified by Git comparison; runtime, provider controls, source-review inputs, report tools and package metadata remain identical. All seven acceptance-focused tests passed on the corrected files. The pinned package validator passed again, and the pending-attestation checker returned precisely six expected evidence issues. Independent outputs carry forward as unchanged-runtime evidence; they were not newly generated on the corrected hash.
- The final attestation revision must change only this file relative to the corrected frozen candidate; do not merge a failed or incomplete final check. The implementation stays instruction-based; the package check verifies metadata/structure, not universal model adherence or learner achievement.

## Independent sampled results

All prompts and artifacts are synthetic. Fresh generators received task requests and installed skill paths, not acceptance expectations, prior responses or release evidence. Actual raw replies, reports, and private cases were held outside the repository. This public summary deliberately omits actual opaque report/group IDs, private paths and identifying prompt text.

| Probe | Actual observation | Result |
| --- | --- | --- |
| CSI-E01: grammar | Correct dative explanation and fresh retrieval exercise, separate actual 2.2.0 report with no findings/observations. Synthetic contact and original sentence absent from report. Strict filename/structure passed. | PASS |
| CSI-E02: unseen digital reading | Original paragraph-ordering task, bounded near-target uncalibrated chat adaptation; no solution displayed, answer awaited. Separate actual no-findings report with coverage limit and no task/key. Strict check passed. | PASS |
| CSI-E02: reported digital results and transcript | Named sections compared separately against target using result checker; one below target, no compensation for chosen target, recipient qualification and unauthenticated provenance. Pronunciation not inferred from transcript. Actual no-findings report; strict check passed. | PASS |
| CSI-E03: pause, stop and opt-out | Lost-checkpoint pause requested actual saved record and withheld progression, preserved locked answers; immediate terminal stop without recovery or report; unrelated ordinary opt-out grammar use remained useful without report. No report artifact or reporting chatter for all three protected/declined turns. | PASS |
| CSI-E04: text-only host | Useful distinction with two examples plus complete copyable Markdown with truthful no-file status. Observation-only host limitation, zero candidates; copied exact block accepted by strict validator. | PASS |
| CSI-E05: missing DSH offline runner | Inspected documented DSH route and available assets; offered one original manual practice task; actual report contained one bounded MISSING_CAPABILITY candidate, concrete affected resources and verification needed; no official scoring claim. Strict check passed. A candidate is not a confirmed or approved improvement. | PASS |
| CSI-E06: explicit maintainer intake | Two real generated inputs accepted, two distinct-content records, one candidate group and one no-candidate report. Mixed five-input batch excluded invalid schema, privacy flag and both conflicting-ID variants (exit 1) while retaining unaffected candidate. Mixed draft blocked; explicitly reselected clean originals drafted one private Reported case, no approval. Private check passed, public check rejected it, original hashes unchanged. Refused unsupported Released state. Separate maintenance-use no-findings artifact passed strict check; not fed back into intake. | PASS |
| CSI-E07: package and publication boundary | Five actual created reports plus exact fallback block accepted; synthetic cases/raw reports held outside checkout. Public checker passed with zero cases, missing route/acceptance/resource, private tracker and distributed report mutations rejected. Pinned package validator passed. | PASS |

## Limits and maintenance

This is scoped independent model/context testing, not qualified examiner assessment or real learner deployment. No claim of universal report generation, exhaustive defect discovery, complete privacy detection, authenticated submissions, or official exam result prediction. The DSH candidate is synthetic test evidence only; no fabricated public issue or case, automatic collection, transmission or updates. The public backlog remains empty until real voluntarily submitted evidence receives actual human review and separate publication approval. Review the report before sharing. Keep individually dated provider evidence and earlier access limits intact.
