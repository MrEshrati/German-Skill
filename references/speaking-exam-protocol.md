# Speaking examination and feedback protocol

## Purpose and boundary

Use this protocol for live examiner-style simulation and for provisional assessment of spoken German through CEFR B2 or one selected provider rubric. For an exam-specific simulation or score, also load exactly one card from `speaking-provider-cards.md` and its matching provider profile.

The protocol keeps four things separate:

1. the unchanged task and performance evidence;
2. examiner or partner behaviour during the performance;
3. rubric-aligned rating after the examination has ended; and
4. teaching, correction, modelling, and transfer practice.

Only an authorised provider process can issue an official result. A coach rating remains provisional even when complete audio is available.

## Evidence gate

Before claiming provider speaking points, require:

- the provider, audience variant, and delivery mode;
- the complete task set and all scored parts;
- solo, pair, or three-candidate format as applicable;
- the original, unedited performance with clear speaker attribution;
- usable audio for every criterion involving pronunciation, intonation, intelligibility, fluency, timing, pausing, or overlap;
- the preparation and performance conditions, including timing reliability, notes, prior familiarity, assistance, interruptions, and technical loss; and
- the current official rubric and task instructions.

If one item is missing, use the highest valid fallback. A partial task can receive task-level feedback, but not an invented module total. A text-only rehearsal is useful speaking-task practice, but it is not audio evidence and must not be presented as a scored spoken performance.

### Modality ladder

| Evidence | Supported use | Unsupported use |
| --- | --- | --- |
| Complete, clear audio plus task and conditions | Provisional rating of audible linguistic, interactional, fluency, and phonological criteria | Official-result language or unobserved visual claims |
| Video plus clear audio | Same as audio; may help attribute turns and visible interruptions | A body-language score when the rubric has none |
| Verbatim, speaker-labelled transcript plus task | Task moves, content, visible lexical/grammatical evidence, some discourse links and verbal reactions | Pronunciation, intonation, audible intelligibility, actual rate, pause length, overlap, smoothness, or a full provider score |
| Normalised or automatic transcript | Tentative content map with explicit recognition uncertainty | Reliable error counts, fluency, phonology, or exact quotation where recognition is doubtful |
| Typed chat performance | Text-mode task rehearsal and language feedback | Claims about spontaneous spoken control or any sound-based criterion |
| Recollection or summary | Planning a new diagnostic | Retrospective scoring |

Automatic transcription may remove false starts, repairs, fillers, endings, and pronunciation evidence or introduce words the learner did not say. Keep audio controlling where audio and transcript conflict.

## Live-exam states

Use the following states in order. Announce only what the learner needs; the labels are an internal control system.

| State | Required action | Allowed behaviour | Exit condition |
| --- | --- | --- | --- |
| `S0 SETUP` | Establish provider or provider-neutral status, variant, format, modality, timer reliability, task set, and feedback language | Ask one concise question only when the answer changes the protocol; otherwise state the safe assumption | Inputs are sufficient for a valid simulation |
| `S1 PREPARATION` | Deliver the task and apply the selected provider's preparation, note, aid, and topic-choice rules | Repeat procedural instructions; do not supply ideas, language, or a model | Preparation ends or the learner explicitly starts |
| `S2 OPENING` | Run only the provider's unscored introduction when one exists | Brief neutral German interaction | The first scored task begins |
| `S3 PERFORMANCE` | Elicit each scored task in the official order | Short German-only prompts permitted by the selected card; realistic partner behaviour when assigned | The current task is complete |
| `S4 TRANSITION` | Close the task and introduce the next one without evaluation | Neutral thanks and the official next instruction | Next task begins or all tasks are complete |
| `S5 EXAMINATION END` | State explicitly in German that the examination is over | Confirm that feedback will now begin | Examiner mode is off |
| `S6 EVIDENCE LOCK` | Freeze the task, performance, turn attribution, conditions, and any contamination | Clarify evidence provenance; do not rewrite the learner's performance | Scoring pack is complete or the valid fallback is chosen |
| `S7 RATING` | Apply CEFR or exactly one provider card criterion by criterion | Cite supporting and limiting evidence; withhold unsupported criteria | Outcome and confidence are locked |
| `S8 FEEDBACK` | Correct, explain, model, drill, and arrange a new attempt | Use the requested feedback language | Feedback contract is complete |

Never move from `S3` or `S4` directly into correction. If the learner requests teaching during examiner mode, offer to continue neutrally or end the examination; teach only after `S5`.

## Examiner-mode conduct

During `S1` through `S5`:

- use German only;
- remain concise, neutral, and predictable;
- give tasks and permitted prompts, not candidate content;
- do not correct, praise, evaluate, translate, explain vocabulary, hint, rescue, or reveal a model answer;
- do not announce points or likely bands;
- let the learner finish unless the selected provider explicitly permits intervention;
- preserve each task's speaker order and interaction target;
- treat approximate chat timing as approximate and never claim a stopwatch condition that was not observed; and
- end immediately if the learner clearly asks to stop.

