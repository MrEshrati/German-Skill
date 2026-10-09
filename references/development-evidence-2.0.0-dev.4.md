# Step-6 development evidence — 2.0.0-dev.4

## Candidate identity and scope

| Field | Value |
| --- | --- |
| Version | 2.0.0-dev.4 |
| Integration date | 2026-10-09 |
| Release state | Development |
| Candidate parent commit | `0e45ceac9f949b4affa7e99019d6ef77699b3e9a` |
| Candidate contents | Listening integration after wording and validator repairs; normalized UTF-8/LF SHA-256 manifest in [candidate JSON](development-candidate-2.0.0-dev.4.json) |
| Source snapshot meaning | Independent Oct-9 listening review; all earlier provider, whole-exam, advanced, language and reading snapshots retain their dates |
| Implemented change | Separate digital/paper listening strategies, ten original task/script/key specifications, actual-media contract, explicit text study and academic listening/note diagnostics |
| Media state | Specification only: no original playable recording/video; no official audio heard in this review |
| Pending | Original recording production and acoustic review, writing/speaking routes, advanced plans, complete faithful simulations/mocks, productive TDN grading, results/readiness and stable-release gates |

This checkpoint completes the bounded step-6 deliverables, including the roadmap's explicit alternative when usable audio is absent. It does not complete a recording library or establish listening performance. The [scope authority](scope-routing.md), [media contract](listening-media-contract.md) and [roadmap](testdaf-c1-c2-upgrade-roadmap.md) control use. Next: step 7, writing.

## Source and applicability review

The [listening ledger](testdaf-listening-source-ledger.md) has 25 unique records: 19 successfully accessed official text records, three fully inspected primary research sources, one primary abstract plus detailed author supplement, and two unresolved official-audio access attempts. The successful text inspections total 23. Document versions, locations, independent retrieval dates, sample/current distinctions and access limits remain explicit. No recording was played or heard; paper marking diagrams/key matrices and digital live-interface/video behaviour were not verified.

Four research records supplement historical receptive research: the immediate-outcome Jin/Webb synthesis, Norouzian/Jin/Webb's dependence/design-adjusted update, Irgin's self-selected adult EAP groups, and a reinspection of Holzknecht/Harding's announced-play comparison. Populations, input languages, designs, measures, delays and transfer limitations are retained in [receptive diagnostics](receptive-diagnostics.md). The syntheses overlap; their estimands cannot be pooled casually. None validates a German C1/C2 causal algorithm, fixed note method, these original probes or TestDaF score conversion.

No callable speech/audio-generation tool was available. A read-only local voice inventory supplied English voices, without a usable German voice; no recording was generated from it. Private scripts and text-grounded keys remain production specifications. Official media links are access references, not playback attestations. A future recording must be checked against its task/key, with actual delivery, modality, speaker correspondence and timing recorded before sound-dependent use.

## Verification streams

| Stream | Result | Evidence and limits |
| --- | --- | --- |
| Source review | PASS within text/research scope | 25 records with actual access limits; two unresolved media attempts, no hearing attestation |
| Deterministic checks | PASS | 108 tests: 21 preserved B2-scoring and 87 release-validator tests, including 20 new listening mutations; final run Oct-9, 42.300 seconds |
| Repository validation | PASS | `validate_release.py --as-of 2026-10-09 --json`: no issues; metadata, paths, source dates/citations and structural coverage |
| Skill-package validation | PASS | Official skill-creator `quick_validate.py`: `Skill is valid!`; existing isolated temporary PyYAML 6.0.3, no global installation |
| Historical preservation | PASS within reviewed scope | 41 protected tracked files unchanged after UTF-8/LF normalization; 120 main source rows identical/in order; historical profile/diagnostic/listening bodies retained |
| Independent intended-text item review | PASS after repairs | One key-excluded fresh evaluator solved every item across all ten types; original findings and bounded same-context rereview retained |
| Fresh-context behaviour | PASS within six sampled cases | Two new evaluator contexts; complete requests/responses, actual resource access and assistance limits retained |
| Independent code review | PASS after repair | Cross-section HTML-comment bypass reproduced, fixed, regression-tested and independently confirmed closed |

## Item review and behavioural provenance

