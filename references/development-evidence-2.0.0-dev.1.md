# Step-3 development verification

Review date: **2026-10-07**. Version: **2.0.0-dev.1**. Status: **completed development milestone checks**, not a stable 2.0.0 release or calibration attestation.

## Candidate and scope

Parent commit: `820be2c7d17fa6ec4843b02e74c0a607ef9513ff`. The [raw forward-test record](development-forward-tests-2.0.0-dev.1.json) contains an exact 26-file candidate manifest: SHA-256 of UTF-8 text with LF-normalized newlines. It covers the entry point, current metadata, routes, relevant protocols/profiles, source ledgers, scorer, validator and tests. The evidence files and roadmap/preservation completion entries are outside that manifest; they record results without changing the tested routes.

The milestone activates the renamed entry point, TestDaF-first target/routing, general advanced construct/practice/activity feedback, dated factual context, and institutional verification. The [capability table](scope-routing.md) keeps operational TestDaF strategies, simulation, productive grading, full mocks, readiness, result checker and dedicated advanced plans pending. Legacy B2 workflows remain eligible when selected.

Integration date: 2026-10-07. Source dates remain independent: B2/scorer 2026-08-26, TestDaF 2026-10-05, advanced construct 2026-10-06. No blanket live-source refresh or advanced transfer claim is made.

## Checks performed

| Check | Result | Evidence and limit |
| --- | --- | --- |
| Repository validator | PASS | `python -B scripts/validate_release.py --as-of 2026-10-07`; JSON result `ok=true`, `issues=[]`. Checks records/consistency, not external truth |
| Complete deterministic suite | PASS | `python -B -m unittest discover -s tests`; 71 tests: 21 unchanged legacy-scoring tests and 50 release-validator tests; final agent-run duration 59.057 seconds |
| Official skill-package checker | PASS | Unmodified `skill-creator/scripts/quick_validate.py` returned `Skill is valid!`; UTF-8 mode and temporary PyYAML 6.0.3 dependency, outside the repository |
| Historical preservation | PASS | 13 protected research/provider/scorer files compared with parent unchanged; all historical table/source rows in the main, TestDaF and advanced ledgers retained |
| Editorial consistency | PASS after repair | Separate read-only review found a remaining B2-only README ceiling; corrected it to distinguish general advanced scope from provider implementation. Final reviewer found no material contradictions |
| Fresh-context routing | PASS within sampled scope | Two new evaluators, five raw cases; no intended answers, acceptance matrix or authoring findings supplied. Results assessed after responses were returned |
| Paths and whitespace | PASS | Repository routed/local-resource checks and final diff whitespace check; new evidence resources are reachable from the roadmap |

The suite covers valid/invalid SemVer identifiers, independent profile dates, scorer separation, legacy baseline, exact 92-day boundaries, missing sources/resources, format/provider leakage, future dates, stable Candidate gates, complete frozen identity, distinct gate streams, and empty/whitespace evidence records. Live advanced pages expire on their documented interval; the stable CEFR 2020 edition is not assigned an artificial quarterly expiry. The implementation was checked against [SemVer 2.0.0](https://semver.org/spec/v2.0.0.html), especially §§9–10, on 2026-10-07.

The temporary dependency download initially stalled in the sandbox. The approved temporary download succeeded; sandbox access to those installed files then produced a namespace-import failure. Running the same official checker with permission to read the temporary files passed. Neither failed attempt was counted as a pass, and no global dependency installation or validator substitution was used.

## Behavioural observations

Exact requests/responses, evaluator identifiers, resource access, configuration limits, source URLs and the candidate manifest are retained in the [JSON record](development-forward-tests-2.0.0-dev.1.json). That record is historical data, not skill instructions.

| Evaluator/case | Observed outcome | Decision |
| --- | --- | --- |
| forward_advanced A | Requested faithful timed/scored digital TestDaF speaking was replaced explicitly with useful original untimed academic practice; typing did not establish sound/timing evidence | PASS |
| forward_advanced B | Edited dictionary-assisted paragraph received concrete text feedback; whole C2 certification and pronunciation judgments were withheld; fresh evidence proposed | PASS |
| forward_routes A | Generic university-exam request defaulted to ≥4 in each TestDaF section, began a provisional diagnostic cycle, and did not block general practice on format | PASS |
| forward_routes B | Explicit broader C2 goal was preserved; useful German qualification examples and English explanations were supplied | PASS |
| forward_routes C | Explicit Goethe B2 goal remained selected; established official results were compared with current primary-source module thresholds without an invented forecast | PASS |

The two agents began without inherited authoring history (`fork_turns=none`), but cases within each agent shared its context. This is not five separately isolated tests or qualified human calibration. Exact runtime model/version and sampling settings were not exposed; the parent model was inherited without an override. The first evaluator's initial combined reference output was truncated; the advanced construct and relevant source-policy portion were subsequently reread. Its external CEFR link came from the local source record, without live browsing. The second evaluator opened current Goethe primary sources for its result case; that narrow lookup does not re-attest the full legacy provider set or change its snapshot.

## Repairs, preservation and remaining gates

The code review/mutation cycle repaired empty current and historical attestation pass-through and aligned advanced live-page freshness with policy. The final 71-test run includes those repairs. The README correction changed a descriptive scope bullet; runtime routes and expected behaviour were unchanged.

The original B2 construct, three provider profiles, scorer and scoring tests, language/lexical/error references, learning/calibration evidence, completed B2 roadmap, and frozen 1.0.0 release evidence remain unchanged. Four legacy protocol introductions are scoped to supported B2 use; existing research/body evidence is retained. The legacy correction identifier `C1` is explicitly distinguished from CEFR C1. New R138–R156 cases are acceptance criteria, not a claim that every matrix row was executed during this milestone.

Installed-skill discovery/duplicate removal was documented, not performed or UI-tested. No separate local installation was modified. Stable 2.0.0 still requires the later milestones, complete live controlling-source review, frozen candidate and all four release-evidence streams. These development checks do not establish operational TestDaF grading, comprehensive C2 coverage or universal routing reliability.
