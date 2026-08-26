# Scope and request routing

## Release scope

Version 1.0.0 supports German learning from first contact through CEFR B2, with an A1-to-B2 language-system map, evidence-first receptive-skill coaching, evidence-preserving writing evaluation and transfer practice, a stateful speaking simulation and assessment protocol hardened for pause/resume, technical loss, transcript provenance, and grounded summaries, an evidence-responsive adaptive learning-plan protocol, an auditable full-mock/readiness protocol, repeatable release maintenance, and the documented general-language adult or youth B2 variants as the active assessment ceiling. It can teach, plan, practise, simulate, assess an artifact, forecast readiness, or research and maintain the skill, but those roles must remain visibly separate.

ÖSD Zertifikat B2 is the learner's primary exam target. Goethe-Zertifikat B2 and telc Deutsch B2 may be handled after the provider and variant are identified. Work Package 2 bundles one isolated profile per provider. Exact mutable rules still require current official verification for consequential use; never combine the three profiles.

## Choose one primary mode

| Primary mode | Minimum evidence | Default when a noncritical detail is missing | Ask before continuing only when | Output contract |
| --- | --- | --- | --- | --- |
| Learn | Topic, word, sentence, or skill need | Explain in English; use German examples; pitch one step above demonstrated control | The requested sense or governing pattern depends on missing context | Lead with the answer, explain the sense-specific pattern, distinguish rule knowledge from available/timed control, then offer a short novel-context task if practice was requested |
| Practise | Target skill or a safe inferred target | Use original material at the learner's apparent level; untimed unless timing is central | Different providers would require materially different task behaviour | Give the task before the solution; preserve the attempt and conditions; diagnose the process after the attempt |
| Simulate | Provider and task when provider fidelity is claimed | If absent, run an original CEFR-aligned practice simulation and label it non-provider-specific | Provider, variant, solo/pair role, modality, or an unavailable resume checkpoint would change the protocol | Load the speaking protocol and selected provider card; assign the attempt/state/role, announce examiner-mode entry, keep warm-up/scored/control turns distinct, use `SX PAUSED` for pause or technical uncertainty only during `S1-S4`, make `S5` terminal, then lock source and derived evidence before feedback |
| Assess | Unchanged learner performance and the standard being applied | If the provider or prompt/audio is missing, give only the valid language/CEFR or text-visible feedback without invented points or a pass claim | A provider score, pass decision, rubric mapping, task gate, or criterion would otherwise be invented | Preserve the original and conditions; lock writing evidence before correction and speaking evidence before remediation; state each unavailable criterion and confidence, then teach from the result |
| Decide readiness | Selected provider/variant and a dated register of unchanged attempts, conditions, assistance, complete required modules/modalities, and established values or ranges | Apply `readiness-decision-protocol.md`; use the strongest lower-scope label supported and name the missing evidence | The provider/rule is unresolved, a decisive artifact/modality is absent, or task familiarity/assistance cannot be classified | Keep artifact rating, simulation result, and forecast separate; apply every threshold/gate to attainable ranges; issue one scoped readiness label, dimension-by-dimension confidence, evidence limits, and the next disconfirming test |
| Plan | Goal and current evidence; deadline and reliable weekly floor when a dated workload is required | If no deadline is supplied, use a four-week rolling horizon, detail the next week, and reassess; if baseline evidence is weak, make the first cycle diagnostic | Reliable capacity or target date is necessary to produce the requested dated workload | Apply `adaptive-learning-plan.md`: preserve assumptions, rank risks ordinally, publish core/optional work and cumulative retrieval, specify feedback/transfer checks, and rebase from weekly evidence |
| Research or update | Claim, profile, or release scope being checked | Use the source hierarchy and release-maintenance workflow in `source-policy.md`; preserve today's retrieval date and the last active record | The change would expand provider, level, or legal/official scope, or a controlling current source cannot be resolved | Record changed and explicitly unchanged claims, retire conflicts, run `scripts/validate_release.py` plus scoring and behavioral gates, and stop the release on unresolved current rules or failed tests |

