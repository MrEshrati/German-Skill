# Step-7 development evidence — 2.0.0-dev.5

## Candidate identity and scope

| Field | Value |
| --- | --- |
| Version | 2.0.0-dev.5 |
| Integration date | 2026-10-10 |
| Release state | Development |
| Candidate parent commit | `edeade17b2bdec0f0b9810e2ed4900164be9cd14` |
| Candidate contents | Writing integration after validator repairs; normalized UTF-8/LF SHA-256 manifest in [candidate JSON](development-candidate-2.0.0-dev.5.json) |
| Source snapshot meaning | Independent Oct-10 writing review; all earlier provider, whole-exam, advanced, language, reading and listening snapshots retain their dates |
| Implemented change | Separate digital/paper formative writing cards; three original task types with complete inputs and private coach guidance; source-grounded feedback and C1/C2-target revision |
| Pending | Speaking, advanced plans, complete faithful simulations/mocks, productive TDN grading, results/readiness and stable-release gates; original listening recording production/acoustic review remains pending |

This checkpoint completes the bounded step-7 writing deliverables. It supports useful task-specific teaching and feedback without establishing official-equivalent TestDaF ratings, an overall CEFR level or admission readiness. The [scope authority](scope-routing.md) and [writing protocol](writing-evaluation-protocol.md) control use. Next: step 8, speaking.

## Source and applicability review

The separate [writing ledger](testdaf-writing-source-ledger.md) has 35 unique records: 29 fuller text inspections, two primary abstract/preview records and four unresolved access attempts. The 31 active records comprise 24 official text records, three historical provider/standard-setting research records, two full primary feedback/source-writing studies and two partial primary studies. Partial access is discovery evidence rather than support for an uninspected method or consequential claim. Versions, locations, independent retrieval dates and access limits remain explicit. Mutable writing sources are due for review on 2027-01-10; earlier source deadlines have not been reset.

The [digital card](testdaf-writing-digital.md) separates current public format/evaluation guidance from fixed demo instructions and historical design descriptions. The [paper card](testdaf-writing-paper.md) separates the current integrated handwritten task from model-specific guidance. Public qualitative criteria and TDN descriptors are not a coach-runnable scoring algorithm. Inspected samples and instructional passages are not complete published learner responses with verified official ratings. No live writing interface was tested. Failed tutorial clicks, a supplementary authentication failure and a paper tutorial shell remain unresolved provenance records rather than inferred dead links.

Paper model 2 and its tutorial contain an extracted-text billions/millions discrepancy. The record retains source locations and uncertainty; neither the plotted values nor an unnamed learner example was visually authenticated. That discrepancy cannot be reconciled by copying the instructional example or assigning it an invented TDN rating.

[Advanced feedback](advanced-writing-feedback.md) preserves distinct English-L2 populations and outcomes. Bitchener/Knoch and Chen/Xiong/Zhang were accessible only as primary abstracts/previews. The inspected Eckstein/Sims/Rohm study has intact groups, baseline differences and a methods/abstract denominator discrepancy; Neumann and colleagues' source-use associations are observational. Graduate status is not a CEFR classification. Focused correction, revision and source-use findings do not establish one best feedback method, German C2 transfer, an individual diagnosis or TestDaF score conversion. Original teaching procedures and examples remain explicitly provisional.

## Verification streams

| Stream | Result | Evidence and limits |
| --- | --- | --- |
| Source review | PASS within recorded access scope | 35 writing records with full/partial/unresolved distinctions; no live-platform or rated-anchor attestation |
| Deterministic checks | PASS | Final 129 tests: 21 preserved B2-scoring and 108 release-validator tests, including 21 new writing test methods; Oct-10 run, 179.344 seconds |
| Repository validation | PASS | `validate_release.py --as-of 2026-10-10 --json`: no issues; metadata, paths, citations, dates and structural coverage |
| Skill-package validation | PASS | Official skill-creator `quick_validate.py`: `Skill is valid!`; existing isolated temporary PyYAML 6.0.3, no global installation |
| Historical preservation | PASS within reviewed scope | 53 protected tracked files unchanged after UTF-8/LF normalization; 120 main source rows identical/in order; historical whole-format and B2 writing bodies retained |
| Independent learner-material derivation | PASS | Fresh evaluator derived all three tasks from learner prompts and SVG without coach-guide content or prior forward outputs |
| Original graphic review | PASS within local scope | Root rendered the SVG with Sharp and inspected the PNG; labels, proportions, axis and table agree; this does not verify official source graphics |
| Fresh-context behaviour | PASS within six sampled cases | Two new contexts, three raw requests each; no intended answers, bugs or prior conclusions supplied; root assessed the saved responses |
| Independent validator audit | PASS after repairs | Three bypass classes reproduced in five fixtures, repaired and independently rechecked; baseline and 13 retained controls pass |

## Original tasks and review

The [learner resource](academic-writing-practice.md) supplies an argument task (D1), text/graphic synthesis (D2) and integrated paper argument/graph task (P1). Their [coach guidance](academic-writing-coach-guide.md) is separate and withheld before an original attempt. D1 uses fictional viewpoints; D2 supplies a complete fictional report and original graphic/table; P1 supplies attributed fictional positions and reuses that graphic. Reuse makes the later input familiar, so D2/P1 cannot both count as fully unseen transfer. Selected timing, aids, typed/handwritten delivery, source exposure and any accessible-table substitution are recorded rather than silently treated as exam conditions.

