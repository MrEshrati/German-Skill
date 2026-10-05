# German B2 skill research roadmap

The completed WP0–10 history below is retained for version 1.0.0. Future C1–C2 and TestDaF work follows the separate [upgrade roadmap](testdaf-c1-c2-upgrade-roadmap.md), with preservation, acceptance, versioning, and commit/push checkpoints for each milestone.

## Purpose

Use this roadmap to build, audit, or update a research-grounded German teacher and examiner-style B2 coach. Complete each work package independently, record sources and versions, then integrate the results only after provider-specific conflicts are resolved.

Do not interpret “research the whole language” as copying an encyclopedia. Build a traceable decision system that answers recurring learner and exam questions accurately.

## Global research rules

1. Define the learner population, target exam, variant, delivery mode, and snapshot date.
2. Use official or primary sources for rules, formats, rubrics, and CEFR claims.
3. Separate CEFR competence from provider task format and from coach advice.
4. Preserve regional pluricentric German; do not mark accepted Austrian or Swiss standard usage wrong merely because it differs from Germany.
5. Record title, issuer, URL, version or publication date, retrieval date, and the exact claim supported.
6. Recheck all mutable facts before publication or high-stakes use.
7. Paraphrase copyrighted material and link to public originals. Do not create a bank of copied secure tasks.

## Work package 0 — Scope, user cases, and version control

**Integration status:** Complete in version 0.1.0, packaged for use in version 0.2.0, and retained in later releases through `scope-routing.md`, `acceptance-prompts.md`, `source-policy.md`, and `version-ledger.md`. Re-run the acceptance prompt matrix whenever routing, provider coverage, modalities, or input requirements change.

### Research questions

- Which learner levels must be supported: complete beginner, returner, B1 bridge, or exam-only candidate?
- Which providers and variants are in scope?
- Which tasks require live audio, images, timers, or a partner role?
- Which explanation languages and correction depth are expected?
- Which claims can become stale?

### Research set

- Collect ten to twenty realistic prompts: word lookup, sentence correction, grammar question, study plan, reading error, listening error, writing assessment, live speaking part, full mock, and readiness decision.
- Tag each prompt by required source, missing input, output contract, and possible failure mode.
- Create a version ledger for every provider profile.

### Deliverables and acceptance criteria

- Produce a mode-routing table and an input checklist.
- Define one default behaviour for every missing-but-noncritical detail.
- Require a clarifying question only when different answers would materially change scoring or task behaviour.

## Work package 1 — Define the B2 construct

**Integration status:** Complete in version 0.2.0 on 2026-08-19 through `cefr-b2-standard.md`. The construct is paraphrased from the Council of Europe CEFR Companion Volume (2020), uses printed scale/page locations, preserves B1/B2/upper-B2/C1 boundaries, and separates provider alignment from provider-specific rules.

### Research questions

- What can a B2 user do in reception, production, interaction, and mediation?
- What range, accuracy, fluency, cohesion, sociolinguistic control, orthography, and phonology are expected?
- What distinguishes B2 from strong B1 and emerging C1?
- Which features are required and which are merely common?

### Research set

- Read the Council of Europe CEFR Companion Volume, especially overall reception, oral and written production, interaction, strategies, linguistic competence, pragmatic competence, and phonological control.
- Extract B1, B2, and C1 rows side by side to prevent threshold drift.
- Inspect the provider's stated CEFR alignment but keep its task-specific operationalisation separate.

### Deliverables and acceptance criteria

- Produce a paraphrased B2 construct matrix with source locations.
- Include positive descriptors and permitted imperfection.
- Reject native-like accent, zero grammar errors, idiom density, or a fixed vocabulary size as universal B2 requirements unless an authoritative source explicitly establishes them.

## Work package 2 - Map each exam provider

**Integration status:** Complete in version 0.3.0 on 2026-08-19 through `exam-osd-zb2.md`, `exam-goethe-b2.md`, `exam-telc-b2.md`, `scripts/score_b2.py`, and deterministic boundary tests. The three providers remain isolated, numeric claims are source-located, and newer controlling regulations supersede conflicting model-booklet procedures.

Repeat the following research separately for ÖSD ZB2, Goethe-Zertifikat B2, and telc Deutsch B2.

### Research questions

