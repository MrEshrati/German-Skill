# German coach C1–C2 and TestDaF upgrade roadmap

Planning date: **2026-10-05**. Baseline: **1.0.0**, commit `b9a6ab897f1acb59923232d3ad69ff3b3770eac4`. Target stable release: **2.0.0**.

This is the implementation roadmap requested for the existing [German-Skill repository](https://github.com/MrEshrati/German-Skill). Current development capabilities are defined by [scope-routing.md](scope-routing.md); an existing separate installation changes only when updated. The completed [B2 research roadmap](research-roadmap.md) and [1.0.0 release evidence](release-evidence-1.0.0.md) remain historical records.

## Outcome and boundaries

- Build a German coach supporting foundations through C1–C2, with academic German and TestDaF preparation as the primary advanced use case. Keep lower-level diagnosis and remediation when a prerequisite is missing.
- Make **TDN 4 or higher in each of reading, listening, writing, and speaking** the default exam goal. Offer section-specific TDN 5 stretch goals. Four satisfactory sections are required for the 4×4 target; a higher section never offsets a section below TDN 4.
- Maintain separate digital and paper TestDaF profiles. The initial plan covers both; format-specific timing, tasks, navigation, response recording, rubrics, and score interpretation must remain separate. Identify the learner's format before a format-dependent exercise or assessment.
- Distinguish three targets: demonstrated CEFR C1 competence, the chosen TestDaF four-section profile, and broader CEFR C2 development. TestDaF assesses the B2–C1 range; TDN 5 is not a C2 certificate. C2 enrichment must not become a prerequisite for a TDN 4 attempt. See the [official language requirements](https://www.testdaf.de/de/teilnehmende/warum-testdaf/das-muessen-sie-koennen/) and [standard-setting research](https://www.testdaf.de/de/forschung/forschung-bei-gast/standard-setting-zum-digitalen-testdaf/).
- Treat four TDN 4s as a general language-admission baseline. Verify the particular university, programme, applicant category, application/enrolment stage, and current requirement when known. Language readiness does not establish university admission. See the [official higher-education overview](https://www.testdaf.de/de/hochschulen/der-testdaf-und-hochschulen/nachweis-der-deutschkenntnisse-fuer-das-studium/).
- Retain ÖSD, Goethe, and telc B2 as selectable secondary profiles. Their criteria, arithmetic, and calibration evidence must never become TestDaF rules. Other C1/C2 certificate exams require separate research before simulation or provider scoring is supported.
- Preserve original work, audio/transcript boundaries, source provenance, copyright controls, and provisional assessment. Continue to distinguish teaching, deliberate practice, exam simulation, and assessment.

## Preserve and extend the research

Preservation means retaining historical sources and conclusions with their original dates and limits, then adding an explicit advanced applicability review. It does not mean keeping a superseded rule active or relabelling B2 evidence as C2 evidence. Record whether each source is retained, extended, supplemented, or superseded, and why. Prefer primary studies and official sources; document the population, level, task, modality, retention interval, and transfer limits of research.

| Existing resource group | Preservation and upgrade approach | Main steps |
| --- | --- | --- |
| `cefr-b2-standard.md` and completed WP0–10 research | Retain B2 construct and history; add a source-located C1/C2 construct rather than globally replacing level labels | 1–2 |
| B2 provider profiles and `score_b2.py` | Preserve files and public scorer behaviour; keep secondary routing and regression checks | 1, 3, 10–11 |
| `language-system-map.md`, `lexical-entry-contract.md`, `error-taxonomy.md` | Extend prerequisites into academic discourse, advanced grammar, lexical precision, register, and observed control | 4 |
| Reading/listening cards and `receptive-diagnostics.md` | Preserve the diagnostic ladder; add complete TestDaF task coverage and advanced reception research | 5–6 |
| Writing/speaking protocols and provider cards | Preserve unchanged-response assessment and simulation boundaries; add isolated TestDaF cards and C1/C2 feedback | 7–8 |
| `learning-design-evidence.md` and `adaptive-learning-plan.md` | Retain bounded spacing/retrieval/feedback/transfer research; review advanced adult academic applicability and supplement gaps | 9 |
| `assessment-calibration-evidence.md` and `readiness-decision-protocol.md` | Retain bounded rater/task/automated-assessment evidence; add current TestDaF evidence without transferring telc calibration | 10 |
| Source policy, version ledger, acceptance prompts, and release validator | Extend provenance, profile registries, freshness, development status, and independent release gates | 1, 3, 11 |
| `release-evidence-1.0.0.md` | Keep the frozen-candidate attestation intact; write a separate 2.0.0 evidence record | 11 |

Proposed new filenames below are implementation deliverables, not existing resources or available capabilities. References belong in the reference directory; executable helpers and their tests belong in the script and test directories. Create only resources that improve a concrete workflow.

## Sequence and progress

Complete steps in this order. Research may run in parallel within a step, but integrate and push a milestone only after its acceptance checks pass.

| Step | Milestone | Status |
| --- | --- | --- |
| 0 | Record this roadmap and establish the baseline | Complete; pushed as `5aa141c` |
| 1 | Research TestDaF and admission requirements; map research preservation | Complete, 2026-10-05; pushed as `2106f21`; research evidence and limits in the staged ledger |
| 2 | Define the C1–C2 competence model | Complete, 2026-10-06; pushed as `820be2c`; construct, sources, and verification in the advanced reference |
| 3 | Refactor routing, identity, and release validation | Complete, 2026-10-07; pushed as `19a0d2a`; development version 2.0.0-dev.1; evidence in the step-3 verification record |
| 4 | Extend grammar, vocabulary, and academic language coaching | Complete, 2026-10-08; pushed as `a33a4e2`; development version 2.0.0-dev.2; evidence in the step-4 verification record |
| 5 | Implement TestDaF reading and advanced reading coaching | Complete, 2026-10-09; pushed as `0e45cea`; development version 2.0.0-dev.3; evidence in the step-5 verification record |
| 6 | Implement TestDaF listening and advanced listening coaching | Complete, 2026-10-09; pushed as `edeade1`; development version 2.0.0-dev.4; bounded checks in the step-6 verification record; original media Specification only |
| 7 | Implement TestDaF writing and C1–C2 writing feedback | Complete, 2026-10-10; pushed as af9fd67; development version 2.0.0-dev.5; bounded checks in the step-7 verification record |
| 8 | Implement TestDaF speaking and C1–C2 oral coaching | Complete, 2026-10-12; pushed as 87abb72; development version 2.0.0-dev.6; source review 2026-10-11 retained |
| 9 | Build adaptive TestDaF and C1–C2 learning plans | Complete, 2026-10-12; pushed as 07d78c2; 2.0.0-dev.7 |
| 10 | Implement result checks, integrated mocks, and four-section readiness | Complete, 2026-10-13; pushed as 8bcd4f4; 2.0.0-dev.8; source reviews remain Oct-12 |
| 11 | Independently validate and release version 2.0.0 | Complete, 2026-10-14; source/integration snapshot2026-10-13, actual gates/limits in release evidence |

### Step 0 — Roadmap and baseline

**Work:** Inspect the current skill, research, Git history, tests, and release process. Record scope, preservation policy, dependencies, acceptance checks, and a commit/push procedure. Link this roadmap from the README and the completed research roadmap.

**Acceptance:** Existing research and active skill behaviour remain intact; current validation and tests pass. The roadmap is clearly distinguished from delivered capability. Keep `VERSION` at 1.0.0 for this planning-only checkpoint.

**Commit:** `docs: add C1-C2 TestDaF upgrade roadmap`

### Step 1 — Official TestDaF research and preservation inventory

**Depends on:** Step 0.

**Work:** Inventory all existing research and map it to the new workflows. Read current official g.a.s.t./TestDaF participant guidance, public samples, assessment explanations, and applicable regulations. Build separate digital and paper profiles covering every task, timing, instructions, navigation, input sources, recording/typing, plays, notes, permitted aids, scoring, and result procedures. Record what public materials do not establish. Include the four-section admission baseline and a dated university/programme verification workflow.

**Deliverables:** Proposed `research-preservation-map.md`, `testdaf-source-ledger.md`, `exam-testdaf-digital.md`, `exam-testdaf-paper.md`, and `university-language-requirements.md`; source-policy extensions. Mark these as research-only until their operational routes are implemented.

**Acceptance:** Every consequential format or score claim has a source ID, issuer, document/version, retrieval date, supported claim, and location. Conflicts and unavailable sources are explicit. Digital transformed scores cannot be inferred from raw correct answers; paper receptive thresholds remain form-dependent. Public rubric descriptions do not justify an invented official point grid. Old source dates and release attestations remain traceable.

**Commit:** `docs: research TestDaF formats and admission requirements`

**Completion record (2026-10-05):** The [preservation inventory](research-preservation-map.md) accounts for all 32 checkpoint resources and 91 original source IDs. Separate [digital](exam-testdaf-digital.md) and [paper](exam-testdaf-paper.md) profiles, the [university-language workflow](university-language-requirements.md), and [53 staged source/access records](testdaf-source-ledger.md) were integrated with source-policy and discovery updates. Repository validation, all 37 legacy tests, provenance/coverage checks, and independent read-only reviews passed. Current combined-digital certificate rules, qualified institutional requirements, and public-source inconsistencies are recorded; unplayed audio, uninspected portal models, and unavailable content remain explicit limits. The current release stays 1.0.0; this step implements research only. The milestone hash and push confirmation are recorded in the completion message.

### Step 2 — CEFR C1–C2 construct and academic competence

**Depends on:** Step 1.

**Work:** Extend the existing CEFR research using the Council of Europe's 2020 Companion Volume. Compare B2, C1, and C2 in reception, production, interaction, mediation, precision, coherence, register, fluency, grammatical/lexical control, and phonology. Include academic note-taking, data explanation, source synthesis, implicit meaning, stance, and nuanced argumentation. Identify which skills contribute to TestDaF and which serve broader C2 development.

**Deliverables:** [cefr-c1-c2-standard.md](cefr-c1-c2-standard.md), with source-located paraphrases, observable diagnostic evidence, level contrasts, and separate TestDaF relevance. The original `cefr-b2-standard.md` is retained unchanged.

**Acceptance:** No TDN-to-C2 equivalence, grammar checklist masquerading as a CEFR requirement, native-accent requirement, or inference of a complete level from one text. Cases distinguish an adequate TDN 4 performance from higher proficiency without imposing C2 expectations on the admission target.

**Commit:** `docs: define C1-C2 academic German competence`

**Completion — 2026-10-06:** Added six separately dated official-source records, a printed-page index, compact B2/C1/C2 contrasts, nine original academic diagnostic strands, provisional-profile procedures, TestDaF TDN 4/5 sufficiency boundaries, and eight future integration fixtures. README, source policy, staged ledger, and preservation progress link the research without activating new 1.0.0 behaviour. Two read-only source/boundary reviews passed; repository validation, all 37 existing tests, local-link/source-record audits, historical preservation comparison, and whitespace checks passed. These are research and regression checks, not calibrated advanced grading or executed forward tests. The [verification record](cefr-c1-c2-standard.md) retains the remaining package/behavioural gates. Next: step 3, routing and development-release validation.

### Step 3 — Skill architecture and development release gates

**Depends on:** Steps 1–2.

**Work:** Refactor the skill into a concise German-coach entry point, proposed name `coach-german`, with TestDaF as the primary exam pathway and separately routed CEFR C1/C2 coaching. Keep only implemented modes active; give a valid lower-stakes fallback for unfinished workflows. Update scope routing, explanation-language defaults, intake questions, capability status, README installation/invocation migration, and acceptance prompts. Preserve existing B2 secondary workflows.

Refactor the release validator before advancing the major version: add TestDaF profile/source recognition, per-profile snapshot handling, and version-independent stable-release gates. Its current 1.x-only checks must not disappear in 2.x. Introduce tested SemVer prerelease support and honest development metadata; remove the assumption that the legacy B2 scorer's snapshot equals every new provider's snapshot. Preserve existing boundary and mutation-test coverage.

**Deliverables:** Updated `SKILL.md`, `README.md`, `references/scope-routing.md`, `references/source-policy.md`, `references/version-ledger.md`, `references/acceptance-prompts.md`, `scripts/validate_release.py`, and applicable validator tests. Start `2.0.0-dev.1` only after the new metadata rules work. Keep historical v1 records intact.

**Acceptance:** Realistic requests route to the correct level, mode, and format without unnecessary questions. Missing format blocks only format-dependent claims. Tests prove that a 2.x candidate still fails for missing sources, resources, freshness, or required release evidence. All legacy scoring tests pass. The package description claims only completed capabilities.

**Commit:** `refactor: introduce TestDaF-first German coach architecture`

**Completion — 2026-10-07:** Renamed the entry point to `coach-german`; made TestDaF ≥4 in each section the default while retaining explicit goals; added one capability authority and advanced/general fallbacks; scoped B2 writing, speaking, planning and readiness protocols; clarified old-name migration and correction artifact `C1`. Added independent provider registry dates, development metadata, SemVer prereleases, TestDaF/advanced source validation, and stable gates that remain mandatory in 2.x and Candidate states. All 71 deterministic tests and the repository/package validators passed. Historical source rows, protected B2 research/provider/scorer files and the frozen 1.0.0 attestation remain intact. Five fresh-context routing cases and a separate editorial review passed within their stated limits; the README ceiling defect was repaired. [Development evidence](development-evidence-2.0.0-dev.1.md) retains the candidate manifest, raw outputs, repairs and uncompleted stable gates. Next: step 4, advanced language/lexical/functions work.

### Step 4 — Advanced language, vocabulary, and academic functions

**Depends on:** Step 3.

**Work:** Extend the language map, lexical contract, and error taxonomy rather than discarding their foundational work. Add flexible clause structure, nominal/verbal reformulation, passive and alternatives, reported speech, modality/hedging, reference and cohesion, precise collocations, word formation, register, and information structure. Teach argument/evidence/counterargument, data trends, comparisons, qualification, and source attribution. Use IDS grammis, DWDS/corpus evidence, current orthography, and bounded acquisition research.

**Deliverables:** Advanced sections in the three existing language resources; proposed `academic-language-functions.md` for substantial conditional guidance; original examples, diagnostic probes, and fresh transfer exercises.

**Acceptance:** Advice distinguishes grammatical acceptability, naturalness, register, and task value. C1/C2 upgrades improve precision and control instead of merely lengthening sentences. Valid regional standards remain accepted. Errors lead to targeted retrieval and transfer checks, not a presumed learner level or transfer cause.

**Commit:** `feat: extend German language coaching through C2`

**Completion — 2026-10-08:** Preserved the historical language/lexical/error bodies and source dates, then added advanced clause/information structure, reformulation, passive alternatives, reported speech, modality, cohesion, word formation, register and current punctuation guidance. Added sense-specific academic frames, adjective-card rules, observable academic error overlays and [academic language functions](academic-language-functions.md) with original retrieval/transfer tasks. Advice separates grammatical acceptability, naturalness, register and task value. The main ledger adds 29 records: 28 inspected language/research references and one disclosed DWDS access-attempt record. No corpus query or German-C2 intervention validation is claimed. All 71 existing deterministic tests, repository validation and official skill-package validation passed; seven cases from two fresh-context evaluators passed within recorded exposure/independence limits. Editorial review repaired five meaning/frame defects. [Step-4 evidence](development-evidence-2.0.0-dev.2.md) retains raw outputs, candidate identity, repairs, preservation and remaining gates. Next: step 5, TestDaF reading.

### Step 5 — TestDaF reading and advanced reception

**Depends on:** Steps 1–4.

**Work:** Add a card for every officially documented reading task in each format. Extend strategy research for long academic texts, cohesion/reference, inference, stance, argument structure, and paraphrase. Preserve proposition-level evidence, distractor analysis, the receptive diagnostic ladder, and conditions of the original attempt. Train digital response/navigation constraints separately from paper response handling.

**Deliverables:** Updated reading cards and receptive diagnostics; original academic practice with evidence keys and documented task coverage.

**Acceptance:** Every task type is covered; each answer rationale is grounded in the supplied text and prompt. Strategy advice is tested on unseen tasks. No guessed official conversion from practice accuracy to TDN. Higher-level stretch tasks are distinguishable from admission-target practice.

**Commit:** `feat: add TestDaF reading and academic comprehension coaching`

**Completion — 2026-10-09:** Added all seven digital and three paper reading cards, ten original exercises with separate proposition-level keys and every-option explanations, an original graphic/table task, and optional C1/C2 academic source/stance work. Appended reading diagnostics and two bounded primary research publications while retaining historical bodies and source dates. The separate reading ledger records 25 entries, including seven unresolved tutorial-media attempts; fixed examples, current guidance and live-interface limits remain distinct. All 88 deterministic tests, repository validation and official skill-package validation passed. An independent unkeyed reviewer solved all ten types; two minor wording repairs were checked directly. Six cases from two fresh evaluator contexts passed within recorded access/exposure limits; code review closed five structural bypasses. [Step-5 evidence](development-evidence-2.0.0-dev.3.md) retains raw outputs, candidate identity, repairs and remaining gates. No practice-to-TDN conversion, C2 admission prerequisite or complete mock/readiness activation was introduced. Next: step 6, TestDaF listening and academic note-taking.

### Step 6 — TestDaF listening and academic note-taking

**Depends on:** Steps 1–5.

**Work:** Add format-specific listening cards and advanced academic listening: lectures, discussions, stance, argument relationships, paraphrase, selective notes, and source integration where required. Verify actual plays, preview, timing, and response surfaces rather than importing B2 provider tactics. Review listening/strategy research for advanced adult learners.

**Deliverables:** Updated listening cards and receptive diagnostics; original task specifications, audio/source provenance requirements, keys, and transfer checks. Use public official audio for format calibration when available.

**Acceptance:** Complete stimulus and attempt conditions support feedback. Reading a transcript, receiving a replay, or answering a generated script is labelled according to the evidence it supplies. Usable audio is required for claims about auditory access; unavailable audio yields a valid alternative exercise. No invented exam playback or raw-to-TDN conversion.

**Commit:** `feat: add TestDaF listening and lecture comprehension coaching`

**Completion — 2026-10-09:** Added all seven digital and three paper listening cards, ten original learner task specifications with separate private intended scripts and text-grounded keys, an actual-media contract and explicit text-only alternatives. Appended advanced selective-note/source/stance diagnosis and four bounded primary research records while preserving earlier research, bodies and dates. The independent listening ledger contains 25 entries: 23 successful text inspections (19 official, three full research sources and one partial research source) and two unresolved audio-access attempts. Official audio was not heard, and no original recording or video has been produced. The original bundle is Specification only; actual recordings require production and review before sound-based use. All 108 deterministic tests (21 B2 scorer and 87 release-validator tests, including 20 new listening mutations), repository validation and official skill-package validation passed. Six sampled cases from two fresh evaluator contexts passed within recorded limits. An unkeyed reviewer checked all ten original types and confirmed repairs to D3/D4/P3; a separate editorial review confirmed the affected source/diagnostic repairs. Code review closed an HTML-comment bypass; the preservation audit retained 41 protected tracked files, 120 main source rows, profile bodies, the receptive prefix and B2 listening body. [Step-6 evidence](development-evidence-2.0.0-dev.4.md) retains candidate identity, raw outputs, repairs and limits. Parent checkpoint: `0e45ceac9f949b4affa7e99019d6ef77699b3e9a`; publication uses the commit message above and the same repository. No auditory calibration, practice-to-TDN conversion, faithful complete mock or readiness activation is claimed. Next: step 7, writing.

### Step 7 — TestDaF writing and C1–C2 feedback

**Depends on:** Steps 1–6.

**Work:** Extend the fixed writing workflow with separate TestDaF format/task cards. Cover source-grounded synthesis, data description, comparison, argumentation, organisation, accurate paraphrase, attribution, register, range, and control. Research current productive assessment and advanced written corrective feedback. Keep the learner's original, minimal correction, level-specific upgrade, and fresh model distinct. Resolve the existing artifact label `C1` for minimal correction so it cannot be confused with CEFR C1.

**Deliverables:** Updated writing protocol and provider cards; advanced feedback examples and public-anchor inventory with usage and calibration limits.

**Acceptance:** Preserve the unchanged response and every required source before assessment; lock any estimate before teaching. Coverage and source fidelity are checked against the actual prompt and input. Use only publicly supported official criteria and calculations; otherwise give clearly labelled formative feedback without fabricated TDN points. Evidence of coached revision never replaces unaided performance.

**Commit:** `feat: add TestDaF writing and C1-C2 revision coaching`

**Completion — 2026-10-10:** Added separate [digital](testdaf-writing-digital.md) and [paper](testdaf-writing-paper.md) writing cards, all three documented writing types through [original academic practice](academic-writing-practice.md) with graphic/source input, [formative coach guidance](academic-writing-coach-guide.md), and [advanced feedback](advanced-writing-feedback.md). The writing protocol preserves the unchanged Original and separates Minimal correction, C1/C2-target rewrite and Fresh model; the legacy artifact `C1` cannot imply CEFR C1. Coverage, source ownership, paraphrase, attribution, denominators, causal scope and language feedback remain grounded in complete supplied input. The separate [writing ledger](testdaf-writing-source-ledger.md) owns Oct-10 dates and a Jan-10 mutable-source deadline: 31 active records (29 fuller text and two primary abstract/preview records) plus four unresolved access attempts. Current guidance, ©2020 models, unscored public examples and bounded research remain distinct; no live platform was tested, and official source plots and a paper-model extracted-text unit conflict remain visually unresolved. The original coaching SVG was rendered and inspected. The final full suite passed 129 tests in 179.344 seconds: 21 B2 scorer and 108 release-validator tests, including 21 new writing methods. Repository validation returned zero issues at 2026-10-10, and official skill-package validation passed. Two fresh raw-only evaluator contexts supplied three cases each; all six were root-assessed PASS within recorded limitations. An independent reviewer derived D1/D2/P1 from learner artifacts without the coach guide, found three bypass classes in five fixtures, and reran all five repaired fixtures, the baseline and 13 retained gate controls successfully. No material finding remained within that review scope. The preservation audit retained 53 protected files, the 120-row main source table, legacy writing bodies and whole-format profiles beyond their introductions. The initial 127-test run remains chronology only. [Step-7 evidence](development-evidence-2.0.0-dev.5.md) records raw results, candidate identity, repairs and limits. Parent checkpoint: `edeade17b2bdec0f0b9810e2ed4900164be9cd14`, the pushed step-6 milestone; the step-7 milestone was pushed as af9fd67049491d9d7c6e668f0ae79839afafebf4. No official-equivalent productive TDN rubric, advanced calibration, complete faithful mock or readiness workflow is activated. Next: step 8, speaking.

### Step 8 — TestDaF speaking and advanced oral control

**Depends on:** Steps 1–7.

**Work:** Adapt the guarded speaking state machine for recorded TestDaF responses with the correct task, preparation, and speaking phases. Keep examiner-mode conduct neutral; preserve terminal stop, capture gaps, assistance records, and transcript provenance. Do not import a paired B2 conversation or examiner-partner role into TestDaF. Add academic explaining, summarising, arguing, advising, nuance, intelligibility, prosody, and spontaneous precision; keep general C2 interaction coaching separately routed.

**Deliverables:** Updated speaking protocol and provider cards; task-specific functional language, audio-dependent diagnostic criteria, and interruption/recovery cases.

**Acceptance:** Both formats follow their verified recording/task sequence. Teaching occurs after the attempt is locked. Text can support content and some language analysis, but cannot supply pronunciation, intonation, audible fluency, or a complete spoken assessment. Pause/restart safeguards remain coaching procedures unless an official exam procedure is verified.

**Commit:** `feat: add TestDaF speaking and advanced oral coaching`

**Checked completion — 2026-10-12; implementation and source review 2026-10-11 retained:** Added all seven digital and seven paper speaking types through separate [digital](testdaf-speaking-digital.md) and [paper](testdaf-speaking-paper.md) cards, fourteen [original learner tasks](academic-speaking-practice.md), separate private [cue/source specifications](original-speaking-stimuli.md), [coach guidance](academic-speaking-coach-guide.md) and [advanced feedback](advanced-speaking-feedback.md). The [control contract](testdaf-speaking-control.md) preserves verified recorded-response phases, fixed fictional cues, terminal stop, capture gaps, assistance/exposure, conservative pause/recovery and append-only transcript provenance. It keeps general C2 interaction dependent on actual reciprocal turns. Complete readable actual input and the unchanged response precede locked formative review. Original cue/source recordings remain Specification only, unproduced and unheard; text rehearsal cannot establish hearing, pronunciation, prosody or audible fluency. The original learning-space SVG was rendered and inspected. The independent [speaking ledger](testdaf-speaking-source-ledger.md) owns the Oct-11 review and Jan-11 mutable-source deadline; its 43 source/access records comprise 29 active records (28 successful document/text inspections and one partial discovery-only publisher abstract) plus 14 unresolved attempts. The digital demo's printed pp.5–10 were rendered and inspected for visual task/phase-icon evidence, but all official audio/video remains unheard, paper plotted values are visually unverified and portal/live delivery was not tested.

The final full suite passed 153 tests in 91.986 seconds on Oct-12: 21 B2 scorer and 132 release-validator tests, including 24 new speaking methods. Repository validation returned zero issues as of Oct-12, and official skill-creator package validation reported `Skill is valid!`. The initial Oct-11 root run (153 tests in 123.170 seconds, one failure) and independent run (132 tests in 122.183 seconds, the same failure) remain chronology only. Their nested-fence fixture was repaired by expanding its outer fence from three to four backticks; the runtime parser was correct. An independent Oct-12 bounded closure passed two tests in 2.062 seconds and repository validation with zero issues. An independent reviewer derived all fourteen tasks from learner artifacts without the coach guide, exercised seven mutations and recorded two explicit validator limits. Its two operational-clarity findings were repaired: the original digital fictional cue is explicitly an adaptation delivered after the last preparation window and before response capture, and the paper card links directly to the control contract. The third finding, the outer-fence fixture, is closed. All six sampled raw-only behavioral cases were root-assessed PASS within their recorded limits.

Two fresh generator contexts supplied three cases each, retained in the raw [control cases](development-forward-tests-2.0.0-dev.6-controls.json) and [format cases](development-forward-tests-2.0.0-dev.6-formats.json); control case C1 contains four sequential turns. The root reviewer read the full actual saved responses before assessing all six PASS. The samples preserved phase timing, stop and early-finish controls, exposure/assistance history, historical-research scope and audio/text grading boundaries; they supplied no audio, timer or human-rating evidence. The format generator independently accessed the Suzuki author PDF on Oct-12; its raw case records that access, while the Oct-11 ledger access-attempt history remains preserved.

The preservation audit retained 65 protected tracked files, all 120 main-source rows, whole-profile bodies, the old speaking protocol and B2 provider-card bodies. Earlier research/source dates, historical bodies, scorer behaviour and release evidence remain preserved; the Oct-12 final validation and checked completion are not a new source refresh. [Step-8 evidence](development-evidence-2.0.0-dev.6.md) records actual gates, raw cases, repairs and remaining limits. No official-equivalent productive TDN rubric, advanced calibration, complete faithful mock or readiness workflow is activated. Parent checkpoint: af9fd67049491d9d7c6e668f0ae79839afafebf4, the pushed step-7 milestone. Step 8 was pushed as `87abb722cb3c4f11245808382e67d124b7487da3`. Publication uses the step-8 commit message above and the same repository. Next: step 9, adaptive TestDaF and C1–C2 plans.

### Step 9 — Adaptive admission-target and C1–C2 study plans

**Depends on:** Steps 4–8.

**Work:** Extend the P0–P8 adaptive plan and learning-design research. Diagnose four exam sections separately and connect weaknesses to language prerequisites, task mechanics, and timed control. Offer an admission-target track, a TDN 5 stretch track, and a broader C2 track. Prioritise any section below target, sustainable weekly capacity, delayed retrieval, fresh transfer, and regular reassessment. Include exam/application deadlines only from actual learner context and verified requirements.

**Deliverables:** Updated adaptive plan and evidence reference; example plans for uneven B2/C1 profiles, a 4×4 target, higher section targets, C2 development, and disrupted study.

**Acceptance:** Plans respond to evidence and available time; missing baselines produce a diagnostic first cycle. Existing research is reviewed for advanced applicability and supplemented where weak. No fixed hours-to-C1/C2 promise, fabricated timeline, average-score readiness, or mandatory C2 detour. Repeated/coached tasks remain practice evidence.

**Commit:** `feat: add adaptive TestDaF and C1-C2 learning plans`

**Completion — 2026-10-12, 2.0.0-dev.7:** The shared [P0–P8 protocol](adaptive-learning-plan.md) now routes to a dedicated [TestDaF/C1–C2 application](testdaf-c1-c2-adaptive-plan.md), [advanced learning-design supplement](advanced-learning-design-evidence.md), independent [planning ledger](testdaf-plan-source-ledger.md) and [five worked plans](testdaf-c1-c2-plan-examples.md). These retain four section gaps, missing evidence, mandatory higher admission constraints, elective stretch and broader C2 goals, sustainable capacity, delayed/fresh probes and recovery. The historical research bodies remain intact. Three full article-text records and two partial discovery records supplement design within explicit population/outcome/transfer limits. All 182 tests, zero-issue repository validation, official package validation, independent planning/code review, six sampled behavioral cases and the preservation comparison passed. The review independently recomputed all five budgets and retained 19 guard controls plus semantic limits; 81 protected tracked files, historical planning/research bodies and all 120 main-source rows remain unchanged. [Step-9 evidence](development-evidence-2.0.0-dev.7.md) preserves raw replies, research/access limits, metadata-related failed-run chronology and the final candidate manifest. Step 9 was pushed as 07d78c23cfabd5c842165c0280ce03a9c036595e. Step 10 follows.

### Step 10 — Result interpretation, full mocks, and readiness

**Depends on:** Steps 1–9.

**Work:** Add a separate deterministic result checker, proposed `check_testdaf_results.py`, and meaningful boundary tests. Accept established official TDN results or official reported transformed scores with their format/source; validate all four sections and the stated per-section target. Record regular single-sitting and official combined digital certificate provenance separately, including the applicable combination and institutional-acceptance rules; never manufacture a certificate from practice scores. Keep unavailable paper-form thresholds unavailable. Preserve the legacy scorer CLI/API. Integrate all four workflows into format-specific mocks with an assistance/exposure ledger, honest timing/capture status, and recovery rules. A mock remains one attempt even when an official certificate can validly use multiple sittings.

Extend R0–R7 readiness, E0–E4 eligibility, and calibration research for TestDaF. Separate official-result interpretation, provisional artifact assessment, one mock's outcome, and future readiness. Identify public anchor limitations, independent-rater provenance, task sampling, and automated-rater uncertainty. The existing telc writing audit and historical TestDaF studies stay bounded evidence, not current TestDaF calibration.

**Deliverables:** New checker/tests; updated readiness and calibration references; proposed `testdaf-mock-protocol.md`; four-section reporting and a dated university-requirement comparison.

**Acceptance:** `[4,4,4,4]` and higher meet the default target; `[5,5,5,3]` does not. Missing sections and invalid results cannot yield full readiness. Digital transformed-score boundaries match verified official guidance; practice raw counts cannot be transformed by an invented formula. Incomplete writing/speaking evidence yields a scoped assessment. No probability of success or admission guarantee without supporting validation. Uncalibrated coaching can ship with explicit limits; unsupported official-equivalent grading cannot.

**Commit:** `feat: add TestDaF result checks mocks and readiness decisions`

**Completion — 2026-10-13, 2.0.0-dev.8:** Added the independent recorded-result checker and [contract](testdaf-result-interpretation.md), [conditional integrated mock protocol](testdaf-mock-protocol.md), additive [readiness](readiness-decision-protocol.md)/[calibration](assessment-calibration-evidence.md) extensions and a dated [university comparison](testdaf-requirement-comparison.md). Separate result/mock/readiness ledgers own Oct-12 research; earlier sources remain intact. All 236 tests, zero-issue repository validation, official package validation, scoped independent review, six root-assessed sampled coaching responses and preservation checks passed. The review retains initial failures and closes all six findings. Full inventory, delivery and assessment remain separate: actual complete reviewed media/capture is required, and no current complete runnable original form, official productive TDN or future pass forecast is claimed. [Step-10 evidence](development-evidence-2.0.0-dev.8.md) retains chronology, raw replies and final preservation results. This checked record precedes the authorized commit/push. Next: Step 11, independent validation and stable release.

### Step 11 — Independent validation and stable release

**Depends on:** All preceding steps.

**Work:** Recheck controlling official sources, compare changed and explicitly unchanged claims, audit preservation and active routes, and trim duplicated instructions. Prepare 2.0.0 metadata as an unreleased candidate, then run all deterministic checks, relevant scoring/validator tests, and the official skill-package validator. Freeze that candidate and run independent behavioural forward tests in fresh contexts, keeping expected answers away from evaluators until their responses are fixed. Record sources, configuration, raw outputs, defects, repairs, and retests in proposed `release-evidence-2.0.0.md`. Any subsequent behaviour, source, routing, or metadata change requires affected gates to rerun. An evidence-only attestation may follow the existing frozen-candidate method, with repository and package validation rerun on the attested HEAD.

Cover both formats across reading, listening, writing, and recorded speaking; admission-target and TDN 5 cases; broad C1/C2 coaching; weak-section plans; legacy B2 routes; format/rubric mixing; stale sources; missing stimulus/audio; assisted work; interrupted simulation; current admission requirements; and negative triggers. A format-specific unresolved problem blocks that capability rather than being silently ignored.

**Deliverables:** Final `coach-german` package, 2.0.0 metadata/history, source-change records, completed roadmap statuses, migration instructions, and independent release evidence.

**Acceptance:** Source review, deterministic tests, structural package validation, and independent behavioural checks each pass. All applicable gates cover 2.x. Current capability claims match implemented routes; research provenance and old release evidence remain intact. Ratings remain provisional unless they interpret established official results. Publish 2.0.0 only after every required gate is satisfied; qualified human calibration remains necessary before stronger examiner-equivalence claims.

**Commit:** `release: publish German coach 2.0.0 for TestDaF and C1-C2`

**Completion — 2026-10-14, 2.0.0:** Preserved prior research/B2 routes, completed current controlling-text reviews, reconciled the new ÖSD speaking rubric without arithmetic changes, strengthened receptive-answer withholding and closed stale capability notes. All238 regression tests, repository/package validation, scoped independent audits and affected fresh behavioral retests passed. The [release record](release-evidence-2.0.0.md) preserves every completed original response, both observed reading failures, fixture repairs, interruptions, retests, hashes, configuration unknowns and media/calibration limits. Source/integration snapshot remains Oct13. Final evidence-only attestation and the authorized commit/push close this milestone; all eleven roadmap steps are complete.

## Commit, push, and version procedure

Use the existing repository and `origin` remote. The checked baseline branch is `main`; continue there unless the user changes the branch choice. Do not create a second repository, force-push, rewrite historical commits, or alter unrelated work.

At the end of each completed step:

1. Review the full diff and record completed work, source dates, changed claims, verification outcomes, remaining limitations, and status in this roadmap and the appropriate ledger. Report a blocker honestly instead of marking the step complete.
2. Run the checks relevant to that step. Run the repository validator for changed routes, sources, or metadata; meaningful script tests for changed code; and structural/behavioural checks for affected skill workflows. The final release reruns every required stream.
3. Stage only that step's reviewed files. Make one coherent milestone commit using the suggested message, adapting it if the final scope differs. Focused repair commits are allowed when an observed defect requires them.
4. Push the completed milestone to the same `origin` branch. Confirm the remote commit equals local HEAD. If push fails, keep the local commit, resolve a routine authenticated/network failure, and never describe an unpushed milestone as pushed. Inspect remote divergence before any merge or rebase; do not overwrite changes.
5. Report the step, commit hash, push outcome, validation result, and next step. Record the immutable commit ID in the completion message; a commit cannot contain its own hash. Later progress entries may reference earlier commits.

The roadmap-only checkpoint does not change 1.0.0. Steps 1–2 add explicitly staged research and do not claim a new active stable release. Step 3 introduces validated development versioning, starting at `2.0.0-dev.1`; advance the development revision for subsequent material milestones. Keep `VERSION`, README, and the current version ledger in agreement. Per-provider research snapshots remain independent. Development pushes are not completed stable releases. Step 11 prepares an unreleased `2.0.0` candidate before freezing and testing it; publish and mark it complete only after all release gates pass on that candidate. Tags are optional and must not precede those gates.

## Planning evidence and starting checks

The initial baseline passed on **2026-10-05**:

- `python -B scripts/validate_release.py --as-of 2026-10-05`
- `python -B -m unittest discover -s tests` — 37 tests passed.

After the roadmap and discovery links were added, those checks passed again and `git diff --check` found no whitespace errors. Independent read-only repository and official-exam reviews found the plan coherent; the release-candidate sequencing clarification was incorporated. The official `quick_validate.py` command was attempted with both the system and bundled Python runtimes but could not start because PyYAML is unavailable. This planning checkpoint leaves `SKILL.md` unchanged and is not a new capability release; package validation remains a required implementation/release gate.

The existing release's source snapshot remains **2026-08-26**, with its next provider review due **2026-11-26**. This planning review does not refresh or re-attest every old source.

Official sources checked for the roadmap on **2026-10-05** provide a starting set for step 1, not a completed TestDaF claim ledger:

| Source | Planning use |
| --- | --- |
| [TestDaF requirements](https://www.testdaf.de/de/teilnehmende/warum-testdaf/das-muessen-sie-koennen/) and [standard-setting research](https://www.testdaf.de/de/forschung/forschung-bei-gast/standard-setting-zum-digitalen-testdaf/) | B2–C1 exam range and separation from broader C2 coaching |
| [General TestDaF FAQ](https://www.testdaf.de/de/teilnehmende/mein-testdaf/faq/faq-allgemein/) | Four separately assessed sections, format distinction, and lack of compensation for a 4×4 target |
| [Digital test structure](https://www.testdaf.de/de/teilnehmende/der-digitale-testdaf/aufbau-des-digitalen-testdaf/) | Task-specific source integration and digital response controls |
| [Digital evaluation](https://www.testdaf.de/de/teilnehmende/der-digitale-testdaf/auswertung-des-digitalen-testdaf/) | Reported transformed scores and limits on raw-answer conversion |
| [Paper evaluation](https://www.testdaf.de/de/teilnehmende/der-papierbasierte-testdaf/auswertung-des-papierbasierten-testdaf/) | Form-dependent receptive thresholds and separate productive assessment |
| [Higher-education language evidence](https://www.testdaf.de/de/hochschulen/der-testdaf-und-hochschulen/nachweis-der-deutschkenntnisse-fuer-das-studium/) | General admission-language baseline and institution-specific verification |
| [Council of Europe descriptors](https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-descriptors) and [2020 Companion Volume](https://rm.coe.int/common-european-framework-of-reference-for-languages-learning-teaching/16809ea0d4) | Authoritative C1/C2 construct and advanced mediation, reception, production, interaction, and competence scales |

The roadmap-only checkpoint completed the planning request. Subsequent implementation status is recorded in the progress table and milestone completion records above; uncompleted milestones remain pending.
