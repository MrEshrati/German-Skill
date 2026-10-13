# Research preservation and advanced applicability map

**Inventory date:** 2026-10-05. **Checkpoint:** `5aa141ca8cba81e269391de54f93a1ff578efe94`. **Released baseline:** 1.0.0, source snapshot 2026-08-26.

This step-1 inventory preserves the existing research and assigns its advanced review to the [upgrade roadmap](testdaf-c1-c2-upgrade-roadmap.md). It is a research migration record, not an implemented C1/C2 curriculum. The baseline has **32 tracked files** and **91 distinct source records** in the [version ledger](version-ledger.md). The new [TestDaF ledger](testdaf-source-ledger.md) records separately dated research; it does not refresh the old sources by implication.

## Disposition rules

- **Retain:** Keep the original artifact, source ID, retrieval date, evidence class, qualification, and historical result traceable.
- **Extend:** Add advanced workflows or examples where the existing structure remains valid. Preserve its B2 use and distinguish a new C1/C2 curriculum choice from an official level requirement.
- **Supplement:** Add more relevant primary evidence or official profiles where the old population, level, task, format, or modality does not support the new decision.
- **Supersede:** Retain the old record with a reason and replacement ID while removing its authority for the changed active claim. Age alone is not a reason to discard a study.

The dispositions below are based on the existing source records and evidence cards. Step 1 does not re-open all 91 publications, confirm every historical summary, or establish current advanced transfer. Each owning implementation step must inspect the relevant original sources, preserve contradictions, and record what its new evidence supports. No historical numerical effect, B2 rubric, telc audit outcome, or study sample becomes a current TestDaF cut score or AI calibration result.

## Complete checkpoint resource inventory

All paths below existed at the checkpoint. The action column describes planned migration; existing skill workflows stay active only within their current release scope.

