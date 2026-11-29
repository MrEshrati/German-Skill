# Coach German

Current version: **2.2.0** ([`VERSION`](VERSION) is the source of truth)

Source snapshot: **2026-11-29**

Release state **Complete** only with the [2.2.0 frozen-candidate attestation](references/release-evidence-2.2.0.md) and successful final checks. This release integrates Continuous Skill Improvement reporting, local analysis and maintainer review with the preserved 2.1.0 practice and coaching workflows. See the [2.1.0 release evidence](references/release-evidence-2.1.0.md), [preserved 2.0.0 evidence](references/release-evidence-2.0.0.md) and [2.2.0 source recheck](references/release-source-review-2.2.0.md). The current snapshot is an integration date; individual source review dates remain unchanged. Official-equivalent TestDaF grading, real learner outcome calibration and guaranteed passing remain outside the supported scope.

Coach German is a research-grounded skill for German learning and academic development toward C1–C2. TestDaF is the primary exam pathway, with **TDN 4 or higher in each of reading, listening, writing, and speaking** as the default preparation target. General advanced objectives, original practice, and provisional activity feedback are available; supported workflows and their delivery/calibration limits are defined below.

## Get started

- [Install the skill](#install) for AI-assisted tutoring, or download the entire repository and open one of the local practice pages listed below in your browser.
- Example requests: “Help me prepare for digital TestDaF”, “Correct this German sentence and explain the grammar”, or “Give me an academic writing exercise and wait for my answer.”
- [Supported capabilities](references/scope-routing.md) · [Limits and safeguards](#limits-and-safeguards) · [Contributing](CONTRIBUTING.md) · [Security and privacy](SECURITY.md) · [License](LICENSE) and [third-party notices](NOTICE.md).

The skill needs a compatible AI environment; a GitHub repository alone is not a running tutor. The bundled offline practice pages can be used separately. Keep learner reports, recordings, certificates and personal study history outside the repository. Review and remove personal data before sharing any examples publicly. The bundled answer keys and coach guides are visible in this public repository; complete original exercises before opening them if you want a fresh attempt.

## Continuous Skill Improvement (development)

After each completed AI-assisted use, Coach German now checks for encountered gaps, outdated information, instruction or teaching weaknesses, and technical/usability limitations. It provides a separate self-improvement Markdown report by default, including `No actionable findings` when no candidate qualifies. The report rates observed evidence and possible improvements, not the learner. It is separate from study-plan and exam-practice reports.

- Example filename: `coach-german-feedback-2.2.0-csi-0123456789abcdef0123456789abcdef.md`. A compatible host creates and delivers the actual file when supported; otherwise the answer includes complete copyable Markdown with the filename. The report records the skill version actually available to the tutor or `unknown`.
- Review the report yourself. If useful, you may choose to share a sanitized report with the maintainer; it is never submitted, uploaded or published automatically. Do not share private learner material. You can say "Don't generate an improvement report for this response" or opt out for the session.
- During timed or examiner-led attempts the report is deferred to a safe completion boundary, never shown mid-exam or allowed to delay a stop. Reports are candidate observations, not proof of defects, independent assessment, or a promise that the model detects every limitation.

See the [reporting protocol](references/self-improvement-protocol.md), [schema 1.0](references/improvement-report-standard.md), [report template](assets/improvement-report-template.md), and [security/privacy guidance](SECURITY.md). The reporting instruction is available in this development version; actual model adherence and file support depend on the AI environment. A separate existing installation must be updated to use the new behavior.

**For maintainers:** Accept reports only when users choose to share them and keep them outside the distributed skill (for example in the ignored `local-private/csi-inbox/` folder). From the repository root:

```sh
python -B scripts/validate_improvement_report.py local-private/csi-inbox
python -B scripts/analyze_improvement_reports.py local-private/csi-inbox --json
```

The [local report tools](references/improvement-report-analysis.md) validate schema 1.0, flag obvious privacy concerns, detect duplicate content and report-ID conflicts, and group candidate findings by scope, category, title and affected resources. They do not execute report content, verify external claims, transmit data or update the skill. Read the analysis and its limitations before deciding on improvements.

Follow the [maintainer workflow](references/improvement-maintenance-workflow.md) to select a group, draft a private Reported case, independently verify it, explicitly approve a plan, implement, test and record an actual stable release. For example, replace `GROUP_ID` with a group from the local analysis:

```sh
python -X utf8 -B scripts/manage_improvement_backlog.py draft GROUP_ID local-private/csi-inbox
python -B scripts/manage_improvement_backlog.py check
```

Drafting prints an unvalidated private case; checking verifies lifecycle structure and gate records, not truth or approval. Keep raw report/group mappings private, and add only explicitly approved sanitized case histories to the [public improvement backlog](references/improvement-backlog.md). No real cases are pre-populated. The [stable release attestation](references/release-evidence-2.2.0.md) records scoped evaluation, not universal runtime adherence or proof of report findings.

## Start here

- For a short tutoring session, use a [guided lesson](references/testdaf-guided-lessons.md) and keep a [study record](assets/testdaf-study-record.md) to resume from the next check.
- For ongoing TestDaF practice, open the [offline study planner](assets/testdaf-study-planner/index.html), add your Kurztraining, Digitaltraining 1 or Papiertraining 1 reports (individual or combined), mark known short tasks, set the reliable minutes and reserve a short form for a later round. Save the learner state to resume and download a Markdown plan to share with your coach.
- In the same planner, set your four minimum TDN targets, exam date and any extra TDN 5 requirement. Transcribe each actual TestDaF result separately, select the recorded profile relevant to your next practice cycle and keep its document reference. [Result interpretation](references/testdaf-result-interpretation.md#offline-target-and-result-journal)
- Use **Lernzyklen und Nachchecks** to record one concrete first-response observation, a repair exercise and a dated later check. Record the actual activity, source familiarity, assistance and evidence when it occurs. The planner fits due steps into your chosen learning day. [Learning cycle guidance](references/testdaf-coaching-path.md#record-repairs-and-delayed-checks-offline)
- For digital or paper TestDaF, start the [four-section coaching path](references/testdaf-coaching-path.md). Use [starter and transfer drills](references/testdaf-starter-drills.md), targeted lessons, an adaptive plan and a four-section progress handoff.
- For a shorter timed round, open [TestDaF Kurztraining](assets/testdaf-mini-run/index.html) from the full local skill folder. Choose A, B or C, then select one section or all four under **Übungsumfang**. Download the report and any first speaking recording. Share the available originals for feedback, and reserve unseen tasks for later. [Manual forms](references/testdaf-mini-rehearsal.md) · [Follow-up lesson](references/testdaf-mini-review.md)
- After Kurztraining, use **Selbstcheck** to compare digital or paper final receptive answers with the evidence, then review the first text and original speaking recording with the matching task guides. Download your updated report with the repair priorities and keep the originals. [Receptive checks](references/testdaf-mini-rehearsal.md#check-the-first-receptive-answers) · [Productive checks](references/testdaf-mini-rehearsal.md#review-the-first-productive-responses)
- For a longer digital rehearsal, use the timed offline pages for all four sections. Download each first-response report and the original speaking recordings for feedback. [Digitaltraining 1](assets/testdaf-digital-practice/start.md) · [Offline reading](assets/testdaf-digital-reading-run/index.html) · [Offline listening](assets/testdaf-digital-listening-run/index.html) · [Offline writing](assets/testdaf-digital-writing-run/index.html) · [Offline speaking](assets/testdaf-digital-speaking-run/index.html)
- Use **Selbstcheck** after the longer digital Lesen or Hören section to review submitted answers by task. The listening note tasks display expected meanings for comparison. [Digital self-check instructions](references/testdaf-digital-practice.md#check-the-first-receptive-responses-offline)
- For a longer paper rehearsal, work through 30 reading items, 25 listening items, one handwritten text and seven recorded answers. Save both transfer versions, your first handwritten pages and the original recordings. [Papiertraining 1](assets/testdaf-paper-practice/start.md) · [Timed Lesen and Hören](assets/testdaf-paper-receptive-run/index.html) · [Timed Schreiben and Sprechen](assets/testdaf-paper-productive-run/index.html) · [Printable answer sheet](assets/testdaf-paper-receptive-run/antwortbogen.html)
- Use **Selbstcheck** after Papiertraining 1 Lesen and Hören to check your final transferred answers. In screen mode, compare the working answers and both P3 versions with what you transferred. In paper mode, have your first answer sheet ready to compare with the key. [Paper self-check instructions](references/testdaf-paper-practice.md#check-the-first-transferred-answers-offline)
- Review your submitted writing under **Schreiben · Selbstcheck** at the end of the writing or paper productive section. Check task fulfilment and language using the first typed or handwritten text, select one repair and download the report again before sharing it with a coach. [Digital](references/testdaf-digital-practice.md#review-the-first-writing-responses-offline) · [Paper](references/testdaf-paper-practice.md#review-the-first-handwritten-text-offline)
- Use **Sprechen · Selbstcheck** after the longer speaking section. Listen to the first browser or external recording, confirm the required inputs, and review each task's content, language and delivery. Choose a short repair and save a time reference for feedback. [Digital](references/testdaf-digital-practice.md#review-the-first-speaking-recordings-offline) · [Paper](references/testdaf-paper-practice.md#review-the-first-speaking-recordings-offline)
- After either longer rehearsal, follow the section links to keep one attempt ID, combine the saved reports and share the originals with the coach. The debrief uses the four sections to select a priority repair and fresh checks. [Combine reports offline](assets/testdaf-rehearsal-review/index.html) · [Four-section debrief](references/testdaf-rehearsal-review.md)
- For Lesen, practise text order, text and graph comparison, or paper P3 evidence checking. Save your A decisions, work on one reading strategy, and use the fresh B passage to check it. [Paired reading tasks](assets/testdaf-reading-transfer/start.md)
- For Hören, choose an original task and follow its playback sequence. Use the paired digital D3/D6 or paper P3 recordings to retest a skill with fresh audio. Digital D4 and D5 in the full bank have animated video and audio-only versions. [Paired listening tasks](assets/testdaf-listening-transfer/start.md) · [Listening practice guide](references/testdaf-listening-audio.md)
- For Schreiben, complete one timed set, use feedback and annotated responses to repair a specific weakness, then check whether it carries over to an unseen set. [Digital and paper writing sets](assets/testdaf-writing-transfer/start.md)
- To practise a specific Sprechen task, choose any of the seven digital or seven paper types. The audio guide includes response cues, both digital source contributions and phase timing. [Speaking audio guide](references/testdaf-speaking-audio.md)
- For source-based Sprechen, try digital D4, digital D6 or paper P6. Record A, use an annotated spoken example to repair a specific move, then record B with fresh inputs. [Paired speaking tasks](assets/testdaf-speaking-transfer/start.md)
- Before a timed rehearsal, use the setup samples to test delayed prompts, listening alongside visible questions, paper transfer and speaking capture on your device. Save the check record before opening your chosen model. [Setup check](references/testdaf-rehearsal-pilot.md) · [Setup record](assets/testdaf-setup/protokoll.md) · [Rehearsal guide](references/testdaf-public-practice.md) · [Digital sheet](assets/testdaf-digital-rehearsal-sheet.md) · [Paper sheet](assets/testdaf-paper-rehearsal-sheet.md)
- For another exam, use [exam selection and practice](references/exam-alternatives.md). It covers the implemented ÖSD, Goethe and telc B2 routes and official-material coaching for telc C1 Hochschule, Goethe C1 and DSH.
- For **telc Deutsch C1 Hochschule**, use the selected official model or begin with an original task. The route covers Lesen, Sprachbausteine, Hören, Schreiben, and partner Sprechen. [Coaching and weekly plan](references/telc-c1-hochschule-coaching.md) · [Learner exercises](assets/telc-c1-hochschule/uebungen.md)
- For **Goethe-Zertifikat C1**, practise the modules you booked. The route covers the current model, both writing genres, the listening play schedule and paired presentation and discussion. [Modular coaching and weekly plan](references/goethe-c1-coaching.md) · [Learner exercises](assets/goethe-c1/uebungen.md)
- For the **DSH**, train the sequence at your exam centre. The coaching route verifies the local model, covers scientific-language transformations and two-hearing notes, and includes source-based writing and examiner conversation. [Coaching and weekly plan](references/dsh-coaching.md) · [Learner exercises](assets/dsh/uebungen.md)
- For sources and maintenance, use the [November research review](references/exam-preparation-research.md). See the [capability table](references/scope-routing.md) for evidence and assessment boundaries. The coach helps you prepare for 4×4 or higher and report evidence by section. The official exam determines TDN.

## C1–C2 and TestDaF upgrade progress

The [upgrade roadmap](references/testdaf-c1-c2-upgrade-roadmap.md) defines eleven milestones, preserving the existing research and requiring validation plus a commit/push checkpoint after each step. Steps 1–2 supplied the source and competence research. Step 3 introduced the renamed entry point, capability-aware routing, separate profile snapshots, prerelease metadata, and version-independent release gates. Step 4 extends advanced grammar, lexical precision, and academic language functions. Step 11 completes the stable 2.0.0 package and its independently recorded release checks.

Step 1 research remains in the [preservation inventory](references/research-preservation-map.md), [dated TestDaF ledger](references/testdaf-source-ledger.md), separate [digital](references/exam-testdaf-digital.md) and [paper](references/exam-testdaf-paper.md) profiles, and [university-language requirement workflow](references/university-language-requirements.md). These support factual guidance; a researched profile alone does not activate an exam workflow.

Step 2's [C1–C2 academic German construct](references/cefr-c1-c2-standard.md), reviewed on 2026-10-06, supplies general objectives, original academic probes, and provisional activity feedback. It keeps the admission target, TDN 5 stretch goals, and broader C2 development separate. It does not certify a whole level or provide calibrated advanced grading.

Step 4 adds [academic language functions](references/academic-language-functions.md) and dated extensions to the [language map](references/language-system-map.md), [lexical contract](references/lexical-entry-contract.md), and [error taxonomy](references/error-taxonomy.md). They teach flexible reformulation, precise frames/collocations, qualification, source attribution, evidence-based argument, data explanation, reference, and register. Original retrieval and fresh-transfer tasks distinguish grammatical acceptability, naturalness, register, and communicative value. Complexity is optional; accurate meaning and usable control guide the next exercise.

Step 5 implements every documented reading type in separate [digital](references/testdaf-reading-digital.md) and [paper](references/testdaf-reading-paper.md) cards. The [reading route](references/reading-strategy-cards.md) links original exercises, withheld evidence keys and advanced diagnostics. Its [reading ledger](references/testdaf-reading-source-ledger.md) keeps Oct-9 sources separate from whole-exam snapshots. Static exercises are uncalibrated training; their accuracy does not become a TDN result.

Step 6 adds all seven digital and three paper listening types, lecture/discussion strategies, selective notes, source/stance diagnosis and ten original task specifications through the [listening route](references/listening-strategy-cards.md). The [media contract](references/listening-media-contract.md) requires usable audio before any auditory-access judgement and keeps private scripts and keys withheld during an unseen attempt. The October checkpoint supplied scripts and text study. The November [listening audio guide](references/testdaf-listening-audio.md) adds the synthetic recordings and phase handoffs. The independently dated [listening ledger](references/testdaf-listening-source-ledger.md) distinguishes inspected text sources from two unresolved official-audio access attempts. No official audio was heard in this review. All 108 deterministic tests, repository validation, official package validation, six sampled cases from two fresh evaluator contexts and the preservation audit passed; [step-6 evidence](references/development-evidence-2.0.0-dev.4.md) records repairs, raw results and limits. The milestone was pushed as `edeade1`.

Step 7 adds separate [digital](references/testdaf-writing-digital.md) and [paper](references/testdaf-writing-paper.md) writing cards, three [original academic writing types](references/academic-writing-practice.md) with graphic/source input, and [advanced feedback](references/advanced-writing-feedback.md). Feedback preserves the unchanged **Original**, then separates **Minimal correction**, **C1/C2-target rewrite**, and **Fresh model**. Coverage, paraphrase, attribution, data denominators, agency and causal limits are checked against the actual supplied sources; missing input limits the judgement. The independent [writing ledger](references/testdaf-writing-source-ledger.md) owns the Oct-10 review. All 129 deterministic tests, repository and official skill-package validation, six sampled cases from two fresh raw-only evaluator contexts, independent fixture/control review and the preservation audit passed. The original SVG was rendered and inspected; official source plots remain visually unverified. [Step-7 evidence](references/development-evidence-2.0.0-dev.5.md) records the final checks, repairs and limits. Public anchors and generated examples are unscored teaching evidence; no official-equivalent TDN rubric, calibrated advanced grade, complete mock or readiness route is activated. The milestone was pushed as af9fd67049491d9d7c6e668f0ae79839afafebf4.

Step 8 adds all seven digital and seven paper speaking types through separate [digital](references/testdaf-speaking-digital.md) and [paper](references/testdaf-speaking-paper.md) cards, [original practice](references/academic-speaking-practice.md), private [stimulus specifications](references/original-speaking-stimuli.md) and [coach guidance](references/academic-speaking-coach-guide.md). The [control contract](references/testdaf-speaking-control.md) keeps fixed fictional cues neutral, locks the unchanged response before teaching, treats stop as terminal, and records capture gaps, exposure, assistance and transcript amendments. TestDaF recorded responses remain separate from actual turn-based C2 interaction. [Advanced feedback](references/advanced-speaking-feedback.md) and the independent [speaking ledger](references/testdaf-speaking-source-ledger.md) retain bounded research and the Oct-11 review. At that checkpoint, original cues and contributions existed as private scripts. The November [speaking audio guide](references/testdaf-speaking-audio.md) links later synthetic recordings. The original learning-space SVG was rendered and inspected. On Oct-12, all 153 final deterministic tests, repository validation, official skill-package validation and the preservation audit passed. Independent review covered all fourteen original types and closed three findings; all six sampled raw-only behavioral cases from two fresh generator contexts were root-assessed PASS within their recorded limits. [Step-8 evidence](references/development-evidence-2.0.0-dev.6.md) records check chronology, raw cases, repairs and limits. Step 8 was pushed as `87abb722cb3c4f11245808382e67d124b7487da3`.

Step 9 adds dedicated [adaptive TestDaF/C1–C2 plans](references/testdaf-c1-c2-adaptive-plan.md) through the shared P0–P8 protocol, with [five worked examples](references/testdaf-c1-c2-plan-examples.md). Plans keep four separate section targets, preserve higher admission requirements, distinguish elective TDN 5 and broader C2 goals, and fit core work to reliable capacity. Missing evidence leads to a diagnostic cycle; later phases depend on fresh performance. The [advanced learning-design supplement](references/advanced-learning-design-evidence.md) and [planning ledger](references/testdaf-plan-source-ledger.md) record three full article-text inspections and two partial discovery records, reviewed on Oct-12. Earlier research and retrieval dates remain intact. All 182 tests, repository/package validation, independent planning/code review, six sampled behavioral cases and preservation checks passed on Oct-12. Step 9 was pushed as `07d78c23cfabd5c842165c0280ce03a9c036595e`; [step-9 evidence](references/development-evidence-2.0.0-dev.7.md) retains raw outputs, chronology and limits.

Step 10 adds [recorded-result interpretation](references/testdaf-result-interpretation.md) and an independent checker, separate digital/paper [mock orchestration](references/testdaf-mock-protocol.md), additive [readiness/calibration guidance](references/assessment-calibration-evidence.md) and a dated [university comparison](references/testdaf-requirement-comparison.md). Three new ledgers own Oct-12 inspections; Oct-13 is the integration date. All 236 tests, repository/package validation, scoped independent review, six root-assessed sampled coaching responses and preservation checks passed. Result arithmetic does not grade practice, authenticate certificates or predict a pass. Complete mock execution remains conditional on actual complete materials/media/capture. [Step-10 evidence](references/development-evidence-2.0.0-dev.8.md) records actual outcomes, repairs and limits. This checked development checkpoint precedes its commit/push; Step 11 remains the stable-release milestone.

## Preserved B2 workflows

The skill is designed to:

- route learning, practice, simulation, and assessment requests to the appropriate workflow;
- explain grammar, vocabulary, usage, pronunciation, and regional standard variation;
- map A1-A2 prerequisites, B1 automation, and B2 expansion while distinguishing recognition, controlled production, available production, and timed control;
- produce complete sense-specific noun and verb entries with morphology, valency, case/preposition, register/region, collocations, and original examples;
- correct sentences and writing with rule-based explanations and targeted follow-up practice;
- classify observable errors before testing knowledge, retrieval, timed-control, distribution, or transfer hypotheses;
- diagnose reading, listening, writing, speaking, grammar, vocabulary, and pronunciation separately;
- build evidence-responsive A1-to-B2 study plans with ordinal priorities, a reliable core and removable optional work, cumulative retrieval, feedback by mode, fresh transfer checks, weekly reassessment, and disruption recovery;
- teach task-specific reading and listening strategies with proposition-level evidence, explicit distractor rejection, and provider-accurate plays, preview, timing, response, and transfer rules;
- diagnose receptive errors through an evidence ladder that separates task rules, input access, language parsing, discourse/inference, option mapping, timed control, response recording, and novel transfer;
- evaluate unchanged writing through a fixed preserve/count/prompt-map/gate/criterion-evidence sequence against CEFR B2 or one verified provider rubric;
- keep the original score separate from a minimal correction, disclosed B2 upgrade, fresh model, targeted drills, and unseen transfer evidence;
- run interruption-safe examiner-style speaking simulations with one guarded state machine, unscored warm-ups, neutral examiner conduct, realistic non-dominating partner behaviour, explicit task transitions, immediate stop handling, verified pause checkpoints, and feedback only after the performance is locked;
- assess complete speaking performances with isolated ÖSD, Goethe, or telc grids while separating text-visible interaction/language evidence from audio-dependent pronunciation, prosody, intelligibility, and full-fluency evidence;
- preserve live speaking evidence as append-only source, transcript, amendment, and grounded-summary layers, with permanent exposure/assistance records and segment-specific voice/text limits;
- report readiness with E0-E4 evidence eligibility, criterion ranges, provider-specific gates, scoped decision labels, and separate confidence dimensions; and
- maintain releases through a repeatable gate that records changed and explicitly unchanged claims, retires superseded rules, validates repository invariants offline, reruns scoring and package checks, and requires independent behavioural forward tests.

The stable 1.0.0 baseline integrated Work Packages 0–10. Its B2 protocols, provider profiles, scorer behaviour, calibration limits, and frozen release attestation are preserved. Development routing makes their scope explicit so that those workflows cannot silently become TestDaF or C2 workflows. Source, deterministic, package, and independent behavioural evidence remain separate required streams.

## Limits and safeguards

- This is an educational coaching tool, not an official examination service. It cannot issue a certificate, official score, or guaranteed pass prediction.
- TestDaF digital/paper and the secondary B2 providers have separate formats, timing, scoring, aids, and result rules.
- TestDaF TDN 5 is not a C2 certificate; broader C2 development is optional for the admission target.
- Mutable exam facts must be checked against current official provider material before high-stakes use.
- A transcript cannot support pronunciation, prosody, sound-based intelligibility, actual timing/pauses/overlap, a complete fluency rating, or a full provider speaking result; usable audio and all scored tasks are required.
- Listening scripts, URLs and transcripts do not prove hearing or auditory control. Record actual input, plays, aids and exposure; label text-only work as text study. The [original listening recordings](references/testdaf-listening-audio.md) support formative practice with declared plays and timing.
- Writing feedback requires the complete prompt and readable source input for source-fidelity and coverage judgements. Corrections, assisted rewrites and models remain separate from the unchanged response; improved revision does not establish fresh unaided or timed transfer.
- TestDaF speaking uses verified recorded-response phases and fixed fictional cues. Actual reviewed cue/source input and usable learner audio support only the observations they expose; specifications and text rehearsal cannot establish hearing, sound control or a productive TDN result. Stop/recovery controls are coaching safeguards and do not override examination administration.
- Live-session transcripts and summaries are derived layers: they never silently replace source audio, typed turns, earlier transcripts, speaker attribution, or a recorded gap.
- Pause/checkpoint recovery is a conservative coaching safeguard, not a claim that ÖSD, Goethe, or telc permits a real interrupted oral examination to resume; the selected provider's current administrative rules control.
- Generated assessment is provisional. Consequential productive ratings preserve unsupported ranges and call for genuinely independent qualified human review; one general-purpose automated rating is not an authorised provider result.
- Study hours, teaching-unit estimates, app streaks, flashcard scores, and calendar completion do not establish a personal B2 date or guaranteed result.
- The skill uses public sample material or original practice material. It does not reproduce confidential, leaked, or substantial copyrighted exam content.
- General academic C1/C2 objectives, original practice and provisional activity feedback are available. TestDaF result comparison, conditional mock orchestration and evidence/gap readiness are implemented as listed in the capability table. Full delivery requires reviewed materials/media/capture; official-equivalent productive grading and pass forecasts remain unavailable. B2 simulation/scoring retains its documented variants; other certificate exams need separate implemented profiles.

Step 11 completes the stable package, rechecks controlling official text, preserves historical research and strengthens task-answer withholding. The [TestDaF review](references/release-source-review-2.0.0-testdaf.md), [B2 review](references/release-source-review-2.0.0-b2.md) and [independent static audit](references/release-independent-review-2.0.0.json) remain separate from fresh frozen-candidate behavior. All 238 tests, repository/package checks and affected fresh retests passed; the [release evidence](references/release-evidence-2.0.0.md) retains original failures, repairs, retests and limits.

## Install

Clone or copy the repository into a discoverable Codex skills directory:

```text
$CODEX_HOME/skills/coach-german
```

If `CODEX_HOME` is not set, use:

```text
~/.codex/skills/coach-german
```

The installed directory must contain `SKILL.md` at its root. Start a new Codex session after installation so discovery can refresh. Invoke it with `$coach-german`, or ask a matching German-learning question and allow normal skill selection.

When replacing an installed 1.0.0 copy, install under the new name and remove or rename the old discoverable `coach-german-b2` copy to avoid two competing skills. Keep any archived copy outside the discoverable skills directory. `$coach-german-b2` is not an alias for the renamed skill. This repository change does not automatically update a separate local installation.

## Repository layout

```text
German-Skill/
├── SKILL.md                 Skill entry point, routing, and operating contract
├── README.md                GitHub overview, status, and public version history
├── VERSION                  Canonical current version
├── references/              Mode-specific guidance, source records, and version ledger
│   ├── scope-routing.md      Work Package 0 routing and input rules
│   ├── acceptance-prompts.md Behavioral routing and boundary checks
│   ├── source-policy.md      Source hierarchy, freshness, and claim labels
│   ├── version-ledger.md     Internal release and source-change record
│   ├── research-roadmap.md   Work packages, research rules, and definition of done
│   ├── cefr-b2-standard.md   Work Package 1 CEFR B2 construct
│   ├── cefr-c1-c2-standard.md Advanced academic objectives and activity evidence
│   ├── testdaf-c1-c2-upgrade-roadmap.md Current upgrade milestones
│   ├── testdaf-source-ledger.md Separately dated official TestDaF evidence
│   ├── exam-testdaf-digital.md Digital factual profile and current conditional workflow links
│   ├── exam-testdaf-paper.md Paper factual profile and current conditional workflow links
│   ├── university-language-requirements.md Current institutional verification workflow
│   ├── research-preservation-map.md Historical inventory and applicability decisions
│   ├── exam-osd-zb2.md       Work Package 2 ÖSD ZB2 profile
│   ├── exam-goethe-b2.md     Work Package 2 Goethe-Zertifikat B2 profile
│   ├── exam-telc-b2.md       Work Package 2 telc Deutsch B2 profile
│   ├── language-system-map.md Work Package 3 prerequisite and B2 expansion map
│   ├── lexical-entry-contract.md Sense-specific noun, verb, valency, and collocation rules
│   ├── error-taxonomy.md      Observable error diagnosis and control-state testing
│   ├── reading-strategy-cards.md Work Package 4 task-specific reading procedures
│   ├── listening-strategy-cards.md Work Package 4 task-specific listening procedures
│   ├── testdaf-listening-source-ledger.md Independently dated listening source/access records
│   ├── testdaf-listening-digital.md Seven digital listening types and sample conditions
│   ├── testdaf-listening-paper.md Three paper listening types and transfer controls
│   ├── listening-media-contract.md Actual-input, recording and text-study boundaries
│   ├── academic-listening-practice.md Original learner task specifications
│   ├── testdaf-listening-audio.md Ten original listening stimuli with phased delivery
│   ├── original-listening-stimuli.md Private scripts for the original listening bank
│   ├── academic-listening-keys.md Private text-grounded keys and evidence
│   ├── receptive-diagnostics.md Shared receptive evidence ladder and diagnostic tree
│   ├── writing-provider-cards.md Work Package 5 isolated provider tasks, rubrics, gates, and sample limits
│   ├── writing-evaluation-protocol.md Evidence, B2 scoring, formative feedback and separate artifacts
│   ├── testdaf-writing-source-ledger.md Independently dated writing sources and public-anchor limits
│   ├── testdaf-writing-digital.md Digital argument and text/graphic synthesis cards
│   ├── testdaf-writing-paper.md Paper source-supported graph/argument card
│   ├── advanced-writing-feedback.md Source fidelity, C1/C2-target revision and bounded feedback research
│   ├── academic-writing-practice.md Three original writing types with complete source input
│   ├── academic-writing-coach-guide.md Separate formative review guidance and teaching examples
│   ├── speaking-provider-cards.md WP6/WP9 tasks, roles, grids, gates, samples, and interruption boundaries
│   ├── speaking-exam-protocol.md WP6/WP9 stateful simulation, recovery, evidence, assessment, and feedback
│   ├── testdaf-speaking-source-ledger.md Independent speaking source/access records and public-anchor limits
│   ├── testdaf-speaking-digital.md Seven digital recorded-response types and sampled phase controls
│   ├── testdaf-speaking-paper.md Seven paper recorded-response functions and model-specific phases
│   ├── testdaf-speaking-control.md Guarded attempt phases, terminal stop and evidence provenance
│   ├── academic-speaking-practice.md Fourteen original learner tasks with declared input conditions
│   ├── testdaf-speaking-audio.md  Phase timing and audio for all fourteen speaking tasks
│   ├── original-speaking-stimuli.md Private scripts for the original cues and contributions
│   ├── academic-speaking-coach-guide.md Private formative review guidance
│   ├── advanced-speaking-feedback.md Academic oral functions and bounded feedback/transfer research
│   ├── adaptive-learning-plan.md Work Package 7 adaptive planning, retrieval, feedback, reassessment, and recovery
│   ├── testdaf-c1-c2-adaptive-plan.md Dedicated advanced P0–P8 application and four-section targets
│   ├── testdaf-c1-c2-plan-examples.md Five feasible fictional core/optional study plans
│   ├── advanced-learning-design-evidence.md Advanced applicability and bounded planning research
│   ├── testdaf-plan-source-ledger.md Independent planning research and access records
│   ├── testdaf-result-interpretation.md Recorded result/provenance interpretation
│   ├── testdaf-result-source-ledger.md Independent result/certificate source review
│   ├── testdaf-mock-protocol.md Conditional full-inventory orchestration
│   ├── testdaf-mock-source-ledger.md Independent mock format/conduct sources
│   ├── testdaf-readiness-source-ledger.md Advanced readiness/calibration source review
│   ├── testdaf-requirement-comparison.md Dated institutional worked comparison
│   ├── learning-design-evidence.md Bounded research cards for allocation, spacing, feedback, repetition, and adherence
│   ├── readiness-decision-protocol.md Work Package 8 evidence classes, ranges, labels, confidence, and audit trail
│   ├── assessment-calibration-evidence.md Work Package 8 research cards, public benchmark limits, and bounded telc audit
│   └── release-evidence-1.0.0.md Frozen-candidate prompts, raw results, gate outputs, limits, and Git provenance
├── scripts/
│   ├── score_b2.py           Deterministic provider pass checks
│   └── validate_release.py   Offline metadata, routed-resource, ledger/freshness, provider-isolation, and acceptance checks
└── tests/
    ├── test_score_b2.py      Scoring boundary and input-validation tests
    └── test_validate_release.py Release-validator baseline and mutation/failure-mode tests
```

Additional focused references and deterministic scripts are added only when their work package provides a concrete need for them.

## Roadmap status

| Work package | Version | Status on 2026-08-26 | Outcome |
| --- | --- | --- | --- |
| WP0 — Scope, user cases, and version control | 0.1.0 | Complete | Mode routing, input requirements, defaults, safe fallbacks, provider separation, and version tracking |
| WP1 — Define the B2 construct | 0.2.0 | Complete | CEFR-aligned reception, production, interaction, mediation, strategies, competence, permitted imperfection, and B1/B2/upper-B2/C1 boundary guidance |
| WP2 — Map each exam provider | 0.3.0 | Complete | Isolated ÖSD, Goethe, and telc task/scoring profiles, source conflict records, and tested pass algorithms |
| WP3 — Build the A1-to-B2 German language map | 0.4.0 | Complete | Curriculum-labelled prerequisite/B2 expansion maps, sense-specific lexical entries, pluricentric safeguards, and error/control diagnosis |
| WP4 — Research reading and listening performance | 0.5.0 | Complete | Provider/task strategy cards, proposition-level answer rationales, distractor taxonomy, paper/digital procedure boundaries, and evidence-graded receptive diagnosis |
| WP5 — Research writing instruction and scoring | 0.6.0 | Complete | Unchanged-response evidence contract, transparent count/prompt map, isolated rubric/gate cards, criterion justification, correction/model separation, calibration limits, and novel transfer checks |
| WP6 — Research speaking, interaction, and pronunciation | 0.7.0 | Complete | Stateful live-exam and after-feedback protocol, examiner/partner controls, interaction attribution, intelligibility-focused phonology, audio/transcript boundaries, isolated provider grids/gates, and honest public-sample limits |
| WP7 — Research learning design | 0.8.0 | Complete | P0-P8 adaptive planning, ordinal risk/capacity decisions, four-function coverage audit, performance-responsive cumulative retrieval, feedback by mode, repeated-production transfer checks, short weekly reassessment, and adherence-aware recovery without hours-to-B2 promises |
| WP8 — Calibrate assessment and readiness | 0.9.0 | Complete | Artifact/simulation/forecast separation, E0-E4 eligibility, contamination controls, range/gate propagation, scoped decision labels, confidence caps, independent-rating provenance, five calibration streams, and a bounded procedurally blinded telc writing audit |
| WP9 — Design the live interaction experience | 0.10.0 | Complete | Guarded live states and roles, content/control separation, clear stop, checkpoint recovery, append-only transcript provenance, grounded summaries, mixed-modality limits, provider administrative boundaries, readiness handoff, and adversarial checks |
| WP10 — Quality assurance and maintenance | 1.0.0 | Complete | Repeatable live-source refresh, offline release validation with mutation tests, separate scoring/package gates, independent behavioural forward tests, release-stop rules, and a 92-day maximum review interval |

See [`references/research-roadmap.md`](references/research-roadmap.md) for research questions, acceptance criteria, and the full definition of done.

The frozen-candidate configuration, raw forward-test requests/results, gates, limitations, and publication provenance for the preserved stable release remain in [`references/release-evidence-1.0.0.md`](references/release-evidence-1.0.0.md). That record does not attest the development version's advanced routes.

## Source freshness

The original 2.0.0 integration snapshot was **2026-10-13**. Sources retain their independent dates: B2 controlling-text profiles and calculator **2026-11-21** (historical research baseline **2026-08-26**), whole-exam TestDaF **2026-10-05**, and the advanced construct **2026-10-06**. Step-4 language sources have separate **2026-10-08** records, including disclosed access limits; reading and listening each own a separate **2026-10-09** review. Listening has 25 records: 23 successful text inspections (19 official, three full research sources and one partial research source) plus two unresolved media-access attempts. These records do not attest audio playback, live interface testing or advanced listening calibration. Writing owns a separate **2026-10-10** source review, with mutable writing-source review due by **2027-01-10**. Its current guidance, fixed public models, unscored anchors and bounded feedback research remain distinct. Speaking owns an independent **2026-10-11** review and **2027-01-11** mutable-source deadline; its text/visual inspections do not attest hearing or original recording production. Planning research owns an independent **2026-10-12** inspection: three full article-text records and two partial discovery records. Reusing fixed research does not create a provider-source expiry or refresh earlier findings. The [profile registry and ledgers](references/version-ledger.md) preserve those boundaries; renaming the skill does not refresh research or prove transfer to advanced learners. Existing grammar, lexical, orthographic, diagnostic, learning-design, and calibration sources keep their original populations, tasks, conditions, dates, and limitations. The new construct is grounded in Council of Europe sources. Mutable facts require direct verification for consequential use.

The independent [result](references/testdaf-result-source-ledger.md), [mock](references/testdaf-mock-source-ledger.md) and [readiness](references/testdaf-readiness-source-ledger.md) ledgers own Oct-12 reviews: 29 records, 28 Active and one Unresolved. Their mutable-source deadline is 2027-01-12. Illustrative certificate images, historical rater research and inspected text do not establish authentication, current productive calibration or delivered media. University acceptance requires current programme/category/stage verification.

The [B2 source review](references/b2-source-review-2026-11-21.md) checked current provider rules, score sheets and practice downloads on **2026-11-21**. The existing calculators match the current criteria. The [exam practice guide](references/exam-alternatives.md) now points to the correct Goethe adult or youth model, ÖSD subtest material and telc booklet/audio pair. Review active B2 sources by **2027-02-21**, or sooner after a provider change.

Before stating current task counts, timing, point scales, word limits, permitted aids, pass thresholds, or retake rules:

1. check the official provider landing page and controlling documents when current web access is available;
2. compare the result with the selected bundled provider profile and record any changed claim in `references/version-ledger.md`; and
3. if live verification is unavailable, name the profile's snapshot date and limitation, and avoid an official-result claim.

Source or scoring changes must replace superseded active claims rather than leaving conflicting versions in force.

## Versioning and release policy

This project follows Semantic Versioning. The 0.x releases were the integration series, with each completed work package advancing the minor version. Version 1.0.0 declares the documented supported scope, mode routes, provider isolation, evidence and safety boundaries, required resource paths, and release gate to be the stable public contract. It does not make mutable exam rules timeless or convert provisional coaching and assessment into an official service.

The 2.x development series uses prereleases beginning with `2.0.0-dev.1`. Its integration date is separate from each profile's source snapshot. Development versions still enforce resource, source, freshness, and legacy-regression checks; stable candidates and completed releases additionally require frozen evidence for all four gate streams. Neither a higher major version nor `Candidate` status bypasses those gates.

- **MAJOR** (`X.0.0`) for incompatible changes to the stable public behaviour, routing contract, supported scope, evidence boundaries, or required resource structure;
- **MINOR** (`X.Y.0`) for backward-compatible material capabilities, new provider coverage, or substantial new workflows; and
- **PATCH** (`X.Y.Z`, changing only `Z`) for backward-compatible corrections, source refreshes, calculation fixes, and instruction clarifications.

[`VERSION`](VERSION) is the single source of truth and contains exactly one SemVer value. Every material enhancement must bump that value. In the same release change, maintainers must also update:

- the current-version line, roadmap status, and version history in this README;
- `references/version-ledger.md`, including the source snapshot and changed claims; and
- any release notes or Git tag that a maintainer chooses to publish.

The three required records—`VERSION`, README, and version ledger—must agree before a release is considered complete. If a Git tag is published, it must use `vX.Y.Z`, match the same version, and be created only after the acceptance checks pass.

## Version history

| Version | Date | State | Summary |
| --- | --- | --- | --- |
| 2.2.0 | 2026-11-29 | Stable | Integrates schema-1.0 reporting, local intake, human-reviewed case tracking and scoped stable-release evaluation; attestation and final CI required |
| 2.2.0-dev.3 | 2026-11-29 | Development | Adds human-supervised private case drafting, evidence and approval gates, append-only lifecycle records, sanitized public backlog and read-only checker; stable validation pending |
| 2.2.0-dev.2 | 2026-11-29 | Development | Adds local schema-1.0 validation, bounded privacy flags, conflict/duplicate handling, conservative version-aware candidate grouping and manual similarity suggestions; maintenance workflow pending |
| 2.2.0-dev.1 | 2026-11-29 | Development | Activates schema-1.0 per-use improvement reporting with evidence, privacy, optional sharing, host-file fallback and exam/stop guards; maintainer import and stable evaluation pending |
| 2.1.0 | 2026-11-27 | Complete | Stable four-section tutoring, local original rehearsals and self-checks, evidence-based study planning and selected secondary C1/DSH coaching; bounded by the release evidence |
| 2.1.0-dev.41 | 2026-11-27 | Development | Adds dated learning cycles, budgeted repairs, scheduled follow-up checks and the learner's original-response reference history |
| 2.1.0-dev.40 | 2026-11-26 | Development | Adds four-section TDN targets, a separate recorded-result journal and result-informed priorities to the offline study planner |
| 2.1.0-dev.39 | 2026-11-26 | Development | Extends study planning to individual and combined longer rehearsal reports with task states, self-priorities and original-file references |
| 2.1.0-dev.38 | 2026-11-26 | Development | Adds the offline Kurztraining study planner with report import, exposure tracking, time budgets, reserved forms and a portable coaching handoff |
| 2.1.0-dev.37 | 2026-11-26 | Development | Adds paper-style receptive review and guided writing and speaking reviews for all three Kurztraining forms |
| 2.1.0-dev.36 | 2026-11-26 | Development | Adds guided self-review of all fourteen longer rehearsal speaking tasks, original-audio confirmation and time-located repair priorities |
| 2.1.0-dev.35 | 2026-11-26 | Development | Adds self-review of all three longer rehearsal writing tasks, short repair exercises and a learner-recorded priority |
| 2.1.0-dev.34 | 2026-11-25 | Development | Adds offline review for the six Papiertraining 1 reading and listening tasks, including both P3 working versions and final answer transfer |
| 2.1.0-dev.33 | 2026-11-25 | Development | Adds offline review for the fourteen Digitaltraining 1 reading and listening tasks, including ordered links, placements and notes |
| 2.1.0-dev.32 | 2026-11-25 | Development | Adds an offline Kurztraining self-check for frozen digital Lesen and Hören answers with evidence and key exposure |
| 2.1.0-dev.31 | 2026-11-25 | Development | Adds host-specific DSH tutoring, a worked Heidelberg model, local delivery differences, and five original exercises |
| 2.1.0-dev.30 | 2026-11-23 | Development | Adds Goethe C1 module tutoring with the current model, original exercises and a weekly practice plan |
| 2.1.0-dev.29 | 2026-11-23 | Development | Adds a dedicated telc C1 Hochschule route with verified model access, original exercises and a weekly practice plan |
| 2.1.0-dev.28 | 2026-11-23 | Development | Adds Kurztraining Form C with four fresh tasks, two German recordings and task-specific tutoring |
| 2.1.0-dev.27 | 2026-11-22 | Development | Adds single-section Kurztraining for independent checks and a task selection guide after the rehearsal debrief |
| 2.1.0-dev.26 | 2026-11-22 | Development | Links TestDaF sections by attempt ID and adds an offline combined report and four-section coaching review |
| 2.1.0-dev.25 | 2026-11-22 | Development | Adds handwritten writing and seven recorded speaking tasks, completing offline delivery for the four Papiertraining 1 sections |
| 2.1.0-dev.24 | 2026-11-22 | Development | Adds offline paper reading and listening with separate transfer, both P3 passes and a printable answer sheet |
| 2.1.0-dev.23 | 2026-11-22 | Development | Adds all seven Digitaltraining 1 speaking tasks with local recording, completing browser delivery of the four original sections |
| 2.1.0-dev.22 | 2026-11-22 | Development | Adds both timed Digitaltraining 1 writing tasks with draft checkpoints and unchanged first-text exports |
| 2.1.0-dev.21 | 2026-11-22 | Development | Adds all seven timed Digitaltraining 1 reading tasks with first-response export and graph fallback |
| 2.1.0-dev.20 | 2026-11-22 | Development | Adds an offline runner for all seven Digitaltraining 1 listening tasks and exports first responses with playback evidence |
| 2.1.0-dev.19 | 2026-11-22 | Development | Turns a short TestDaF report into four-section feedback, a targeted repair and a fresh practice check |
| 2.1.0-dev.18 | 2026-11-21 | Development | Adds local browser speaking capture, replay and download, with partial recording evidence and external-device fallback |
| 2.1.0-dev.17 | 2026-11-21 | Development | Adds the offline runner for both four-section mini forms with timed reveals, paper transfer practice and a first-response report |
| 2.1.0-dev.16 | 2026-11-21 | Development | Updates official Goethe, ÖSD and telc B2 practice routes and verifies current scoring and delivery rules |
| 2.1.0-dev.15 | 2026-11-20 | Development | Adds six timed listening tasks and recordings for digital D3/D6 and paper P3, with separate summary reveals and paper transfer practice |
| 2.1.0-dev.14 | 2026-11-20 | Development | Adds six timed reading tasks for digital D2, digital D7 and paper P3, with two graphs, a paper transfer sheet and source-based explanations |
| 2.1.0-dev.13 | 2026-11-19 | Development | Adds six source-based speaking tasks, four new graphs and thirteen German clips for digital D4, digital D6 and paper P6 |
| 2.1.0-dev.12 | 2026-11-19 | Development | Adds six timed writing tasks, four original graphs and three annotated responses for a first attempt, focused repair and independent transfer |
| 2.1.0-dev.11 | 2026-11-19 | Development | Adds original animated D4 and D5 listening videos, integrates them as defaults in Digitaltraining 1 and verifies their packaged files |
| 2.1.0-dev.10 | 2026-11-18 | Development | Adds format-specific setup samples and a handoff record, and clarifies how to keep listening tasks visible and capture the first speaking response |
| 2.1.0-dev.9 | 2026-11-18 | Development | Checks nested learner pages, image links, section anchors and published recording checksums, with regressions for missing or changed materials |
| 2.1.0-dev.8 | 2026-11-18 | Development | Adds guided lessons for all four sections, two starter listening recordings and a study record for continuity and weekly planning |
| 2.1.0-dev.7 | 2026-11-18 | Development | Adds Digitaltraining 1 with seven new reading tasks, two new writing tasks and staged digital listening and speaking practice |
| 2.1.0-dev.6 | 2026-11-17 | Development | Adds Papiertraining 1 with a new 30-item reading booklet, original handwriting task, answer transfer and existing local audio for the paper listening and speaking tasks |
| 2.1.0-dev.5 | 2026-11-17 | Development | Adds ten original listening stimuli, two separate voice introduction clips and phased digital/paper delivery |
| 2.1.0-dev.4 | 2026-11-16 | Development | Bundles all fourteen original speaking cues and both digital source contributions, with a timed delivery guide and missing-audio checks |
| 2.1.0-dev.3 | 2026-11-16 | Development | Two short four-section practice forms, locally rendered listening and speaking audio, and validation for links in learner materials |
| 2.1.0-dev.2 | 2026-11-16 | Development | Adds a four-section setup check, original equipment test audio and a pre-rehearsal handoff |
| 2.1.0-dev.1 | 2026-11-16 | Development | Four-section tutoring, starter and transfer drills, public-model rehearsal with response sheets and sampled player checks for all media, current research and selected C1/DSH coaching |
| 2.0.0 | 2026-10-13 | Complete | Stable TestDaF-first/C1–C2 package; final checks completed Oct14, original research preserved, current source comparison, 238 tests and bounded independent retests; no official-equivalent productive TDN or pass forecast |
| 2.0.0-dev.8 | 2026-10-13 | Development | Independent TestDaF recorded-result checker, partial/combined provenance, conditional integrated mock orchestration, evidence/gap readiness and bounded calibration review, dated university comparison; 236 tests and scoped checks passed; no productive TDN grading or pass forecast |
| 2.0.0-dev.7 | 2026-10-12 | Development | Dedicated adaptive TestDaF/C1–C2 plans, four separate section records and mandatory/elective target distinctions, feasible schedules and recovery, five examples and bounded planning research; 182 tests, repository/package validation, independent review, six bounded behavioral cases and preservation checks passed; no result checker, complete faithful mock or readiness activation |
| 2.0.0-dev.6 | 2026-10-11 | Development | All digital/paper speaking types, fourteen original task/cue/source specifications, guarded recorded-response practice and formative feedback, separate C2 interaction and audio/text boundaries, independent speaking review and structural coverage checks; 153 final tests, repository/package validation, six bounded behavioral cases and preservation checks passed on Oct-12; recordings unproduced; no productive TDN grading, mocks or readiness activation |
| 2.0.0-dev.5 | 2026-10-10 | Development | Separate digital/paper writing strategies, three original source/graphic writing types, formative source-fidelity and C1/C2 feedback, separate Original/Minimal correction/C1/C2-target rewrite/Fresh model, independently dated writing review and structural coverage checks; 129 tests and bounded milestone checks passed; no productive TDN grading, mocks or readiness activation |
| 2.0.0-dev.4 | 2026-10-09 | Development | All digital/paper listening types, original task/script/key specifications, actual-audio and explicit text-study routes, advanced note/source/stance diagnostics, separate listening review and structural media/coverage checks; 108 tests and bounded milestone checks passed; recordings unrendered |
| 2.0.0-dev.3 | 2026-10-09 | Development | All digital/paper TestDaF reading types, original practice/evidence keys, advanced reading research/diagnosis, separate reading review and structural coverage checks; remaining modalities/mocks/grading/readiness pending |
| 2.0.0-dev.2 | 2026-10-08 | Development | Advanced grammar/lexical/error extensions and academic language functions; source-limited original practice, minimal repair, targeted retrieval and fresh transfer; preserved historical research and provider boundaries |
| 2.0.0-dev.1 | 2026-10-07 | Development | TestDaF-first identity and capability-aware routing; general advanced construct/practice/feedback; retained B2 workflows; independent source snapshots; prerelease and version-independent release validation |
| 1.0.0 | 2026-08-26 | Complete | First stable contract; Work Packages 0-10 complete; repeatable source-review and release-stop workflow; active provider sets rechecked with no rule change and one moved ÖSD URL; offline release validator and mutation tests; separate scoring/package gates; independent behavioural forward tests; 92-day review gate |
| 0.10.0 | 2026-08-25 | Complete | Work Package 9: interruption-safe live speaking; guarded state transitions and roles; clear stop and checkpoint recovery; provider-specific interruption boundaries; append-only source/transcript/amendment/summary provenance; grounded summaries; mixed-modality and readiness limits; adversarial behavioural checks |
| 0.9.0 | 2026-08-24 | Complete | Work Package 8: evidence-bounded readiness decisions; E0-E4 eligibility and contamination controls; criterion-range and provider-gate propagation; scoped labels and confidence caps; independent-rating provenance; five calibration streams; procedurally blinded, non-sealed nine-response telc writing case audit; adversarial behavioural checks |
| 0.8.0 | 2026-08-24 | Complete | Work Package 7: adaptive P0-P8 planning; ordinal priority and capacity tiers; four-function coverage without a fixed ratio; cumulative performance-responsive retrieval; mode-specific feedback; repetition/transfer boundaries; weekly reassessment; adherence-aware recovery; hours-to-B2 safeguards; behavioural checks |
| 0.7.0 | 2026-08-23 | Complete | Work Package 6: stateful speaking simulation and assessment; examiner/partner role controls; interaction attribution; pronunciation, intelligibility, and audio-evidence safeguards; exact isolated ÖSD, Goethe, and telc grids/gates; public-video calibration boundaries; behavioural checks |
| 0.6.0 | 2026-08-22 | Complete | Work Package 5: fixed original-evidence writing sequence; exact isolated ÖSD, Goethe, and telc rubric/gate cards; criterion-specific score justification; correction/upgrade/model separation; public-sample calibration boundaries; targeted drills and novel transfer checks |
| 0.5.0 | 2026-08-22 | Complete | Work Package 4: reading and listening strategy cards for every documented provider task; evidence/distractor proof contract; paper/digital, play, preview, note, timing, and transfer controls; shared diagnostic tree and novel-transfer checks |
| 0.4.0 | 2026-08-19 | Complete | Work Package 3: A1-to-B2 prerequisite and expansion map; lexical/valency entry contract; error taxonomy; pluricentric German and current orthography safeguards; control-state acceptance checks |
| 0.3.0 | 2026-08-19 | Complete | Work Package 2: isolated ÖSD ZB2, Goethe-Zertifikat B2, and telc Deutsch B2 profiles; current source/conflict ledgers; deterministic pass algorithms; and boundary tests |
| 0.2.0 | 2026-08-19 | Complete | Work Package 1: source-located CEFR B2 construct, permitted imperfection, explicit B1/B2/upper-B2/C1 boundaries, and honest fallbacks for planned provider profiles |
| 0.1.0 | 2026-08-19 | Complete | Work Package 0: scope, request routing, input/default rules, safe fallbacks, provider separation, and version ledger |

## Disclaimer

This independent project is not affiliated with, endorsed by, or authorised by the Council of Europe, g.a.s.t./TestDaF, ÖSD, Goethe-Institut, or telc. Provider names identify public exam profiles. Rely on the relevant provider's current official regulations for registration, permitted aids, scoring, results, and certification decisions.

## License and contributions

Project-owned code, skill instructions and original written/visual teaching materials are available under the [MIT License](LICENSE). See [NOTICE.md](NOTICE.md) for scope and third-party source and media considerations. Public availability is not permission to redistribute official exam materials. Use [CONTRIBUTING.md](CONTRIBUTING.md) to propose improvements or report issues using synthetic, non-identifying examples.