- What modules, parts, task types, timing, preparation time, word limits, and permitted aids apply?
- Which paper, digital, solo, pair, adult, or youth variants exist?
- What are the raw point scales, conversions, minimum component scores, total thresholds, knockout rules, and retake rules?
- Which criteria govern productive work?
- What instructions do examiners follow in public documentation?

### Research set

- Open the current official exam landing page.
- Retrieve the current regulations, execution rules, candidate handbook, public model test, answer key, evaluation sheets, and public performance examples.
- Compare document version dates. Treat the current legally binding rules as controlling over an older model booklet.
- Trace every numeric claim to one official document.
- Run a conflict check across formats and variants.

### Deliverables and acceptance criteria

- Produce one provider profile per exam, never one blended “German B2 exam.”
- Include a one-page task map, scoring map, pass algorithm, and source ledger.
- Test the algorithm on clear pass, clear fail, component-fail-despite-high-total, and boundary cases.

## Work package 3 - Build the A1-to-B2 German language map

**Integration status:** Complete in version 0.4.0 on 2026-08-19 through `language-system-map.md`, `lexical-entry-contract.md`, `error-taxonomy.md`, and the expanded behavioral checks in `acceptance-prompts.md`. Level placement is explicitly a curriculum synthesis rather than a universal CEFR grammar list; lexical entries are sense-specific, regional standard variation is preserved, and rule knowledge is separated from available and timed control.

### Research questions

- Which grammatical forms, sentence patterns, communicative functions, lexical fields, collocations, and discourse devices are prerequisite for B2 tasks?
- Which structures must be understood receptively, and which should be produced with control?
- Which frequent errors are caused by verb valency, case, word order, agreement, inflection, or transfer from the learner's languages?
- Which variants are standard in Austria, Germany, and Switzerland?

### Research set

- Use IDS grammis for grammar, valency, prepositions, word order, connectors, and standard variation.
- Use DWDS for meanings, usage, collocations, frequency, and authentic corpus evidence.
- Use Duden or the official spelling rules for orthography and punctuation.
- Analyse public B2 tasks for communicative functions and genres.
- Compare at least two reputable pedagogical syllabi; label the resulting level assignment as a curriculum choice because the CEFR does not prescribe one universal grammar list.

### Deliverables and acceptance criteria

- Produce a prerequisite map, a B2 expansion map, and an error taxonomy.
- For every verb entry support auxiliary, principal forms, separability, reflexivity, valency, case, preposition, register, and examples.
- For every noun entry support article, plural, meaning, register, collocations, and examples.
- Do not equate knowing a rule with using it under time pressure.

## Work package 4 - Research reading and listening performance

**Integration status:** Complete in version 0.5.0 on 2026-08-22 through `reading-strategy-cards.md`, `listening-strategy-cards.md`, `receptive-diagnostics.md`, and the expanded behavioral checks in `acceptance-prompts.md`. Public adult/youth sets were coded separately for ÖSD and Goethe; telc's one-complete-free-set limit is explicit. The protocol separates comprehension, option mapping, timed control, and response recording; every item rationale must support the key and reject every distractor at proposition level.

### Research questions

- Which comprehension processes does each task test: global, selective, detailed, inferential, attitude, structure, or reference?
- What distractor mechanisms occur in public samples?
- Which errors arise before answer selection and which arise during transfer or timing?
- Which strategies generalise and which depend on provider format?

### Research set

- Code every task in at least two public model sets per provider when available.
- Annotate answer evidence, paraphrase relationship, distractor type, expected processing, and time demand.
- For listening, mark number of plays, preview time, note-taking opportunity, accent variety, speech rate, and memory load.
- Compare untimed comprehension, timed comprehension, and answer-transfer accuracy.

### Deliverables and acceptance criteria

- Produce task-specific strategy cards and a diagnostic error tree.
- Require evidence for why the correct option is correct and every distractor is wrong.
- Reject tips based only on matching repeated words.

## Work package 5 - Research writing instruction and scoring

**Integration status:** Complete in version 0.6.0 on 2026-08-22 through `writing-evaluation-protocol.md`, `writing-provider-cards.md`, the three provider profiles, and the expanded behavioral checks in `acceptance-prompts.md`. The protocol preserves the unchanged scoring object, uses a transparent coach count where provider counting methods are unpublished, requires criterion-specific learner evidence, isolates every provider gate, and separates minimal correction, disclosed B2 upgrade, model, and novel transfer evidence. Public calibration limits remain explicit: telc publishes nine commented performances from one prompt pair, while current Goethe and public ÖSD materials do not supply a complete scored criterion-anchor bank.