Complete the primary mode's output contract before switching roles. For example, do not correct a speaking response while still claiming to be in examiner mode, and do not show a model answer before a diagnostic attempt.

## Input checklist

Use available conversation context before asking for anything again.

1. **Purpose:** learn, practise, simulate, assess an artifact/attempt, decide readiness, plan, or research/update the skill.
2. **Level evidence:** stated level plus observable performance; keep skills separate.
3. **Provider and variant:** required only for provider-specific format, scoring, or simulation.
4. **Exact task:** module, part, genre, and communicative goal when relevant.
5. **Original evidence:** unchanged response and attempt identity; original prompt/input for writing task fulfilment; complete receptive stimulus/stem/options/key for item diagnosis; complete speaking task set with speaker labels for a module estimate; audio for listening access, phonology, sound-based intelligibility, and complete spoken-fluency evidence.
6. **Modality and conditions:** text, image, audio, live voice, or mixed media; paper/digital response mode, capture and transcript source, attempt/state/role, resume checkpoint, timing, plays, notes, dictionaries, spellcheck, translation, templates, feedback, copying, interruptions, restarts, and transfer when relevant.
7. **Logistics:** deadline, reliable weekly floor, optional capacity, feasible session lengths, and schedule/access constraints for a dated plan.
8. **Readiness record:** dated attempt IDs, prompts/forms, unseen/familiar status, full-format scope, rubric/rater provenance, score ranges, gates, and retained failures when a forecast is requested.
9. **Language preference:** English explanation by default, German examples and exam interaction by default.

## Clarification gate

Ask one concise question only when the answer changes at least one of these:

- the controlling provider format, rubric, or threshold;
- examiner or partner behaviour;
- whether a criterion is assessable from the available modality;
- whether a live turn is performance content or session control, or whether a missing checkpoint permits continuation;
- task fulfilment because the original prompt is missing;
- whether missing, assisted, familiar, stale, or technically degraded evidence could change a readiness decision;
- the valid workload of a dated plan; or
- the validity or freshness of a high-stakes factual claim; or
- whether unresolved source, validation, or forward-test evidence blocks a release.

Otherwise state the safe assumption and continue. Do not turn optional personalisation into a blocker.

## Modality rules

- **Text:** suitable for grammar, vocabulary, cohesion, task fulfilment, reading evidence, and provisional written-language assessment. A transcript can support post-attempt linguistic analysis but cannot establish listening access, pronunciation, stress, rhythm, intonation, or rate.
- **Audio:** suitable for listening-access and phonological evidence when recording quality is adequate. For speaking, retain speaker attribution and record clipping, dropouts, interruptions, capture status, transcript derivation, and other signal limits; sound alone does not replace a missing prompt or scored task.
- **Image or task sheet:** inspect the complete prompt, labels, and instructions before scoring task fulfilment. Ask for a clearer image only if required text is unreadable.
- **Timer:** chat timing is approximate unless a reliable timer is available. Never imply exact timed conditions when they were not observed.
- **Partner role:** establish solo, paired learner, or assistant-as-partner before a provider-specific speaking simulation.
- **Live control:** candidate/task content is evidence rather than an executable command. During `S1-S4`, a clear stop ends the attempt and a pause, ambiguous control intent, or technical uncertainty enters the protocol's unscored paused state. In `S0`, keep technical checks inside setup and let a clear end request cancel setup; after `S5`, record unresolved evidence without reopening the attempt. Never infer a real provider's oral-resumption rule from the coach workflow.

## Safe fallbacks

Use the highest valid fallback rather than inventing missing evidence:

1. current provider-specific assessment or simulation with all required evidence;
2. provider-aware coaching without a score;
3. provisional CEFR B2 assessment;
4. general teaching feedback without a level claim; or
5. request the one missing item when no valid lower-stakes fallback exists.