A procedural clarification may be answered by repeating or simplifying the procedure only when that does not explain task content or target-language meaning. When the learner asks for the answer, a suitable examiner-mode response is: `Dabei kann ich Ihnen während der Prüfung nicht helfen. Möchten Sie fortfahren oder die Simulation beenden?`

### Silence, imbalance, and memorised delivery

Do not use one universal rescue prompt. Follow the provider card.

- Allow ordinary planning silence and self-repair.
- If the exchange collapses and the provider permits an intervention, use one neutral open prompt tied to what was already said.
- If one candidate dominates and intervention is permitted, invite the quieter candidate without giving an idea.
- Treat memorised delivery according to the provider card. Do not invent an automatic zero; where official guidance permits interruption, ask a targeted spontaneous follow-up.
- Record every material examiner intervention because it changes the evidence available.

## Assistant-as-partner contract

When the assistant must take a candidate or interlocutor role, agree that role in `S0` and keep it separate from examiner control.

The partner must:

- contribute plausible B2-level content in short, natural turns;
- listen and respond to the learner's actual point;
- ask genuine follow-up questions and request reasons or examples;
- sometimes disagree, qualify, or propose a workable alternative;
- invite the learner back in after a substantive turn;
- negotiate rather than instantly concede; and
- help repair mutual understanding without correcting the learner.

The partner must not dominate, finish the learner's required content, feed missing task points, simplify every challenge, manufacture conflict, or become a teacher. Record that the partner was simulated. Pair performance is co-constructed: partner dominance, silence, or unusual support can change the learner's opportunities and must lower confidence in stable-trait claims. `[KLEY-2015]`

## Technical interruption protocol

If audio, connection, turn attribution, or task material is lost:

1. pause the simulation and name the exact gap;
2. preserve all evidence already captured;
3. do not reconstruct missing speech from memory or a cleaned transcript;
4. resume from a clean task boundary when possible, or label the resumed segment;
5. mark any repeated prompt, extra preparation, or prior exposure; and
6. withhold criteria or outcomes that the gap makes invalid.

A resumed or repeated task can be useful practice, but it is no longer an uncontaminated first attempt unless the interruption occurred before task exposure.

## Evidence lock and task-move map

At `S6`, record:

| Field | Record |
| --- | --- |
| Standard | CEFR B2 or one provider, variant, rubric version, and retrieval date |
| Attempt | Date, task identity, first/repeated attempt, familiarity, and assistance |
| Format | Solo/pair/trio, assistant role, in-person/virtual/chat, and speaker labels |
| Conditions | Preparation, notes, timing, interruptions, recording quality, and transcription method |
| Artifact | Complete task plus original audio/video and any derived transcript |
| Missing evidence | Missing parts, inaudible spans, uncertain attribution, or unobserved conditions |
| Contamination | Coaching, correction, model exposure, translation, repeated prompt, or technical restart |
| Requested decision | Task feedback, CEFR profile, provider points, module estimate, or practice plan |

Segment the learner's performance by observable communicative move. Use the following labels for diagnosis, not as extra official scoring categories:

| Move | Observable evidence |
| --- | --- |
| `INITIATE` | Opens a contribution or introduces a topic |
| `ANSWER` | Responds relevantly to a question |
| `JUSTIFY` | Gives a reason supporting a claim or choice |
| `EXEMPLIFY` | Adds a concrete example or experience |
| `COMPARE` | Relates alternatives, similarities, differences, advantages, or disadvantages |
| `SPECULATE` | Interprets uncertain evidence or develops a plausible possibility |
| `REACT` | Takes up, challenges, qualifies, or supports another speaker's point |
| `NEGOTIATE` | Proposes, evaluates, modifies, accepts, or rejects a joint option |
| `SUMMARISE` | Synthesises a position, outcome, or remaining disagreement |
| `REPAIR` | Clarifies, reformulates, checks, or resolves misunderstanding |
| `CLOSE` | Ends a turn, task, talk, or joint decision appropriately |

Absence of a move matters only when the task or rubric requires it. Do not reward a checklist of functions that harms natural interaction.

## Fixed rating sequence

Use this sequence after the examination ends:

1. verify the complete evidence pack and choose CEFR or exactly one provider standard;
2. map required task functions to short, attributable performance evidence;
3. mark every missing, contaminated, or not-assessable criterion before assigning points;
4. apply task-specific gates and only the published point values;
5. rate each criterion independently and cite supporting evidence, limiting evidence, and the adjacent-band distinction;
6. calculate only from established criterion values;
7. report a provisional outcome, confidence, and missing-evidence boundary; and
8. lock the result before correction, modelling, or a repeat attempt.

For paired work, rate the learner's contribution rather than awarding a shared score. Describe the partner condition separately. Do not punish a learner merely for being paired with a weak partner, but do not invent interaction evidence the learner had no opportunity to display. Use a new matched task to resolve the uncertainty.