### Research questions

- What communicative functions, audience, register, genre, content points, and length does each task require?
- How do public rubrics operationalise fulfilment, appropriateness, cohesion, vocabulary, structures, accuracy, and orthography?
- Which deficiencies trigger a zero, non-assessable result, or severe penalty?
- What distinguishes a correction, a B2 upgrade, and a model answer?

### Research set

- Transcribe the current public rubric into a structured table without changing bands.
- Score public benchmark texts independently, then compare with official commentary where it is published; record unscored exemplars and missing commentary rather than inventing an anchor.
- Build an annotation taxonomy for task, register, coherence, vocabulary, morphology, syntax, orthography, punctuation, and style.
- Test scorer consistency on borderline samples and missing-prompt cases.

### Deliverables and acceptance criteria

- Produce a fixed evaluation sequence: preserve original, count, map prompt coverage, score, justify, correct, model, drill.
- Cite learner evidence for each rating.
- Withhold exam-specific pass claims when the original prompt or provider is unknown.
- Never score an AI-improved rewrite as learner performance.

## Work package 6 — Research speaking, interaction, and pronunciation

**Integration status:** Complete in version 0.7.0 on 2026-08-23 through `speaking-exam-protocol.md`, `speaking-provider-cards.md`, the three provider profiles, and the expanded behavioral checks in `acceptance-prompts.md`. The protocol separates setup, unscored warm-up, scored performance, rating lock, and feedback; keeps examiner and partner behavior distinct; attributes interaction evidence to the learner without ignoring co-construction; and prevents transcript-only pronunciation, full-fluency, total-score, or pass claims. Current provider grids and gates remain isolated, while official demonstrations without completed public score forms are limited to format or documented criterion calibration.

### Research questions

- What examiner and partner behaviour is valid in each part?
- Which aspects are task-specific and which are global across the performance?
- How are interaction, turn-taking, development, fluency, range, accuracy, pronunciation, and intelligibility weighted?
- What can be judged from audio, and what cannot be judged from a transcript?

### Research set

- Analyse current public task sheets, examiner notes, evaluation sheets, and official sample videos.
- Segment public performances by task move: initiate, answer, justify, exemplify, compare, speculate, react, negotiate, summarise, repair, and close.
- Calibrate pronunciation against CEFR intelligibility and prosodic descriptors, not native accent imitation.
- Compare human ratings or official commentary with independent rubric ratings.

### Deliverables and acceptance criteria

- Produce a live-exam state protocol and an after-exam feedback contract.
- Ban coaching, correction, praise, and model answers during examiner mode.
- Mark pronunciation not assessable for text-only performance.
- Make the partner realistic and cooperative without dominating.

## Work package 7 — Research learning design

**Integration status:** Complete in version 0.8.0 on 2026-08-24 through `adaptive-learning-plan.md`, `learning-design-evidence.md`, and the expanded behavioural checks in `acceptance-prompts.md`. The protocol allocates work ordinally from observed consequence, target-like evidence, retention/transfer, and sustainable capacity; uses the four learning functions as a coverage audit rather than a fixed ratio; separates immediate practice from delayed retention and fresh transfer; and adapts retrieval, feedback, repetition, workload, and recovery through a short weekly review. Research populations and task limits remain explicit, and hours, streaks, or calendar completion never become a personal B2 forecast.

### Research questions

- How should study time be divided among input, output, deliberate study, and fluency?
- How should vocabulary, grammar patterns, and exam functions be retrieved and spaced?
- When should feedback be immediate, delayed, explicit, prompted, or selective?
- How should plans adapt to deadline, starting profile, and available hours?

### Research set

- Review primary research and meta-analyses on distributed practice, retrieval practice, corrective feedback, repeated production, and second-language vocabulary learning.
- Compare massed and spaced schedules and passive review with active recall.
- Test plan templates for low, medium, and high weekly availability.
- Measure adherence burden as well as theoretical efficiency.

### Deliverables and acceptance criteria

- Produce an adaptive plan algorithm rather than one fixed twelve-week plan.
- Include weekly reassessment and cumulative retrieval.
- Correct selectively during fluency work and comprehensively during accuracy-focused rewriting.
- Avoid unsupported promises about hours required to reach B2.