| Resource | Preserve | Advanced review or extension | Owning step |
| --- | --- | --- | --- |
| [SKILL.md](../SKILL.md) | Mode separation, evidence limits, teaching contracts | TestDaF-first identity, progressive C1/C2 routes, legacy B2 continuity | 3 |
| [README.md](../README.md) | Stable release history and installation record | Development capability status and invocation migration | 3, 11 |
| [VERSION](../VERSION) | Canonical version and history through Git | Introduce prerelease metadata only after validator support | 3, 11 |
| [Scope routing](scope-routing.md) | Required-input and fallback logic | Format-sensitive TestDaF, advanced CEFR, lower-level remediation | 3 |
| [Acceptance prompts](acceptance-prompts.md) | All 137 existing cases and their original purpose | Add advanced and TestDaF cases without deleting regression coverage | 3, 5–11 |
| [Source policy](source-policy.md) | Evidence labels, freshness, provenance, copyright | Staged research boundaries, current TestDaF and institutional claim handling | 1, 3 |
| [Version ledger](version-ledger.md) | All historical release/source rows and supersession notes | Separate staged milestone record from stable current release metadata | 1, 3, 11 |
| [Completed B2 research roadmap](research-roadmap.md) | Completed WP0–10 research questions and attestations | Historical route to the new implementation cycle | 1, 11 |
| [Upgrade roadmap](testdaf-c1-c2-upgrade-roadmap.md) | Scope, dependency order, acceptance, commit/push procedure | Record implemented milestones and observed changes | 1–11 |
| [CEFR B2 construct](cefr-b2-standard.md) | Provider-neutral B2 criteria and permitted imperfection | Separate C1/C2 construct with located 2020 descriptors | 2 |
| [Language-system map](language-system-map.md) | A1–B2 prerequisites, control levels, regional variation | Academic discourse and advanced syntax; placement remains curricular | 4 |
| [Lexical contract](lexical-entry-contract.md) | Sense-specific morphology, valency, collocation, register | Precision, academic chunks, reformulation, corpus applicability | 4 |
| [Error taxonomy](error-taxonomy.md) | Observable errors before causal hypotheses | Academic source, discourse, register, and timed-control diagnostics | 4 |
| [ÖSD B2 profile](exam-osd-zb2.md) | Provider-specific rules and source history | Retain secondary B2 support; no transfer into TestDaF | 3, 10–11 |
| [Goethe B2 profile](exam-goethe-b2.md) | Provider-specific rules and source history | Retain secondary B2 support; no transfer into TestDaF | 3, 10–11 |
| [telc B2 profile](exam-telc-b2.md) | Provider-specific rules and source history | Retain secondary B2 support; no transfer into TestDaF | 3, 10–11 |
| [Reading cards](reading-strategy-cards.md) | Proposition evidence, distractor analysis, conditions | Each TestDaF reading task and advanced text processing | 5 |
| [Listening cards](listening-strategy-cards.md) | Audio/plays/preview boundaries and original attempt | Each TestDaF listening task, lectures, integrated inputs | 6 |
| [Receptive diagnostics](receptive-diagnostics.md) | Rule/access/parsing/discourse/mapping/control/transfer ladder | New task-specific probes without inferring isolated traits | 5–6 |
| [Writing protocol](writing-evaluation-protocol.md) | Unchanged-response lock and correction/model separation | Source fidelity, advanced feedback, unambiguous artifact labels | 7 |
| [Writing provider cards](writing-provider-cards.md) | Separate B2 point grids and gates | Separate digital/paper TestDaF criterion cards, no invented grid | 7 |
| [Speaking protocol](speaking-exam-protocol.md) | S0–S8/SX controls, capture and assistance provenance | Recorded TestDaF sequence; separate C2 interaction practice | 8 |
| [Speaking provider cards](speaking-provider-cards.md) | Provider-specific interaction and sound criteria | Recorded-response task phases; no imported paired B2 examiner | 8 |
| [Adaptive plan](adaptive-learning-plan.md) | P0–P8, sustainable workload, diagnostic first cycle | Uneven four-section profiles and distinct TDN4/TDN5/C2 tracks | 9 |
| [Learning-design evidence](learning-design-evidence.md) | Population/design/delay/transfer limits and research cards | Advanced adult academic applicability and missing evidence | 9 |
| [Readiness protocol](readiness-decision-protocol.md) | R0–R7, E0–E4, artifact/mock/forecast separation | Four-section targets, certificate provenance, weakest-section focus | 10 |
| [Calibration evidence](assessment-calibration-evidence.md) | Bounded human/automated/rater/task research and telc audit | Current TestDaF anchor inventory; no retrospective equivalence claim | 10 |
| [1.0.0 release evidence](release-evidence-1.0.0.md) | Frozen candidate, raw cases, decisions, limitations | Immutable historical attestation; separate new release evidence | 11 |
| [B2 scorer](../scripts/score_b2.py) | Public CLI/API, arithmetic, original profile snapshot | Keep legacy compatibility beside a separate TestDaF checker | 10 |
| [Release validator](../scripts/validate_release.py) | Deterministic invariants and explicit offline limits | Profile registry, independent snapshots, prereleases, 2.x gates | 3 |
| [B2 scorer tests](../tests/test_score_b2.py) | All boundary/input and provider-isolation regressions | Retain checks; add separate TestDaF established-result tests | 10 |
| [Release validator tests](../tests/test_validate_release.py) | Meaningful mutation coverage | Deliberate fixture migration and tested 2.x failure cases | 3 |

## Evidence families and advanced transfer limits

| Family | Disposition | Advanced decision boundary |
| --- | --- | --- |
| CEFR, linking manuals, language-specific descriptions | Retain + extend/supplement | CEFR descriptors define competence, not a universal German grammar syllabus or exact TestDaF point conversion |
| Grammar, valency, spelling, dictionaries/corpora | Retain + extend | Recheck exact sense/register/region; frequency does not establish a level or prescribe a form |
| A1–B2 curricula and pedagogical frameworks | Retain + supplement | Keep prerequisites; do not relabel an adult-integration or vocational B2 curriculum as university C1/C2 |
| Receptive diagnostic/strategy/note-taking research | Retain + supplement | Inspect population, stimulus, playback, response task, timing, and novel transfer before selecting a TestDaF tactic |
| Writing/rater/feedback research | Retain + supplement | Accuracy, organisation, source fidelity, and rater criteria need separate evidence; historical TestDaF studies do not validate current formats |
| Speaking/phonology/ASR research | Retain + supplement | Paired interaction studies inform broader interaction practice; they do not establish recorded TestDaF mechanics. ASR is not source audio |
| Spacing/retrieval/allocation/repetition/self-regulation | Retain + supplement | Preserve feature/modality/delay limits; advanced proficiency and exam readiness require target-matched evidence |
| Public B2 models, demonstrations, and annotated samples | Retain as secondary profile evidence | Retain format/rubric use at their original dates. No TestDaF/C2 calibration from telc's one-prompt-pair audit or incomplete videos |
| Automated scoring and test preparation effects | Retain + supplement | Aggregate agreement or preparation effects cannot establish an individual TDN, admission guarantee, or success probability |