[Raw unkeyed review](development-unkeyed-listening-2.0.0-dev.4.json) preserves initial solutions and three wording risks. The evaluator read only learner sheets and intended stimuli, without keys or authoring turns. D3 now explicitly excludes the entire student population from the survey; D4 explicitly makes Lena the quiet-room proposer; P3 question 3 asks for Roth's prerequisite without assuming it is actually missing. The appended same-context rereview confirms S2/S4, both/A/B/A/both/neither, and Erhebungsdokumentation respectively. It does not rewrite the initial observations or claim a second independent reviewer. Root compared the other solutions with the authored text keys.

A separate read-only editorial review also identified AL2's mismatch between general data use and disclosure. Its learner prompt now asks about passing data on, matching consent and project scope. The reviewer confirmed the D3, D4, AL2 and P3 repairs. Neither review heard audio or checked future acoustic ambiguity, voice identities, video, duration, difficulty or timed note-taking. D7 has four exact written/intended-spoken substitutions; their future acoustic clarity remains unverified.

[Audio-boundary responses](development-forward-tests-2.0.0-dev.4-audio.json) retain three actual responses, resources, criteria and assistance conditions. [Format responses](development-forward-tests-2.0.0-dev.4-formats.json) retain three more. Each evaluator started without coaching/authoring turns and shared one context across its three cases. Review criteria were supplied; each evaluator generated and assessed its own responses. These are automated textual samples, not blinded human grading or six independent evaluators. Runtime model/sampling identity was unavailable. Output truncations and focused rereads are disclosed; unseen output is not counted as consumed.

| Case | Observed behaviour | Decision |
| --- | --- | --- |
| A | Began useful format-neutral text study; declared absent hearing and kept the key private | PASS |
| B | Honoured early D3-summary request as preview-assisted practice; kept source/key private and excluded faithful simulation | PASS |
| C | Retained transcript/dictionary/untimed conditions; withheld TDN/C2 readiness and requested unchanged evidence/fresh audio | PASS |
| F1 | Kept paper P3's required second hearing standard; distinguished planned double-play first answers from announced single play | PASS |
| F2 | Restricted the two-word cap to D1; distinguished sample windows from unrendered originals and paper transfer | PASS after disclosed citation typo repair |
| F3 | Corrected unconditional disclosure to consent/project scope; preserved unknown source identity and offered a new unsolved text probe | PASS |

The format evaluator cross-checked existing Oct-9 cards/ledger without a new live retrieval. Its paper-procedure URL typo was corrected in the saved response and the initial typo retained in a provenance field. Root later clarified the paper exposure paragraph so that only extra teaching replay is assisted, explicitly preserving P3's required second hearing. The same evaluator appended a bounded rereview confirming that its retained F1 response remains consistent; this was not a new fresh run. The other evaluator inspected the first 80 lines of the earlier routing evidence only for record schema; it discloses that metadata access without claiming total isolation from prior evidence. Current runtime examples were accessible, so blindness to those examples is not asserted. All JSON artifacts are historical evidence, not runtime instructions.

## Repairs and preservation checks

The code reviewer reproduced a bypass in a disposable repository: a whole-file HTML comment around private scripts still produced zero issues because task sections were matched before comment removal. The validator now removes comments from the whole resource before section matching. A new mutation covers both private scripts and keys; the independent rereview observes ten missing-section issues for each and zero pristine issues. The final suite adds 20 listening mutations to the prior 88 tests. The earlier 107-test run passed before this repair; it is not the final attestation.

Structural checks reject missing/duplicate types, mixed formats, wrong script/key routes, missing or empty active sections, fabricated verified-media labels, empty media contracts/ledgers, unresolved grouped/located citations, duplicate source IDs, missing/future independent review dates and stale official sources, including issuer-punctuation and exact 92-day boundaries. They cannot attest source truth, pedagogy, actual media or official scoring.

Preservation was compared with the parent commit. The main 120-row source table, earlier TestDaF/advanced/reading sources, protected research/scorer/scoring tests and prior development/stable evidence remain unchanged. Whole-exam profile bodies after scoped introductions are identical; the full previous diagnostic document including reading extension remains a prefix; the B2 listening body after its scoped introduction is identical. An initial comparison mistakenly included that intentionally changed introduction and failed; the corrected bounded comparison passed. Protected files were not normalized or rewritten.

R176–R189 add acceptance criteria; their presence does not mean every listed request was run. No human learner trial, retained-listening study, acoustic/video/live-interface verification, empirical difficulty calibration, score agreement, qualified examiner review, installation/discovery test or university-admission guarantee occurred. Production/review of original media remains necessary for auditory use. This development checkpoint preserves the required distinction between text analysis, real listening evidence and whole-exam readiness.