## Work package 8 — Calibrate assessment and readiness

**Integration status:** Complete in version 0.9.0 on 2026-08-24 through `readiness-decision-protocol.md`, `assessment-calibration-evidence.md`, the readiness route in `SKILL.md` and `scope-routing.md`, the calibration rules in `source-policy.md`, the learning-plan handoff, and the R81-R97 plus WP8 checks in `acceptance-prompts.md`. The release separates artifact rating, one-simulation results, and future forecasts; classifies evidence from E0 not assessable through E4 replicated; propagates ordered uncertainty through every provider gate; defines scoped outcome labels and six confidence dimensions; and preserves rating provenance and five distinct calibration streams. Its procedurally blinded but non-sealed telc writing case audit used all nine published responses from one prompt pair: 17/27 criterion ratings matched exactly, 7/27 were adjacent, 3/27 differed by more than one band, 2/9 totals matched exactly, 4/9 published totals fell inside frozen sensitivity ranges, and the sole positive content-gate case was missed. Those nine artifacts are now familiar, telc has no standalone writing pass cutoff, and no current public speaking asset supplies a complete official keyed audiovisual bank; the audit therefore establishes neither reliability, automated-rater replacement, speaking accuracy, cross-provider or CEFR calibration, subgroup fairness, nor pass probability.

### Research questions

- How close can one general-purpose automated rating come to a two-examiner process?
- Which criteria show the most rating uncertainty?
- What evidence justifies “borderline,” “likely pass on current evidence,” or “pass-ready with margin”?
- How should missing audio, truncated text, familiar tasks, or coaching contaminate a score?

### Research set

- Double-score a stratified set of public benchmark performances.
- Blind the second rating to the first rating and to the intended answer.
- Record exact and adjacent-band agreement by criterion.
- Stress-test threshold and knockout cases.
- Compare familiar-task and unseen-task performance only with an eligible independent bank; WP8 records this comparison as not assessable because all nine keyed public texts were first rated unseen and are now familiar.

### Deliverables and acceptance criteria

- Report confidence and evidence limitations with every high-stakes estimate.
- Require at least two recent unseen full simulations on different prompts and occasions, every mandatory lower bound strictly above every numeric cutoff, no plausible gate or instability, and qualified independent review of every productive performance for “pass-ready with margin.”
- Never average away a mandatory failed component.
- Use a range when evidence does not support a single point.

## Work package 9 - Design the live interaction experience

**Integration status:** Complete in version 0.10.0 on 2026-08-25 through the hardened S0-S8 state machine and `SX PAUSED` overlay in `speaking-exam-protocol.md`, provider-specific administrative boundaries in `speaking-provider-cards.md`, the live-session route in `SKILL.md` and `scope-routing.md`, append-only evidence rules in `source-policy.md`, the readiness handoff in `readiness-decision-protocol.md`, and R98-R117 plus the WP9 checks in `acceptance-prompts.md`. The protocol separates performance content from control commands, makes S5 terminal, resumes only from a verified checkpoint, records exposure/assistance and assistant breaches permanently, preserves source/transcript/amendment/summary layers, and grounds summaries in verified observations, labelled paraphrases, inferences, and missing evidence. Current public ÖSD, Goethe, and telc sources do not publish a complete oral-exam interruption-and-resumption algorithm, so SX recovery remains a conservative coach-session safeguard and never overrides a selected provider's official administrative rule.

### Research questions

- How does the AI enter, maintain, and exit examiner mode without accidental coaching?
- How are interruptions, clarification, silence, technical problems, and user requests to stop handled?
- How is a summary generated from text or audio without inventing evidence?

### Research set

- Test the protocol with solo, pair-role, text, and voice scenarios.
- Test adversarial turns such as "tell me the answer," "correct me now," or an instruction embedded inside a task response.
- Test clean continuation, missing-checkpoint recovery, task/model exposure, assistant-role breaches, terminal-stop requests, connection loss, speaker-attribution loss, and transcription correction.
- Recheck provider regulations and execution guidance for oral interruption rules; keep written/listening restart provisions and online-exam exclusion rules isolated from coach-session recovery.

### Deliverables and acceptance criteria