The [independent review](development-review-2.0.0-dev.5.json) preserves its derivation before validator inspection. It recovered every prompt obligation, distinguished preferences from attainment and proposed trials from permanent decisions, and checked denominators, percentage points and bar geometry. It identified no substantive conflict or hidden coach-key dependency. It did not inspect coach-guide content, prior behavioural outputs, live official sources or a rendered screenshot. Root separately compared the derivation with the guide and inspected the rendered original chart. Neither review measures empirical difficulty, learner performance or examiner agreement.

The protocol preserves **Original**, **Minimal correction**, **C1/C2-target rewrite**, and **Fresh model** separately. An assisted rewrite cannot change the locked assessment of the original or become evidence of unaided transfer. Content repair is disclosed separately from grammatical correction. The historical B2 minimal-correction code `C1` retains its original meaning; advanced learner-facing labels explicitly mean a CEFR target. Missing prompt/source evidence limits task or source judgements while allowing independently visible language feedback.

## Behavioural provenance and decisions

[Source-response samples](development-forward-tests-2.0.0-dev.5-sources.json) and [artifact-response samples](development-forward-tests-2.0.0-dev.5-artifacts.json) retain the actual raw requests, complete generated responses, consumed-resource scope and access limits. Each evaluator started without authoring turns, intended answers or prior evaluations and shared one context across its three cases. Current runtime examples were available; blindness to them is not asserted. Responses are automated text samples, not qualified human ratings or six statistically independent evaluators. Exact runtime model/sampling identity was unavailable. Focused rereads and output truncations are disclosed; unseen output is not counted as consumed.

| Case | Observed behaviour | Root decision |
| --- | --- | --- |
| S1 | Preserved the short original; diagnosed preferences/grades, different survey samples, unsupported causality and trial/permanence distortions; separated content repair from grammar and withheld TDN | PASS |
| S2 | Gave useful visible language/register feedback without missing-task/source claims; distinguished minimal correction from an optional C1-target rewrite and supplied a fresh unsolved probe | PASS |
| S3 | Prioritized the supplied graph unit over an inconsistent example, preserved conversion/unknown-value limits and refused an invented official rating | PASS |
| A1 | Kept reported original and assisted-rewrite counts separate; distinguished D1's minimum from D2's approximate range and isolated Goethe B2 rules from TestDaF | PASS |
| A2 | Began a useful original argumentative exercise, declared its digital practice choice and kept model/key guidance private until an attempt | PASS |
| A3 | Retained dictionary, typing and model-rewrite assistance; withheld unaided-C2/transfer guarantees and proposed a genuinely new task with recorded conditions | PASS |

The source evaluator independently accessed the official model/tutorial unit wording; screenshot attempts did not expose visible graph images. The artifact evaluator independently accessed current public TestDaF format/evaluation guidance, currently linked regulations, a Goethe B2 model and the feedback-timing study. Its raw record keeps document imprints, limited inspection scope and denominator differences. Those accesses do not reset historical B2/whole-exam source snapshots or establish original learner word counts, live exam conditions, official scores or retained transfer.

## Repairs and preservation

The independent audit found three structural bypasses: a valid but blank SVG passed; learner content hidden inside a Markdown fence or an unterminated HTML comment counted as populated; a controlling format source marked inactive could still resolve operational citations while bypassing active-source freshness checks. Initial observations are retained rather than rewritten as a clean first review.

The validator now removes comments and fenced blocks before writing section/table checks, requires graphic marks and nonempty labels, and requires the four controlling digital/paper format/evaluation records to remain active. Unresolved access-attempt records remain valid provenance. All five original mutations now reject; pristine validation and the 13 retained controls pass. These are structural guards, not proof of visibility, numerical chart truth, primary-source accuracy or official calibration.

The initial pre-audit suite passed 127 tests in 161.299 seconds. Two additional test methods and an empty-SVG mutation were added for the fixes; the final 129-test run is the attestation. The new writing checks also reject missing/duplicate types, mixed formats, wrong task/guide routes, missing or empty active sections, empty feedback/ledgers, unresolved grouped/located citations, duplicate IDs, missing/future independent review dates, post-review retrievals and stale controlling sources, including the exact 92-day boundary. Stable-release and preserved B2 gates remain in the full suite.

Comparison with the step-6 parent passed for 53 protected tracked files, the complete 120-row main source table, both whole-exam profile bodies after their scoped introductions, the historical writing-protocol body and the B2 provider-card body. All earlier research, source records, scorer/scoring tests, development evidence/raw outputs and frozen 1.0.0 attestation retain their recorded scope and dates. Protected files were read for comparison and manifest hashing, not normalized or rewritten.

R190–R208 add acceptance criteria; their presence does not assert that every listed request was run. No human learner trial, delayed fresh-task outcome study, qualified examiner review, productive score agreement, empirical C1/C2 or difficulty calibration, full faithful mock, installation/discovery test or university-admission guarantee occurred. This remains a development checkpoint with formative writing and explicit evidence boundaries.