## Newly reviewed TestDaF evidence bridge

The [current requirements page](https://www.testdaf.de/de/teilnehmende/warum-testdaf/das-muessen-sie-koennen/) places TestDaF in B2–C1 and describes university communication without requiring specialist subject knowledge. This supports the exam scope while leaving broader C2 development separate. `[TD-C-01]`

Kecker and Eckes's 2021 issuer research describes digital integrated tasks and a CEFR-linking procedure using trained expert panels, receptive item judgements, and productive benchmarks. It supports investigating mediation and source processing in steps 2, 7, and 8; it does not authorise a general-purpose AI rater or supply current raw-answer conversions. Its initial-validation design and request for further validation remain explicit limits. See [the official article](https://www.testdaf.de/de/forschung/forschung-bei-gast/standard-setting-zum-digitalen-testdaf/). `[TD-C-02]`

These new source IDs are registered in the [TestDaF source ledger](testdaf-source-ledger.md). Current format/score/administrative facts are controlled by the separate profiles rather than by the 2021 research article.

## Acceptance and maintenance

Before each implementation milestone, consult the relevant inventory rows and source records below. Record whether a finding remains bounded, gains more direct advanced evidence, or is superseded. Preserve the original source row and link the replacement. Review sources rather than upgrading them by changing their date or level label.

The checkpoint's 91 source IDs are listed below so future migration cannot silently omit a study or provider artifact. Titles, URLs, retrieval dates, exact historical claims, and status remain in the original [source ledger](version-ledger.md); this index does not duplicate or refresh those fields.

## Complete historical source-ID index

| Original source ID | Disposition and owning review |
| --- | --- |
| CEFR-2020 | Retain; construct/linking review in steps 2 and 10; no point conversion |
| COE-FRAMEWORK | Retain; construct/linking review in steps 2 and 10; no point conversion |
| COE-RLD-LIVE | Retain; construct/linking review in steps 2 and 10; no point conversion |
| IDS-GRAMMIS-SYSTEM | Retain; exact usage and advanced examples reviewed in step 4 |
| IDS-EVALBU | Retain; exact usage and advanced examples reviewed in step 4 |
| DWDS-LIVE | Retain; exact usage and advanced examples reviewed in step 4 |
| ORTHO-2024 | Retain; exact usage and advanced examples reviewed in step 4 |
| ORTHO-AT-TRANSITION | Retain; exact usage and advanced examples reviewed in step 4 |
| OEIF-CURRICULA-2026 | Retain as original curriculum/framework; supplement academic C1/C2 in steps 4 and 9 |
| DVV-MAPS-2019 | Retain as original curriculum/framework; supplement academic C1/C2 in steps 4 and 9 |
| BAMF-B2-2021 | Retain as original curriculum/framework; supplement academic C1/C2 in steps 4 and 9 |
| IDS-STANDARD-VARIATION | Retain; exact usage and advanced examples reviewed in step 4 |
| GOETHE-DAZ-2020 | Retain as original curriculum/framework; supplement academic C1/C2 in steps 4 and 9 |
| KLEY-2015 | Retain bounded findings; recorded-response vs interaction/audio review in step 8 |
| MUNRO-DERWING-1995 | Retain bounded findings; recorded-response vs interaction/audio review in step 8 |
| LIVE-GOLDWATER-2010 | Retain bounded findings; recorded-response vs interaction/audio review in step 8 |
| HARDING-DIAG-2015 | Retain bounded findings; advanced task/modality review in steps 5 and 6 |
| RUPP-MC-2006 | Retain bounded findings; advanced task/modality review in steps 5 and 6 |
| HOLZKNECHT-HARDING-2024 | Retain bounded findings; advanced task/modality review in steps 5 and 6 |
| DALMAN-PLONSKY-2025 | Retain bounded findings; advanced task/modality review in steps 5 and 6 |
| JIN-WEBB-2024 | Retain bounded findings; advanced task/modality review in steps 5 and 6 |
| LUMLEY-2002 | Retain bounded findings; current writing/rater applicability in steps 7 and 10 |
| ECKES-2008 | Retain bounded findings; current writing/rater applicability in steps 7 and 10 |
| KNOCH-2009 | Retain bounded findings; current writing/rater applicability in steps 7 and 10 |
| BROWN-LIU-NOROUZIAN-2026 | Retain bounded findings; current writing/rater applicability in steps 7 and 10 |
| CAL-COE-2009 | Retain; construct/linking review in steps 2 and 10; no point conversion |
| CAL-ECKES-2005 | Retain bounded calibration evidence; current TestDaF applicability review in step 10 |
| CAL-INNAMI-KOIZUMI-2016 | Retain bounded calibration evidence; current TestDaF applicability review in step 10 |
| CAL-WIND-PETERSON-2018 | Retain bounded calibration evidence; current TestDaF applicability review in step 10 |
| CAL-FIROOZI-2024 | Retain bounded calibration evidence; current TestDaF applicability review in step 10 |
| CAL-CHEN-2026 | Retain bounded calibration evidence; current TestDaF applicability review in step 10 |
| CAL-YAMASHITA-2024 | Retain bounded calibration evidence; current TestDaF applicability review in step 10 |
| CAL-PACK-2024 | Retain bounded calibration evidence; current TestDaF applicability review in step 10 |
| CAL-DEJONG-2025 | Retain bounded calibration evidence; current TestDaF applicability review in step 10 |
| CAL-HAO-2025 | Retain bounded calibration evidence; current TestDaF applicability review in step 10 |
| CEFR-SPEAK-TEEN-DE-2008 | Retain historical familiarisation/benchmark asset; limits reviewed in steps 2, 8, and 10 |
| CEFR-SEMINAR-REPORT-2008 | Retain historical familiarisation/benchmark asset; limits reviewed in steps 2, 8, and 10 |
| CEFR-WRITE-PILOT-2005 | Retain historical familiarisation/benchmark asset; limits reviewed in steps 2, 8, and 10 |
| GOETHE-B2-LEGACY-HANDBOOK-2007 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| LD-NATION-STRANDS-2007 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-SHINTANI-LI-ELLIS-2013 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-NORRIS-ORTEGA-2000 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-KIM-WEBB-2022 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-NAKATA-RETRIEVAL-2017 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-NAKATA-CUMULATIVE-2021 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-YAMAGATA-COLLOCATIONS-2023 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-KAKITANI-KORMOS-2024 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-LYSTER-SAITO-2010 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-XU-ZENG-2023 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-MAO-LEE-SCOPE-2020 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-SCHERER-GRAHAM-BUSSE-2024 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-DEJONG-PERFETTI-2011 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-ABDI-TABARI-ORAL-2025 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-ABDI-TABARI-WRITING-2025 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-CHEN-SRL-2022 | Retain bounded findings; advanced planning and transfer review in step 9 |
| LD-CHENG-LEE-2018 | Retain bounded findings; advanced planning and transfer review in step 9 |
| OSD-B2-ALIGN | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| GOETHE-B2-ALIGN | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| TELC-B2-ALIGN | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-REG-2026 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-EXEC-2023 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-WRITE-2024 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-WRITE-SAMPLES-2022 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-ZB2J-CLEANED-MODEL-2024 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-DIGITAL-TRAINING | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-SPEAK-2024 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-SPEAK-INDIVIDUAL-2024 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-SPEAK-CHECKLIST-2023 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-SPEAK-VIDEOS | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-SPEAK-TRIAL-2025 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-RESULT-2026 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-MODEL-2026 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-YOUTH-2026 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-MODEL-J-2025 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-OVERVIEW-2024 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| OSD-PATH-2026 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| GOETHE-PO-2025 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| GOETHE-DFB-2025 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| GOETHE-MODEL-A-2025 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| GOETHE-MODEL-Y-2025 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| GOETHE-PRACTICE | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| GOETHE-SPEAK-VIDEO | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| GOETHE-BFU-2018 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| GOETHE-RESULTS-LIVE | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| TELC-REG-2025 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| TELC-MODEL-2021 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| TELC-HANDBOOK-2019 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| TELC-TIPS-2020 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| TELC-SPEAK-VIDEO-2014 | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| TELC-MODEL2-PREVIEW | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |
| TELC-MODES-LIVE | Retain original B2/legacy provider scope; recheck when consequential; no transfer into TestDaF |

## Step-2 applicability review — 2026-10-06

The checkpoint inventory and 91 historical source records above remain intact. The original `cefr-b2-standard.md` is retained unchanged; [cefr-c1-c2-standard.md](cefr-c1-c2-standard.md) supplements it with advanced construct research and original academic probes. Historical `CEFR-2020` and `COE-RLD-LIVE` retrievals are preserved; new `ADV-*` records distinguish the fresh review from earlier access to the same source.

The advanced review extends profile-based evidence, task/audience/modality scope, and curriculum-versus-descriptor boundaries. It records shared upper-level bands, retains audio/interaction requirements, and separates TestDaF sufficiency from optional C2 enrichment. Existing learning-design studies, provider rubrics, and calibration results have not been reclassified as C1/C2 evidence. Their advanced applicability reviews remain assigned to the corresponding later milestones.

## Step-3 routing and preservation — 2026-10-07

The renamed development entry point uses the advanced construct for general objectives, original probes and activity feedback, and TestDaF profiles for factual context. [Capability eligibility](scope-routing.md) prevents those resources from activating unfinished exam workflows. Legacy protocol introductions now state their B2 eligibility; their research and rubric bodies are preserved. The original B2 construct, provider profiles, scorer/tests, language references, learning/calibration evidence and frozen attestation remain unchanged.

The [profile registry](version-ledger.md) separates the integration date from provider snapshots. All 91 historical main-ledger source rows, 53 step-1 TestDaF records and six step-2 advanced records retain their dates/content. [Step-3 evidence](development-evidence-2.0.0-dev.1.md) records the preservation audit, deterministic/package checks, editorial repair and bounded fresh-context tests. No source has been reclassified as advanced calibration merely because routing expanded.

## Step-4 language extension and applicability — 2026-10-08

The historical bodies and 2026-08-19 source dates of the language map, lexical contract and error taxonomy remain intact. The map's title/scope header and the lexical title now describe their appended advanced sections. Those sections and the new academic-functions resource add original examples, probes and transfer work; they do not globally replace B2 labels or make C2 a prerequisite for the TestDaF admission target.

The 91 historical main-ledger rows retain exact content and order. The new 29 `LANG-*` records supplement them: 14 grammar/orthography records, 10 inspected lexical/method records, one unavailable DWDS access record, three diagnostic language references, and one primary ESL acquisition abstract. DWDS's blocked lookups do not receive fresh lexical attestation; inspected IDS/Duden substitutes have their own IDs. No corpus query was run. The primary study separates revision and new-task transfer in intermediate English-L2 writing, without validating German C1/C2 interventions. Earlier acquisition populations, outcomes and transfer limits remain unchanged.

Sixteen protected files were compared with the step-3 commit and remained unchanged: the B2/advanced constructs, all five provider profiles, TestDaF ledger, learning/calibration evidence, frozen 1.0.0 and step-3 evidence/raw outputs, B2 scorer/scoring tests, and runtime release validator. The validator test fixtures were maintained for the new integration date; their historical 1.0.0 fixture excludes later integrated language sources rather than relaxing runtime date checks. [Step-4 evidence](development-evidence-2.0.0-dev.2.md) records the bounded editorial and behavioural verification.

## Step-5 reading extension and applicability — 2026-10-09

The 120 existing main-ledger source rows (91 historical and 29 step-4 language records) retain exact content and order. The separate [reading ledger](testdaf-reading-source-ledger.md) adds independently dated primary format/research records. Neither the Oct-5 whole-exam profile snapshots nor the advanced construct and B2 provider/scorer dates change. The two whole-exam profiles receive only an introductory link to the independently implemented reading route; their researched bodies remain intact.

The historical reading-card body, provider tables and source map remain intact after two narrowly scoped introductions. The receptive diagnostic protocol is preserved in full before its appended reading extension. Earlier listening, learning-design and calibration studies keep their original populations, measures and limits. The new reading publications inform purposeful instruction and checks on fresh content; they do not validate German C2 interventions, individual causal diagnosis, sustained transfer or TestDaF score conversion.

All prior development evidence/raw records and the frozen 1.0.0 attestation remain historical. Original reading passages and keys are separate resources; optional C1/C2 source/stance analysis supplements admission-target practice. The validator now checks the independently dated reading source table, complete task routes, populated resources and valid graphic input. Its tests include damaged-source/route mutations and preserve stable-release gates. The historical test fixture excludes later development source rows and their claim-change entries rather than weakening runtime freshness checks. [Step-5 evidence](development-evidence-2.0.0-dev.3.md) records final checks, repairs and remaining work.

## Step-6 listening extension and applicability — 2026-10-09

The 120 main-ledger source rows retain exact content and order; step-1 TestDaF, step-2 advanced and step-5 reading records retain their dates and content. Whole-exam profiles receive only introductory links to the independent listening route, leaving their historical bodies and Oct-5 snapshots intact. The preserved B2 listening strategies remain before a scoped TestDaF addition. The complete existing receptive-diagnostic body, including its reading extension, remains before the new listening extension. Final comparison against the step-5 parent passed for 41 protected tracked files after newline normalization, the main source rows, both profile bodies, the receptive prefix and B2 listening body after its scoped introduction.

The separate [listening ledger](testdaf-listening-source-ledger.md) owns the Oct-9 review. Its 25 records include 23 successful text inspections (19 official, three full research sources and one partial research source) and two unresolved media attempts. The primary research retains its distinct populations, English-language tasks, selection/counterbalancing conditions, measures and delay/transfer limitations. The dependence-aware 2025 synthesis overlaps the earlier synthesis; it is not independent replication. No source is relabelled German C2 calibration, and no universal note-taking language, quantity or optimum method is inferred.

The ten original listening types have separate [learner sheets](academic-listening-practice.md), [private intended scripts](original-listening-stimuli.md) and [text-grounded keys](academic-listening-keys.md). Their media is Specification only. No official recording was heard in this audit and no original recording/video was produced; text inspection supports intended-proposition consistency, not sound quality, temporal control or auditory comprehension. The [media contract](listening-media-contract.md) permits conditional practice with actual accessible input, recording preparation and explicit text-only study. It preserves source/actor/condition/polarity, unchanged answers, notes, play conditions, exposure and assistance; paper P3's planned second hearing remains distinct from an added teaching replay.

The validator adds independent listening-source, complete type-route, populated section and media-label checks. These check repository structure and cannot attest actual hearing, difficulty or official scoring. All prior development evidence, raw results, frozen 1.0.0 attestation and legacy scorer behaviour remain historical. All 108 tests, repository and official package validation, six sampled behavioural cases from two fresh contexts and the preservation audit passed. Unkeyed text review covered all ten original types; source/diagnostic wording repairs and a validator HTML-comment bypass were checked again. [Step-6 evidence](development-evidence-2.0.0-dev.4.md) records raw results, candidate identity, repairs and remaining gates. Complete mocks, productive TestDaF grading, advanced plans and readiness remain later steps.

## Step-7 writing extension and applicability — 2026-10-10

The 120 main-ledger source rows retain exact content and order. Step-1 whole-exam TestDaF, step-2 advanced construct, step-4 language and step-5/6 receptive source records keep their original dates and limits. The whole-exam profiles receive introductory links to the separate writing cards while their historical bodies and Oct-5 snapshots remain intact. The legacy B2 writing protocol and provider-card bodies retain their provider rubrics, research IDs, artifact codes, scoring scope and calibration limits; the added formative route cannot transfer their points or gates to TestDaF. All earlier release/evidence histories, the frozen 1.0.0 attestation, learning/calibration research and scorer behaviour remain historical. The parent step-6 checkpoint was pushed as `edeade17b2bdec0f0b9810e2ed4900164be9cd14`.

The separate [writing ledger](testdaf-writing-source-ledger.md) owns the Oct-10 review and Jan-10 mutable-source deadline. Its 35 records distinguish 29 fuller text inspections, two primary abstract/preview records and four unresolved access attempts. Current official guidance, fixed ©2020 models, unscored official writing examples and primary research are kept separate. Neither abstract access nor an unsuccessful lookup becomes full-text evidence. No live writing platform was tested. Paper model 2 has an extracted-text billions/millions conflict whose plotted values were not visually inspected; preserve that uncertainty instead of inventing a reconciliation.

The [digital writing cards](testdaf-writing-digital.md) cover argument and text/graphic synthesis, while the [paper card](testdaf-writing-paper.md) covers integrated graph description/argument with prompt-specific obligations. Three [original practice types](academic-writing-practice.md) and separate [coach guidance](academic-writing-coach-guide.md) supply complete source input and formative review; generated examples are teaching artifacts, not published rated anchors. [Advanced feedback](advanced-writing-feedback.md) supplements source-grounded synthesis, attribution, register, precision and revision. Its English-L2 studies retain population, proficiency, allocation, delay, denominator and causal limits. Graduate status is not a verified CEFR level, observed source-use associations are not causal effects, and coached same-text gains are not delayed fresh-task transfer or German-C2 calibration.

The formative extension preserves **Original**, **Minimal correction**, **C1/C2-target rewrite**, and **Fresh model** as distinct artifacts; the old minimal-correction code `C1` remains confined to the B2 contract. Source-fidelity judgements require readable complete inputs and preserve source owner, unit/denominator, agency, condition, uncertainty and causality. The final suite passed 129 tests (21 B2 scorer and 108 release-validator tests, including 21 new writing methods); repository validation had zero issues and official skill-package validation passed. Six sampled raw-only cases from two fresh evaluator contexts were root-assessed PASS within recorded limits. An independent reviewer derived all three types from learner artifacts without the coach guide and confirmed the five repaired bypass fixtures, baseline and 13 retained gate controls. The preservation audit retained 53 protected files, the 120 main-source rows, legacy writing bodies and whole-format profiles beyond their introductions. The original SVG was rendered and inspected; this does not visually verify official source plots. [Step-7 evidence](development-evidence-2.0.0-dev.5.md) records final results, the earlier run as chronology, repairs and remaining limits. Structural validity cannot establish official-equivalent productive TDN scoring, calibrated C1/C2 assessment, faithful complete mocks or readiness. Those gates remain for later milestones.


## Step-8 speaking extension and applicability — 2026-10-11

The 120 main-ledger source rows retain exact content and order. Whole-exam TestDaF profiles keep their Oct-5 snapshots and historical bodies beyond updated introductions; earlier reading, listening, writing, construct and language dates remain independent. Legacy B2 speaking tasks, paired examiner/partner roles, numeric grids and gates remain scoped to their selected providers. The TestDaF extension supplements the existing control/provenance principles without importing a B2 paired examination. Earlier research limitations, development records, the frozen 1.0.0 attestation and B2 scorer behaviour remain historical. The final preservation audit retained 65 protected tracked files, the 120 main-source rows, whole-profile bodies, the old speaking protocol and B2 speaking provider-card bodies. Parent step 7 was pushed as af9fd67049491d9d7c6e668f0ae79839afafebf4.

The independent [speaking ledger](testdaf-speaking-source-ledger.md) owns the Oct-11 source/access review and Jan-11 mutable-source deadline. Its 43 records comprise 29 active records (28 successful document/text inspections, including three full supplemental primary manuscripts/proof, and one partial discovery-only primary abstract) plus 14 unresolved attempts: ten digital media and four paper model/tutorial accesses. Digital demo printed pp.5–10 were rendered and visually inspected, with the graphic/note precision conflict retained. Paper plots remain visually unverified; the failed model-1 booklet access and model-2 plural-cue/single-graphic conflict remain recorded. All official audio/video is unheard and portal/live delivery was not tested. Current official guidance, model-specific phase instructions, unscored public demonstrations, historical assessment research and primary feedback/transfer evidence keep separate claim scopes. Partial inspection and unresolved access cannot establish full text, complete media, hearing or current rated anchors. Earlier speaking/ASR studies remain bounded by their original languages, populations, measures and conditions. The Oct-12 final validation and checked completion do not refresh the Oct-11 source review or any earlier snapshot.

Separate [digital](testdaf-speaking-digital.md) and [paper](testdaf-speaking-paper.md) cards cover all fourteen original task types through [learner practice](academic-speaking-practice.md), private [stimulus specifications](original-speaking-stimuli.md), [coach guidance](academic-speaking-coach-guide.md) and an original learning-space graphic. Cue/source recordings remain Specification only, unproduced and unheard; the original SVG was rendered and inspected. A readable script can support declared text rehearsal, but actual accessible reviewed cue/source input and usable learner audio govern auditory and sound-dependent observations. The [control contract](testdaf-speaking-control.md) locks unchanged responses before teaching, honours terminal stop, records checkpoint fidelity, capture gaps, timing, assistance and permanent exposure, and keeps source/transcript/amendment/summary layers separate. C2 interaction requires actual attributable reciprocal turns.

[Advanced feedback](advanced-speaking-feedback.md) supplements academic explanation, summary, data reasoning, recommendation, qualified argument and precision without claiming a C2 certificate or a universal feedback method. Same-task rehearsal, imitation and supported repair remain separate from delayed new-task transfer. On Oct-12, the final full suite passed 153 tests (21 B2 scorer and 132 release-validator tests, including 24 new speaking methods), repository validation returned zero issues, official skill-package validation passed and the preservation audit passed. An independent reviewer derived all fourteen types without the coach guide, exercised seven mutations, recorded two validator limits and closed three findings; an independent two-test closure passed after the nested-fence fixture repair. All six sampled raw-only behavioral cases from two fresh generator contexts were root-assessed PASS within their recorded limits. [Step-8 evidence](development-evidence-2.0.0-dev.6.md) retains initial failed-run chronology, raw cases, repairs and limits. Step 8 is checked, awaiting its commit/push checkpoint. Structural validity and task coverage cannot establish hearing, official-equivalent productive TDN scoring, qualified human calibration, complete faithful mocks or readiness; those remaining gates belong to later milestones. Next: step 9, adaptive TestDaF and C1–C2 plans.

## Step-9 planning extension and applicability — 2026-10-12

The shared [adaptive protocol](adaptive-learning-plan.md) retains its historical P0–P8 body, thresholds, examples and original research dates. A new introductory bridge scopes legacy full-mock/readiness references to their implemented B2 routes and links the dedicated [advanced application](testdaf-c1-c2-adaptive-plan.md). The historical [learning-design evidence](learning-design-evidence.md) keeps its body and source dates, adding only a bridge to the [advanced supplement](advanced-learning-design-evidence.md). All 120 main-source ledger rows remain in their original order; earlier source ledgers, provider profiles, practice resources, scorer and frozen development evidence are preserved.

The new supplement reviews every older LD evidence family for advanced use and links the reception/writing/speaking supplements without relabelling them as German C2 or TestDaF validation. The independent [planning ledger](testdaf-plan-source-ledger.md) records three full article-text inspections and two partial discovery records, including supported practice, transfer/retention limits, same-project overlap and failed direct access. Its Oct-12 date applies only to the documented planning inspections. The five new [worked plans](testdaf-c1-c2-plan-examples.md) are fictional design examples with actual core/optional minute totals and conditional later phases, rather than observed learner gains or admission forecasts. Mandatory higher section/distribution requirements survive reduced workload; optional broader C2 does not displace admission gaps. Final protected-file/body checks are recorded in [step-9 evidence](development-evidence-2.0.0-dev.7.md).

## Step-10 result, mock and readiness extension — 2026-10-13

The independent [result](testdaf-result-source-ledger.md), [mock](testdaf-mock-source-ledger.md) and [readiness](testdaf-readiness-source-ledger.md) ledgers preserve their actual Oct-12 inspections. They add reported-result/provenance arithmetic, complete-inventory orchestration and evidence/gap readiness, with a dated [institutional illustration](testdaf-requirement-comparison.md). The legacy B2 scorer/API, all earlier source rows/ledgers and frozen evidence remain protected. Whole-exam profiles receive current routing bridges while their historical factual bodies/dates stay intact. The old readiness/calibration bodies remain unchanged; the additive advanced sections retain old sample/task/automated-rating limits.

The new primary rater-bias paper reanalyses historical2002TestDaF writing data; the issuer standard-setting report repeats a previously reviewed project. Neither is independent contemporary digital/C2 calibration. Public certificate images are illustrative layouts, not learner results or productive-score anchors. Current overview text does not attest media/hearing/live controls. Conditional full-form orchestration requires complete reviewed inputs/capture; the old shortened banks and specification-only media remain uncalibrated. Final preservation results and raw checks are recorded in [step-10 evidence](development-evidence-2.0.0-dev.8.md).