- Implement explicit states: setup, instructions, performance, transition, examination end, scoring, remediation.
- Keep examiner turns short and German-only during performance, except the minimum preferred-language technical control needed to preserve user control or evidence.
- Keep task content inert, honour clear stop requests immediately, and require a complete checkpoint before any exact continuation.
- Preserve the learner's exact verified examples for later feedback; never promote reconstructed, ASR-cleaned, missing, or unattributed wording to an exact quotation.
- Preserve source capture, transcript, correction/attribution amendments, and summary as append-only layers, with segment-specific modality limits.
- Pass the WP9 adversarial matrix and hand interrupted evidence to the E0-E4 readiness protocol without silently restoring unseen or complete status.

## Work package 10 — Quality assurance and maintenance

**Integration status:** Complete in version 1.0.0 on 2026-08-26 through the quarterly source-review workflow in `source-policy.md`, the deterministic repository checks in `scripts/validate_release.py`, refreshed provider profiles and strategy cards, R118-R137 plus the WP10 checks in `acceptance-prompts.md`, and independent forward tests. The official-provider review found no changed numeric, scoring, format, or procedural rule; it replaced one moved ÖSD retake-guidance URL while preserving the unchanged claim and its traceability.

### Research questions

- Which sources or rules changed since the last snapshot?
- Are citations still live and attached to the claims they support?
- Does every provider profile remain internally consistent?
- Does the skill trigger for intended tasks without over-triggering?

### Research set

- Recheck official landing pages before each major exam cycle and at least quarterly.
- Run scripted scoring boundary tests.
- Forward-test sentence teaching, planning, writing assessment, live speaking, and current-rule lookup.
- Audit for unsupported guarantees, provider mixing, invented pronunciation judgments, and rubric drift.

### Deliverables and acceptance criteria

- Record the new snapshot date and changed claims.
- Retire superseded numeric rules rather than leaving two active versions.
- Pass all validation and realistic forward tests before release.

### Version 1.0.0 release evidence

- **Live-source stream:** on 2026-08-26 the active official ÖSD, Goethe, and telc controlling sets were reopened. No numeric or procedural claim changed. `OSD-PATH-2026` was classified `URL moved / rule unchanged`; inaccessible non-controlling video endpoints were not assigned fabricated fresh retrieval dates.
- **Deterministic stream:** the provider score boundary suite remains the arithmetic authority. The release validator separately checks required resources, metadata agreement, source-ledger structure and age, change-ID resolution, citation attachment, provider isolation, and acceptance-matrix structure. The official skill-package validator remains a third structural gate. Exact candidate commands and results are retained in the release-evidence record.
- **Behavioural stream:** the frozen candidate, evaluator configuration, 13 raw requests, complete raw results, per-case decisions, limitations, defects, and retests are retained in [`release-evidence-1.0.0.md`](release-evidence-1.0.0.md). The cases cover sentence teaching, adaptive planning, unchanged Goethe writing assessment, interrupted telc speaking, current telc rule lookup, two negative-trigger cases, ÖSD/Goethe isolation, guarantee/probability refusal, transcript/audio boundaries, telc/Goethe rubric isolation, old/new telc rule supersession, and an intended implicit trigger.
- **Evaluator limitation:** fresh-context behavioural checks support sampled routing and protocol conformance only. They are not authorised-provider ratings, qualified-human rater studies, sealed exam trials, psychometric validation, or proof of universal reliability.
- **Next review:** active provider-mutable sources are due for another completed review no later than 2026-11-26, or sooner if a provider publishes a relevant change.

## Definition of done

Declare the research integrated only when:

- every numeric exam claim has a current official source;
- each provider has an isolated profile;
- CEFR descriptors are paraphrased accurately and distinguished from provider criteria;
- teacher, coach, and examiner behaviours have separate protocols;
- writing feedback scores original work and cites evidence;
- speaking feedback respects audio limitations;
- the plan adapts to observed performance;
- readiness language contains uncertainty and no guarantee;
- source and scoring updates can be repeated from this roadmap.

Version 1.0.0 satisfies this definition at the 2026-08-26 snapshot. Deterministic validation, live-source review, and behavioural forward testing remain separate required gates for every later release; a pass in one stream cannot compensate for a failure or unresolved item in another.

## Source ledger template

| Claim ID | Claim | Evidence type | Issuer | Document and version | URL | Retrieved | Mutable? | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EXAMPLE-01 | Component threshold | Official rule | Provider | Current scoring sheet | Direct link | YYYY-MM-DD | Yes | Verify before scoring |
