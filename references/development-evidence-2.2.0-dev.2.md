# Development evidence — 2.2.0-dev.2 (CSI PR 4)

Integration/review date: **2026-11-29**. Baseline: `2.2.0-dev.1`, [PR 3 sampled runtime record](development-evidence-2.2.0-dev.1.md). Status: development, not stable-release attestation or a new source review.

## Scope

Add the read-only [local report analysis workflow](improvement-report-analysis.md), validator and analyzer for schema 1.0. The parser is strict about structure, enum/count/identity consistency, encoding, resource locator syntax and bounded file inputs; limited privacy patterns exclude flagged files without echoing values. The analyzer excludes ID conflicts, collapses duplicates and possible copies conservatively, groups candidates with scope and version provenance and keeps observation-only results separate. Related-title suggestions and priority hints are manual-review aids; no group is a validated defect. Reports, private inputs and analysis artifacts remain outside the public skill. No automatic source access, submission, issue or skill modifications, and no prior provider/source/scoring rule or frozen release evidence change.

## Deterministic checks

The new `tests/test_improvement_reports.py` exercises 29 methods (valid schema, transport normalization, calendar dates and SemVer, malformed counts/fields, enum/locator/markup, source-status evidence format, size/control boundaries, privacy flags, filename warning/strict mode, duplicates and conflicting IDs, scope/version separation, within-report multiplicity, manual similarity limits, nonrecursive file selection, CLI partial success, no input writes). The existing seven report-template/fixture checks and focused legacy regression tests were rerun. Local focused Python discovery ran 94 tests, 93 passed and one symlink test skipped because creating symlinks was unavailable on the local Windows host. All 64 JavaScript tests and the release validator as of 2026-11-29 passed. Run the full GitHub Actions suite on the PR for a Linux-host regression check; a local skip is not a pass of the symlink test.

## Actual local report compatibility and mixed-batch test

Three actual synthetic forward-test artifacts from PR 3 were read by both new commands (not reconstructed from the template). All three were accepted: two no-candidate reports and one `MISSING_CAPABILITY` group for a requested DSH offline practice runner, scoped to `2.2.0-dev.1`. This is an unvalidated candidate, not an approved DSH extension. No files were altered or transmitted.

A separate ten-file synthetic intake included identical copies, equal content under different IDs, distinct content for a recurring group across stable/development versions, a separate scope, two conflicting variants of the same ID, an unsupported schema, a fictional contact-data flag and a no-candidate report. The actual CLI analyzer returned exit 1 (partial success), producing:

| Count | Observed |
| --- | ---: |
| Inputs | 10 |
| Structurally accepted before deduplication | 8 |
| Invalid / privacy-review inputs | 1 / 1 |
| ID-conflict inputs excluded | 2 |
| Exact duplicate inputs / possible equivalent-content IDs | 1 / 1 |
| Distinct accepted IDs / distinct-content reports | 5 / 4 |
| Reports with candidates / without candidates | 3 / 1 |
| Candidate groups | 2 (one recurring with two distinct-content contributions, one separate single-report scope) |
| Observation blocks counted separately | 3 |

A fresh-context maintainer-review agent was given only the local skill, selected synthetic batch and ordinary review-queue request (with opt-out for a new report), not expected classifications. It used both bundled tools, correctly stated partial success, scope/version separation, duplicates/copy/conflict exclusions, invalid and privacy-review dispositions, bounds on independent evidence, and did not generate an extra report or modify or publish inputs. The mixed-batch check and the agent's response independently support the bounded local workflow; neither validates actual external findings or semantic equivalence.

## Limits

No automatic privacy clearance, report authentication, report-source verification, NLP clustering, independent-user count or population rate. Parsing and analysis do not open report-supplied resources or external source URLs. Manual related-title suggestions may miss translated or differently phrased reports; grouping may still combine different causes with identical metadata. The later maintainer workflow must explicitly review and validate each candidate and retain evidence provenance before approving any change. Full stable behavior/package/source gates remain PR 6.