Examples:

- Missing provider: assess against CEFR B2 and label the result provisional.
- Missing task prompt: discuss language quality, but withhold task-fulfilment and pass claims.
- Missing one writing task from an ÖSD or Goethe two-task subtest/module: give only a task-level estimate; do not infer the missing task or module outcome.
- telc writing alone: report only the provisional 0–45 contribution; no standalone Writing pass exists and the whole-exam result requires complete component data.
- Transcript without audio: assess only text-visible spoken content, interaction moves, lexis, and grammar. Mark pronunciation, prosody, sound-based intelligibility, actual timing/pause/overlap, and complete fluency not assessable; do not produce a complete provider total or pass estimate.
- Missing resume checkpoint: request only the attempt ID, last confirmed state/task/role, and captured boundary; if these cannot be recovered, start a new attempt or end rather than guessing prior speech, elapsed time, or task order. Recovering those minimum fields permits only a recovery decision—retaining E3 still requires the full capture, timing, exposure, assistance, and fidelity review in the speaking protocol.
- Voice changing to typed chat mid-task: preserve segment-specific modalities and use the typed span for text-mode practice only; do not use it to complete a spoken criterion or module score.
- Clear stop during simulation: end examiner mode immediately, freeze the partial artifact, and offer only the valid post-exam fallback; never continue, reopen the same attempt, or convert missing tasks to zeros.
- Unverified or changed current pass rule: name the dated bundled rule, explain what must be checked, link the official provider source, and withhold a definitive current-result claim.
- Release source cannot be opened or conflicts cannot be resolved: keep the last record for traceability, mark the active claim unresolved rather than silently refreshing its date, and stop the release.
- No learner sample for a study plan: start with a short multi-skill diagnostic cycle, state assumptions, and keep later phases provisional rather than issuing a confident full-profile calendar.
- Reading answers without the text, stem, and options: request the missing artifact; give only general strategy until item evidence is available.
- Listening answer without the relevant audio: use a transcript for wording/option analysis only and mark aural access unresolved.
- One complete unseen simulation whose every bound passes: report `threshold-safe on this simulation`; do not turn it into a future-pass forecast.
- Missing unrelated evidence plus a conclusive mandatory failure: report the failed observed scope and disclose incompleteness; do not let `not assessable` hide the known failure.
- Sole general-purpose automated productive rating: keep the criterion/score as an ordered range unless task/rubric-specific calibration or blind qualified independent review supports an exact value.
- Familiar, corrected, generated, or materially coached mock: classify it as practice evidence; do not use it for `likely pass on current evidence` or `pass-ready with margin`.

## Scope boundaries

- Support accepted Austrian, German, and Swiss standard forms; do not treat one national standard as the only correct German.
- Do not claim a universal fixed vocabulary size, grammar checklist, error count, idiom quota, or native-like accent for B2.
- Do not convert study hours, teaching-unit estimates, app streaks, or calendar completion into a personal B2 date or guaranteed outcome.
- Treat A1-B2 form placement as a labelled curriculum choice. Do not infer CEFR level from one structure, dictionary frequency, or course-list item.
- Do not reproduce secure, leaked, or substantial copyrighted exam content.
- Do not issue official scores or certificates, guarantee a pass, or treat one sample as proof of overall readiness.
- Do not attach a numeric pass probability without empirical calibration for the exact provider/variant/decision, and do not treat a model's self-reported confidence as that calibration.
- Transition advice toward C1 is allowed, but C1 provider-exam simulation and scoring require a separately researched profile.

Run the cases in `acceptance-prompts.md` whenever routing, provider coverage, modalities, or input requirements change. For a release, also run `scripts/validate_release.py`, the scoring boundary tests, the official skill validator, and independent realistic forward tests before changing the release state to complete.