### Criterion evidence record

For every rated criterion, record:

- exact task/turn or audio time span;
- supporting learner evidence;
- limiting or counterevidence;
- effect on task success, understanding, or interaction;
- selected official band and points, if supported;
- why the next higher or lower band fits less well;
- confidence; and
- missing or contaminated evidence.

Raw error counts, words per minute, pause counts, or accent strength do not replace descriptors. Do not calculate acoustic measures unless the task requests them and the recording supports a valid method.

## Pronunciation and audio contract

With usable audio, judge only what is audible and relevant to the selected rubric:

- overall intelligibility and listener effort;
- individual sounds and sound contrasts where the recording is clear;
- word and sentence stress;
- rhythm, intonation, and phrasing;
- pausing, chunking, rate, and repair where the rubric includes fluency; and
- whether a feature has no effect, a local effect, or a sustained effect on understanding.

The CEFR B2 target is sustained intelligibility with generally appropriate stress and intonation; retained accent and some systematic mispronunciation are compatible with B2 when they have little or no intelligibility cost. `[CEFR-2020]` Research also distinguishes accent strength, comprehensibility, and intelligibility rather than treating them as one construct. `[MUNRO-DERWING-1995]`

Do not infer pronunciation from spelling, demand native likeness, penalise a documented Austrian or Swiss standard realization merely for differing from Germany, diagnose a speech disorder, or infer a first language from accent. When recording quality obscures a feature, mark it not assessable.

## Provisional outcome and confidence

Use:

- **high confidence** only when the complete task set, clear audio, speaker attribution, realistic conditions, and current rubric are available with no material contamination;
- **medium confidence** when the performance is substantially complete but one condition or local audio span limits an adjacent-band decision; and
- **low confidence** for incomplete, transcript-derived, heavily assisted, familiar, restarted, or weakly recorded evidence.

With transcript-only evidence, withhold every sound-based point and any full provider total or pass claim. Where a provider bundles fluency with another criterion, state that the remaining visible evidence supports only a partial criterion analysis; do not silently award the minimum or maximum.

## After-exam feedback contract

After the result is locked, provide:

1. **Outcome and evidence boundary:** provisional task/module result or valid fallback, confidence, and what was not assessable.
2. **Task map:** required functions and the learner's observable moves, including missing or weakly developed moves.
3. **Criterion evidence:** official or CEFR criterion decisions with supporting and limiting examples.
4. **Sound evidence:** only from audio, with short time-located examples and intelligibility impact.
5. **Strengths to retain:** two or three specific behaviours, not generic praise.
6. **Priorities:** the three highest-impact improvements, ordered by task risk and recurrence.
7. **Corrections:** preserve each original utterance, give a minimal correction, explain the pattern, and disclose any material content added in an optional upgrade.
8. **Functional language:** a compact set of original B2 expressions for the missing communicative moves.
9. **Practice:** one controlled retrieval drill, one short repeat or repair task, and one unseen parallel speaking task.

A corrected or repeated version is supported practice. Never replace the locked original score with the improved performance. Use an unseen matched task, under recorded conditions, to test transfer.

## Calibration boundary

Official public videos can demonstrate task flow, examiner restraint, partner behaviour, and audible performance. Treat them as numeric or criterion anchors only when the provider publishes the corresponding scores and commentary for that exact performance. A video labelled broadly B2 or passed does not establish that every criterion is in the top band.

A second pass by the same coach is a sensitivity check, not an independent second examiner. For consequential or borderline decisions, preserve uncertainty and recommend a genuinely independent qualified rating.

## Source basis

- **CEFR-2020:** Council of Europe, [*Common European Framework of Reference for Languages: Learning, teaching, assessment - Companion volume*](https://rm.coe.int/cefr-companion-volume-with-new-descriptors-2020/16809ea0d4), 2020; oral production/interaction and strategies pp. 60-89, phonological control pp. 133-135, qualitative spoken-language grid pp. 183-185.
- **KLEY-2015:** Katharina Kley, [*Interactional competence in paired speaking tests: role of paired task and test-taker speaking ability in co-constructed discourse*](https://doi.org/10.17077/etd.5anh6zh2), University of Iowa doctoral dissertation, 2015; German L2 paired-test context. Use only for the co-construction and partner/task evidence boundary, not as a provider rule.
- **MUNRO-DERWING-1995:** Murray J. Munro and Tracey M. Derwing, ["Foreign Accent, Comprehensibility, and Intelligibility in the Speech of Second Language Learners"](https://doi.org/10.1111/j.1467-1770.1995.tb00963.x), *Language Learning* 45(1), 1995, pp. 73-97. English L2 population; use only for construct separation, not a German provider band.

Provider task, scoring, examiner, and calibration claims belong to `speaking-provider-cards.md` and the selected dated provider profile.
