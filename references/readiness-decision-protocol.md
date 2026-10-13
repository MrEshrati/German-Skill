# Readiness decision protocol

## Purpose and authority

The historical R0–R7 body, numeric ranges and forecast labels below apply **inside the implemented ÖSD/Goethe/telc B2 routes**; the selected B2 profile controls task format, permitted points, thresholds and knockout rules. For TestDaF or ordinary C1/C2 work, use the independently dated [TestDaF and advanced extension](#testdaf-and-advanced-readiness-extension--2026-10-12) at the end. It applies the evidence safeguards to four-section result interpretation, practice coverage and readiness gaps without importing B2 arithmetic, pass labels or calibration. [scope-routing.md](scope-routing.md) controls eligibility.

This is a **coach decision protocol**, not a provider rule or an official certification process. It cannot turn an assistant, teacher, or mock-exam estimate into an official result. Apply `source-policy.md` before using a mutable provider rule and `assessment-calibration-evidence.md` before making a calibration or automated-rating claim.

## Keep three decisions separate

Never promote one decision into the next without the additional evidence required for it.

| Decision | Question answered | Valid evidence | Does not establish |
| --- | --- | --- | --- |
| Artifact rating | How does this unchanged response perform on the applicable criteria? | Complete prompt, unchanged response, conditions, required modality, current rubric | A complete module result or future readiness |
| Simulation result | Did this complete attempt meet every controlling rule? | All required artifacts and established score ranges from one full provider-matched attempt | Stable performance on another task or occasion |
| Readiness forecast | What does the recent evidence support about a future attempt? | Multiple dated simulations, eligibility audit, threshold-safe ranges, and stability review | A guaranteed or official exam outcome |

For Goethe, a forecast may be module-specific. Call it whole-exam readiness only when all four modules have eligible evidence. For ÖSD and telc, preserve every component minimum and knockout rule in the selected profile.

## R0 — Define the decision before scoring

Record:

- provider, level, audience variant, delivery mode, and controlling document version or retrieval date;
- exact decision scope: task, subtest, module, or whole exam;
- all mandatory thresholds, task/criterion gates, and knockout rules;
- whether the request is practice feedback, one-attempt simulation, or a future-readiness forecast;
- the decision date and the consequence of a false-ready and false-not-ready conclusion.

If the provider or controlling rule is unresolved, use a lower-stakes fallback. Do not choose a convenient threshold after seeing the score.

## R1 — Freeze an evidence record

Create one record per attempt before feedback or correction:

| Field | Required record |
| --- | --- |
| Identity | Anonymous attempt ID; learner identity is unnecessary for scoring |
| Task | Provider, variant, part, prompt/form ID, and whether the task was previously seen |
| Occasion | Actual date; note whether another simulation occurred in the same sitting |
| Conditions | Timing, plays, preparation, response surface, permitted aids, interruptions, technical quality, and—during live speaking—the active state/role, capture continuity, and last verified checkpoint |
| Assistance | Hints, translations, templates, model exposure, correction, generated text, partner help, examiner intervention, repeated task content, or recovery-time coaching |
| Artifact | Complete prompt and unchanged response; for live speaking, preserve the source capture or typed turns plus append-only transcript, attribution amendment, and summary layers; usable audio remains required where sound matters |
| Rating basis | Rubric/version, rater identity/type, rating context, and any model/interface/version/settings used |
| Result | Criterion values or ranges, unsupported criteria, gates, component arithmetic, and decision |

Retain every eligible recent attempt, including failures. Never discard an unfavourable run, repeatedly rescore until a pass appears, or replace an original with an improved version.

## R2 — Classify evidence eligibility

Assign one state to each artifact or affected criterion. Use the weakest state that accurately describes the evidence.

| State | Meaning | Permitted use |
| --- | --- | --- |
| `E0 not assessable` | A decisive prompt, response, module, modality, condition, or rule is missing or unusable | State what is visible and request the missing evidence; no affected score or readiness claim |
| `E1 supported/familiar` | Same item, revealed answer/transcript, known prompt, coached template, corrected/reworked response, or material assistance | Deliberate practice and local diagnosis only |
| `E2 limited unseen` | Unseen evidence exists but is partial, weakly controlled, or only provisionally rated | Artifact-level range and targeted next test; no full-simulation conclusion |
| `E3 complete unseen simulation` | Full provider-matched attempt under recorded realistic conditions with every mandatory criterion assessable | One-attempt result and, if threshold-safe, at most `threshold-safe on this simulation` |
| `E4 replicated readiness evidence` | At least two eligible E3 simulations on different prompts and occasions, with threshold-safe lower bounds and no material instability | May support `pass-ready with margin`, subject to the rating and confidence rules below |

`Recent` is not a universal number of days. It means dated evidence representative of the learner's present control, collected after the relevant instruction phase and before a material change in ability, format, rubric, or conditions. State why older evidence remains representative or exclude it.

Two back-to-back attempts in one sitting do not by themselves demonstrate across-occasion stability. Two tasks built from the same exposed answer frame are not independent unseen prompts.

Do not ignore recent E2 counterevidence merely because an E3 attempt passed. If fresh, scope-matched E2 evidence directly exposes a mandatory weakness or a plausible cut crossing, cap the affected forecast at `borderline` and require a complete unseen retest. E1 practice evidence cannot establish readiness, but retain it for diagnosis.

## Contamination and missing-evidence rules

| Condition | Consequence |
| --- | --- |
| Missing or unreadable prompt | Task fulfilment and provider task score are not assessable |
| Missing required task/module | No complete module or whole-exam result |
| Missing, clipped, noisy, or unattributed speaking audio | Withhold every affected audio-dependent claim: pronunciation, prosody, audible intelligibility, actual fluency/timing, overlap, prosodic responsiveness, or repair; a complete attributed transcript may still support visible interaction moves, lexis, and grammar |
| Transcript revealed after a listening attempt | Later success is supported same-item evidence, not first-pass listening evidence |
| Familiar public task, memorised answer, template coaching, or model exposure | Mark E1 for readiness; use only for practice or clearly bounded diagnosis |
| Corrected, translated, generated, or materially assisted response | No claim about unaided or timed control |
| Bounded interruption with intact capture, a verified checkpoint, no task/model exposure, no assistance, and no material timing or role change | May remain E3 only after the fidelity review records why every mandatory condition and criterion remains intact; continuity is not assumed merely because the conversation resumed |
| Missing checkpoint/capture, assistant hint or role leakage, replayed/repeated task content, or model exposure during recovery | Narrow or withhold the affected claim; exposed or assisted performance is E1, while missing decisive evidence is E0 and other incomplete unseen evidence is at most E2 |
| Truncated response or technical interruption | Rate only observable criteria; do not count the outage as learner hesitation, invent the missing span, or silently assign zero unless the provider rule explicitly requires it |
| Partner dominance or examiner intervention | Attribute only the learner's evidence and record constrained opportunity; do not invent missing interaction |
| Invalid timing, extra plays, prohibited aids, or different delivery mode | May support language diagnosis but not an exam-condition claim unless the difference is immaterial and justified |
| Rubric, provider format, or automated rater changed | Recheck comparability; do not transfer prior calibration automatically |

Contamination never becomes harmless because the score is high. Missing evidence is `not assessable`, not a default zero, unless the controlling provider rule explicitly says otherwise.

## R3 — Establish criterion ranges

Use the applicable writing or speaking protocol before this step. Selected-response raw points may be exact when the complete answer record and key are available; productive-language judgments remain provisional outside the provider's official process.

For each criterion:

1. cite supporting learner evidence and limiting evidence;
2. use only permitted rubric values;
3. assign one value when the evidence clearly supports it;
4. assign the narrowest defensible ordered range when two or more values remain plausible; and
5. mark the criterion `not assessable` when the required evidence is absent.

When a general-purpose automated system is the sole productive-skill rater, use an ordered range. An exact value requires task/rubric-specific calibration evidence or a blind qualified independent review that supports that value; repeat runs from the same system do not satisfy this requirement.

Do not use a midpoint to erase uncertainty. Propagate permitted criterion values separately through every component, subthreshold, conversion, and gate. Enumerate every attainable combination when the provider logic is nonlinear or a criterion can trigger a knockout. Global-total endpoints alone are insufficient because they can hide an intermediate component failure. When the logic is linear and has no intermediate gate, compute defensible lower and upper component outcomes and test every mandatory rule at both bounds.

- If every defensible outcome fails a mandatory rule, the observed result is below threshold.
- If defensible outcomes fall on both sides of any mandatory rule, the result is borderline.
- If every defensible outcome clears every mandatory rule, the attempt is threshold-safe.
- A strong total never rescues a failed or uncertain mandatory component.

Use `scripts/score_b2.py` only for a complete set of established point inputs. Do not feed it range midpoints or invented values.

## R4 — Control rating independence and disagreement

One general-purpose automated rating is one provisional rating. It is not equivalent to the selected provider's authorised rating process.

For a high-stakes productive performance, prefer a second qualified human rating. Here, `qualified` means documented competence in the modality plus exact-provider/rubric training or a recorded benchmark-calibration history. Record the reviewer role, relevant training/calibration, and date. Do not imply provider authorisation unless the provider actually granted it.

The second rating must be:

- made from the same frozen original evidence and controlling rubric;
- blind to the first rating, intended answer, feedback, and readiness label;
- completed before scores or commentary are revealed; and
- identifiable by rater role and date.

A repeated run from the same model, prompt, conversation, or scoring context is a repeatability or sensitivity check, not an independent examiner. A different model is not automatically a qualified or validated provider rater. Record all runs, including model, interface, version, settings, prompt, context, and date; retain their full range rather than selecting the preferred score.

Compare ratings in this order:

1. assessability and gate/knockout interpretation;
2. exact criterion/category agreement;
3. adjacent-category and greater-than-adjacent disagreement;
4. signed severity: which rater is consistently higher or lower;
5. exact pass/fail decision agreement at every mandatory cutoff; and
6. task and occasion stability.

Adjacent categories that lie on opposite sides of a required cutoff are a **cut-crossing disagreement**, not agreement for that decision. Correlation, exact agreement, or adjacent agreement alone does not validate construct coverage, fairness, interchangeability, or cutoff accuracy.

If qualified ratings disagree materially, preserve the range. Valid adjudication requires a predeclared procedure, the same frozen evidence and rubric, a reviewer meeting the qualification definition above, retained pre-adjudication ratings, and recorded rationale. Label a local decision `local reference`; only a provider-authorised process may be called official. Without that procedure, report the disagreement and obtain new evidence.

## R5 — Assign the decision label

Use the first row whose complete rule matches the evidence. Keep the scope in the label: for example, `likely pass on current evidence — Goethe Writing module`, not `likely pass B2`. A conclusive mandatory failure controls even if unrelated evidence is missing; disclose the incompleteness separately.

| Label | Minimum defensible rule |
| --- | --- |
| `below threshold on observed evidence` | Every defensible outcome fails at least one controlling threshold or knockout; name the failed rule and observed scope |
| `not assessable / insufficient evidence` | Missing evidence prevents a decision for the requested scope, or only E0–E2 evidence is available and no observed mandatory failure already determines the result |
| `borderline` | Any defensible range crosses a controlling cutoff; qualified ratings disagree across a gate; eligible recent attempts conflict; or fresh scope-matched E2 counterevidence directly exposes a plausible mandatory weakness |
| `threshold-safe on this simulation` | One E3 attempt clears every mandatory rule at every defensible bound, with no known failed gate; this describes the attempt, not future stability |
| `likely pass on current evidence` | At least two recent E3 simulations on different unseen prompts and occasions are threshold-safe, with no material conflict; independent productive-skill review or positive cutoff headroom remains insufficient for a margin claim |
| `pass-ready with margin` | At least two recent E3 simulations on different unseen prompts and occasions; every mandatory lower bound is strictly above every quantitative pass cutoff on both; no plausible categorical gate/knockout, material contamination, or unresolved instability; and every productive performance has genuinely independent qualified review |

The two-simulation rule is a conservative coach safeguard, not a provider requirement or empirically optimal sample size. `Pass-ready with margin` still is not a guarantee.

Do not invent a universal safety buffer in points or percent. Here, **margin** means strictly positive headroom: every lower defensible quantitative score is above, not merely equal to, its provider cutoff across replicated eligible evidence, and no defensible categorical gate or knockout is triggered. If a provider publishes an explicit margin category, keep that separate and cite it.

Never report a numeric pass probability unless it was empirically calibrated for this exact provider, variant, decision, and evidence condition. A model's self-reported confidence percentage is not such calibration.

## R6 — Grade evidence confidence separately

The decision label and evidence confidence answer different questions. Grade each dimension `low`, `medium`, `high`, or `not applicable`. A dimension is decisive when changing its state could change the requested-scope label. Set overall confidence to the lowest decisive dimension; ignore `not applicable` and do not average dimensions.

| Dimension | High | Medium | Low |
| --- | --- | --- | --- |
| Completeness | Every required task, prompt, unchanged response, and modality for the scope is present | A nondecisive detail is missing but cannot change the label | A decisive artifact or modality is missing; affected decision is not assessable unless a known mandatory failure already controls |
| Fidelity | Target timing, delivery, plays, aids, response surface, roles, and usable recording | A bounded recorded deviation remains E3 and sensitivity cannot cross a gate | A material condition mismatch makes the evidence E1/E2 for readiness |
| Independence | Unseen prompts with no answer/model exposure, material coaching, or assistance | A minor documented familiarity risk cannot change the task content or gate | Familiar, coached, corrected, generated, or materially assisted evidence |
| Recency and replication | Multiple dated, present-representative prompts and occasions | One E3 attempt, or replicated evidence with a bounded recency concern | Evidence is stale after a material ability/format change or has no usable date |
| Rating quality | Current exact rubric, complete evidence, and blind qualified independent productive-skill review | One provisional human rating or one uncalibrated automated range with no cut crossing | Rubric mismatch, cherry-picked runs, missing decisive rating evidence, or unresolved cut-crossing disagreement |
| Decision stability | All eligible attempts and every bound reach the same gate decision | Evidence is sparse but no bound or eligible attempt conflicts | Any cutoff crossing, eligible-attempt conflict, or decisive E2 counterevidence |

High confidence does not make a conclusion official. Low confidence does not mean low ability; it means the evidence cannot support a stronger inference.

## R7 — Report the audit trail

Every readiness report must include:

1. **Scope:** provider, variant, delivery mode, module/whole-exam scope, controlling version/date.
2. **Evidence register:** attempt dates/IDs, prompts/forms, unseen/familiar status, conditions, assistance, and eligibility state.
3. **Scores:** raw component points or criterion ranges before conversions; unsupported criteria marked not assessable.
4. **Decision logic:** every mandatory threshold, gate, knockout, lower/upper outcome, and cut-crossing disagreement.
5. **Result:** one exact label from R5, explicitly scoped and described as provisional where applicable.
6. **Confidence:** each R6 dimension, overall cap, and one-sentence reason.
7. **Rating provenance:** human/automated role, blindness, independence, rubric, model/interface/version/settings/date where applicable.
8. **Instability and limits:** retained failed runs, task/occasion differences, missing evidence, and public-anchor limitations.
9. **Next disconfirming test:** the smallest fresh evidence that could overturn or strengthen the decision.
10. **Boundary:** no guarantee; only the provider's authorised process can issue an official result.

## Calibration audit protocol

Use this section to evaluate a rater or rating process, not to decide one learner's result.

### Freeze the design

- Define provider, variant, task, rubric version, modality, rating purpose, and intended decision.
- Keep providers and incompatible rubric versions separate.
- Stratify artifacts across clear-below, cutoff-adjacent, and clear-above cases; include mandatory gate/knockout cases and deliberately incomplete evidence.
- Hide published keys, commentary, first ratings, learner outcomes, and model answers.
- Randomize anonymous IDs and freeze every rating before reveal.
- Permanently mark revealed artifacts `familiar`; never return them to an unseen audit set.

### Report five evidence streams separately

1. **Published-provider-anchor agreement:** comparison with a published current-provider judgment under its exact rubric.
2. **Published-CEFR-anchor agreement:** comparison with a published CEFR-level judgment, kept separate from provider points and gates.
3. **Unkeyed inter-rater consistency:** agreement between raters where no official key exists.
4. **Deterministic gate correctness:** synthetic boundary cases for arithmetic and knockout logic.
5. **Learner-readiness evidence:** eligible simulations under R0–R7.

Never pool or average these streams into one calibration score. A CEFR anchor cannot validate provider points or gates, and a provider anchor cannot silently become generic CEFR calibration.

### Minimum descriptive audit

Report counts and denominators, not only percentages:

- criterion/category confusion matrix;
- exact, adjacent, and greater-than-adjacent agreement;
- signed score/category differences and systematic severity direction;
- exact agreement at every mandatory pass/fail cutoff; for unkeyed comparisons report directional A-above/B-below and B-above/A-below counts;
- assessability and gate-interpretation disagreements;
- results by provider, task, criterion, modality, band/cut region, and evidence condition; and
- task, occasion, rater, model/interface/version, and prompt-context limitations.

Against a declared published reference, report above-reference and below-reference decision disagreements; call them `false-ready` or `false-not-ready` only as errors relative to that reference, never ground truth. Weighted agreement or other statistics may supplement this record only when the design and sample size support them. Correlation is rank association, not agreement. Tiny or unrepresentative public sets support a case audit, not a population reliability claim or a universal accuracy threshold.

### Public-evidence boundary

At the 2026-08-25 snapshot, the available public German-B2 evidence does not validate a general-purpose automated rater as a replacement for two authorised provider raters. The only identified public provider-labelled keyed set audited here is telc's narrow nine-text 2020 writing set from one prompt pair. It was rated under a procedurally blind but non-sealed process, compared with its published ratings, and bridged to the later current-linked public rubric. That case audit is not proof of current telc rating accuracy, and no copyrighted performance set is bundled. Current public speaking assets do not provide a complete official keyed audiovisual rating bank. See `assessment-calibration-evidence.md` and the provider cards for exact limits.

Therefore, describe WP8 as a readiness and calibration **protocol** with bounded public audit opportunities. Do not claim formal CEFR standardisation, current-provider speaking accuracy, representative inter-rater reliability, or empirical pass probabilities.

## TestDaF and advanced readiness extension — 2026-10-12

Use this application for TestDaF ≥4 in every section, an explicit higher target, or a general academic C1/C2 evidence review. It enables a useful evidence/gap decision; it does not enable an official-equivalent productive TDN rater or a future pass forecast. The preserved B2 body's R3–R5 point ranges, `likely pass` and `pass-ready with margin` labels are unavailable for these routes. No invented range such as “TDN 3–4” repairs the absence of a validated scoring basis.

Load [assessment-calibration-evidence.md](assessment-calibration-evidence.md), the independently dated [readiness ledger](testdaf-readiness-source-ledger.md), the selected [digital](exam-testdaf-digital.md) or [paper](exam-testdaf-paper.md) profile, and [testdaf-mock-protocol.md](testdaf-mock-protocol.md) when a mock is requested. Use [university-language-requirements.md](university-language-requirements.md) for an institutional comparison and [testdaf-c1-c2-adaptive-plan.md](testdaf-c1-c2-adaptive-plan.md) for the next learning cycle. The following steps are a coach procedure; no learner trial or fresh human calibration validated it.

### TD-R0 — Choose the decision and controlling requirement

Separate four questions before reading the performance:

| Decision | Evidence and permitted conclusion | Limit |
| --- | --- | --- |
| Established official-result interpretation | Four established official section results, format and certificate/source provenance; compare the recorded result against the declared target | Interprets the supplied result; does not authenticate a document, predict a retake or grant admission |
| Artifact assessment | Complete prompt/input and unchanged first response with actual conditions; cite visible or audible task evidence | Formative observations only; no invented productive TDN, whole section or certificate level |
| One mock's outcome | One complete format-matched attempt and its exposure, timing, media and capture register | Records completion, observed task gaps and any legitimately established local counts; no whole TestDaF TDN outcome without the missing scoring basis |
| Future readiness evidence review | Dated, eligible task evidence across all four sections and multiple prompts/occasions, with adverse runs retained | Supports scoped strengths, unresolved risks and next tests; no numeric probability, admission guarantee or uncalibrated TDN forecast |

Record the format, scope, decision date and consequences. Default to ≥4 **in each** section, preserve explicit higher minima and any institutional distribution constraints, and keep an elective TDN 5 goal separate from mandatory admission work. A sum, mean or strong section cannot compensate for a deficient section for 4×4. General C2 review uses the [activity-profile procedure](cefr-c1-c2-standard.md) and the learner's purposes; do not force an exam or report TestDaF scores.

A supplied certificate/source record remains distinct from a remembered or app-generated result. Record whether document authenticity was actually checked; do not imply it from a plausible score vector. For a provider-issued combined certificate retain its actual form, selected section sittings/dates and combination provenance, and apply the separately dated [result/certificate contract](testdaf-result-interpretation.md) and institutional acceptance review, preserving the whole-profile snapshot. A combined certificate may demonstrate a document's section target meeting; it does not demonstrate one sitting's performance or turn best-section selection into replicated whole-attempt readiness. Never self-assemble practice or mixed-source results into an official certificate.

### TD-R1 — Freeze four separate evidence records

Keep one record per attempt and section using R1's identity, occasion, task, conditions, assistance, artifact and rating fields. Preserve the complete supplied sources, graphs, options and audio; unchanged first answers/writing/recordings; actual preparation and response intervals; timing/capture reliability; aids; familiarity; technical loss; and any output generated during recovery. Assessment precedes correction, hints, key reveal, transcript reveal, targeted reformulation and models.

Official outcomes, learner-reported outcomes, local practice counts and uncalibrated task observations occupy different fields. Attach sitting/format/source provenance to every official result, not just the vector. Keep older strong results and recent adverse work visible: newer practice cannot revoke an established historical outcome, and the older outcome cannot erase a present task risk. Absent evidence is unknown, not a learner failure or assumed zero.

### TestDaF evidence eligibility

Apply E0–E4 to the **named claim scope**, not to a document's prestige or the apparent fluency of a response. These states reuse the evidence structure, not the B2 forecast permissions. Complete delivery and score assessability are separate fields. A fully captured timed mock remains insufficient for a TDN decision when its scoring basis is unavailable.

| State | TestDaF/advanced application | Permitted use |
| --- | --- | --- |
| E0 | Decisive source, prompt, response, modality, condition or scoring basis is missing for the named claim | State the missing element; withhold the affected claim; visible evidence may support a narrower scope |
| E1 | Known/repeated task, exposed key/transcript/model, assisted or corrected response | Supported practice and local repair evidence only |
| E2 | Fresh but partial, weakly controlled or provisionally assessed evidence; complete delivery with insufficient TDN scoring evidence also cannot be promoted for that TDN decision | Scoped formative assessment, uncertainty and next disconfirming test |
| E3 | Complete unseen attempt with recorded fidelity and all evidence required for the **observable task/condition claim** | One-attempt completion and task evidence; a TDN threshold claim additionally needs a validated applicable score basis, unavailable here |
| E4 | At least two eligible E3 task-scope attempts on different unseen prompts and occasions, with consistent observed evidence and no unresolved relevant contrary run | Replicated practice evidence for that scope; no automatic TestDaF forecast, TDN margin or C2 certification |

The two-occasion safeguard is a conservative coach design, not an optimal empirical sample size or provider requirement. A full public set is familiar if the learner has seen its keys, transcripts, guidance or models. Two sections, two ratings or two back-to-back tasks in one sitting do not establish across-occasion stability. Similar recycled source propositions or answer frames limit independence even if the topic name changes.

### TD-R2 — Audit eligibility and contamination

Apply the preserved contamination rules criterion by criterion. Hearing needs actual usable audio, actual plays and the learner's unaided first responses; reading a script cannot establish listening comprehension. Spoken delivery needs usable attributed learner audio; an ASR/transcript or typed rehearsal supports only the wording and content it preserves. Interaction/mediation negotiation needs actual reciprocal attributed turns; recorded TestDaF monologues do not establish partner uptake.

Missing writing sources block source-fidelity and full task-coverage judgments, even if grammar is visible. Extra aids, hints, model exposure, reconstructed text, clipped recording, unknown timing or extra plays narrow the claim. Preserve original capture, ASR/transcript, checked amendment and summary as separate layers. Do not splice a typed completion into a recording, reconstruct the missing span, or count technical loss as learner hesitation. A reset/restart does not make exposed material unseen. Use the mock's recovery procedure to end, invalidate or narrow affected evidence; never silently restore realistic conditions.

### TD-R3 — Assess available task evidence without manufacturing a grade

Use the reading/listening diagnostics, [writing protocol](writing-evaluation-protocol.md), [speaking control](testdaf-speaking-control.md), and [advanced speaking feedback](advanced-speaking-feedback.md). For each material observation cite the actual task obligation, learner span/answer, source proposition or heard segment; state assistance and a counterexample/limit. Separate task relevance and source accuracy from language range, control and sound. A sophisticated sentence cannot repair an omitted requested action or distorted source.

Raw item counts are local to their declared task/key and marking conditions. Public paper thresholds vary by test form; digital raw responses require the provider's transformation. Do not infer either conversion or a productive score from broad can-do descriptors, a demo key, a total, a percentage, synthetic practice difficulty or another provider's grid. Interpret available established official reported TDN/transformed values with the separate result checker after format/source and actual section inputs are recorded. Partial official results retain missing sections as unknown; they cannot establish complete target meeting. Do not feed uncalibrated practice estimates to the checker or the B2 calculator.

### TD-R4 — Review raters and sampling independently

For consequential productive work seek a blind independent reviewer with documented current TestDaF section/rubric competence, recording role, training/calibration, date, exact frozen input, assistance and whether provider authorisation actually exists. A second human opinion can improve a qualitative diagnosis; it does not create a missing validated score engine or official certification. Repeated model runs, another model, or teacher status alone do not establish qualified independent assessment. Retain all ratings and disagreement rather than selecting a favourable one.

Use the five separate calibration streams in the preserved protocol. Public keyed responses need exact current rubric, intact input and modality, independent blind locking before reveal, balanced task/cut-region sampling and retained signed disagreement. A CEFR exemplar or unscored provider demonstration is not a keyed TDN performance. Report the specific available anchor limitations in the calibration supplement. Sample task types, source integration, timing demands and new occasions; extra raters cannot compensate for one familiar task.

### TD-R5 — Make a bounded readiness decision

Use the labels below with the scope, date and evidence basis. More than one may be needed because historical result interpretation and present practice answer different questions.

| Label | Use |
| --- | --- |
| Official-result interpretation — target met | All four established official section values meet every applicable declared section/distribution rule; identify supplied single/combined source and verification limits |
| Official-result interpretation — target not met | An established section/distribution rule is not met; name it; retain historical result scope |
| Result comparison incomplete | Required result, provenance or controlling institutional requirement is unresolved; a known deficient section can still determine the narrower default-target failure |
| Readiness evidence insufficient | Missing modality, exposure, incomplete section/task coverage, unstable conditions or absent valid scoring prevents the requested readiness inference |
| Observed task gap — reassessment needed | Eligible fresh task evidence shows a consequential omission, source error or delivery/control problem; specify the task and next probe without assigning a TDN |
| Replicated practice evidence — no TDN forecast | Different unseen prompts/occasions consistently demonstrate the stated task actions under recorded conditions; all relevant adverse runs are retained and remaining coverage/scoring limits are explicit |

An old official 4×4 outcome can be reported as having met that target without calling a future attempt ready. A higher university requirement can remain unresolved or unmet even when the default target was met. A complete mock may expose an important weakness without establishing official threshold failure; use observed task-gap language. If only rehearsal or incomplete evidence is available, do not mistake the absence of an observed weakness for evidence of adequate control.

### TD-R6 — Cap confidence by the weakest decisive dimension

Use R6's separate completeness, fidelity, independence, recency/replication, rating-quality and stability dimensions for the explicitly named claim. Confidence in observing a missing argument may be high while confidence in a TDN forecast is unavailable. Missing productive calibration caps a whole TestDaF threshold forecast irrespective of fluency or practice counts; adding a confidence adjective cannot activate that forecast. Give no numeric probability or synthetic TDN margin.

Retest when fresh relevant evidence conflicts, a source/task/format/rater changes, a condition is material, audio/capture fails, or current performance diverges from older results. Do not average dimensions or section strengths. Low evidence confidence describes the record, not the learner's proficiency. General C1/C2 observations remain provisional and activity-specific, with actual modalities and roles; they do not certify overall C2.

### TD-R7 — Report gaps and the next disconfirming test

Adapt R7's audit trail: goal and current controlling requirement; four separate sources/dates/attempt IDs; original input and condition registers; eligibility by claim; formative findings or established official outcomes; decision and confidence; qualified-rater/model provenance; adverse runs and anchor limits; and the next smallest fresh test that could change the decision. Report missing evidence before proposing more practice. A learner-reported deadline is context until the institution, stage, document form and exact deadline are verified; approximate result turnaround cannot settle document availability.

### Four-section readiness report

Populate every row; use `unknown` where necessary. Local completion and observed strengths never fill the official-result field. Targets below show the default and change only with a declared controlling requirement.

| Section | Target | Official result / provenance | Fresh task evidence / conditions | Eligibility / confidence | Gap and next test |
| --- | --- | --- | --- | --- | --- |
| Lesen | ≥4 | Value, format, source, sitting/date or unknown | Complete text/options, unchanged answers, exposure and actual time | Named claim state and limiting dimension | Fresh source/options check for the observed distinction |
| Hören | ≥4 | Value, format, source, sitting/date or unknown | Actual usable source audio, first responses, plays/time or unknown | Audio and claim limits explicit | New heard input under declared plays; text access stays a text alternative |
| Schreiben | ≥4 | Value, format, source, sitting/date or unknown | Complete prompt/sources/graphic, Original, time/aids/surface | Formative only without validated score basis | New source task targeting the consequential obligation |
| Sprechen | ≥4 | Value, format, source, sitting/date or unknown | Complete input, task phases, unchanged usable learner capture | Sound/continuity limits and rater provenance explicit | New matched recorded task with actual capture; actual turns for interaction |

Keep institutional acceptance/document timing, established target meeting and future-control evidence in separate report fields. Schedule targeted repair and a new matched task within the reliable capacity; use a full unseen mock when its eligible complete conditions would answer the remaining question. Completed study hours, app levels, self-confidence and model imitation are process reports. They cannot override an unknown section, a recent fresh task problem or unavailable grading calibration.
