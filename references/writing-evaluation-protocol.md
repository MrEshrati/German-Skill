# Writing evaluation and feedback protocol

**Snapshot:** 2026-08-22  
**Purpose:** evidence-preserving CEFR B2 and provider-aligned writing assessment, correction, modelling, and transfer practice

Use this protocol for the implemented CEFR B2 and ÖSD/Goethe/telc B2 writing routes. Add `writing-provider-cards.md` and exactly one matching B2 profile when an exam-specific estimate is requested. Use `cefr-b2-standard.md` for a provider-neutral B2 interpretation and `error-taxonomy.md` for language-system diagnosis. General C1/C2 feedback instead uses the activity-profile procedure in [cefr-c1-c2-standard.md](cefr-c1-c2-standard.md); preservation principles may be reused without importing this B2 scoring workflow. TestDaF grading remains pending under [scope-routing.md](scope-routing.md).

The legacy artifact identifier `C1` below means the first minimal correction, **not CEFR level C1**. Keep that identifier for the existing B2 workflow; use descriptive labels in ordinary advanced feedback. This applicability clarification does not refresh the 2026-08-22 source snapshot.

## Outcome boundary

- A coach rating is provisional. Only authorised provider processes can issue an official exam result.
- Score only the learner's unchanged submission. Never score a correction, upgrade, model, translated version, or assisted rewrite as learner performance.
- A provider-specific task score needs the complete original prompt, unchanged response, provider, variant, and task. A pass estimate also needs every task or component required by that provider.
- When evidence does not support a single band, give the narrowest defensible adjacent-band range and state what would resolve it.
- Do not convert error counts, sophisticated-looking vocabulary, one complex sentence, or polish into a CEFR level or rubric band.

## 1. Build the evidence pack

Record these fields before rating:

| Field | Required evidence |
| --- | --- |
| Standard | Provider-neutral CEFR B2, or exact provider/variant/task and current rubric version |
| Prompt | Complete instruction, source/input, all content points/functions, named audience, and visible formatting directions |
| Response | Unchanged final learner text with line breaks, spelling, punctuation, deletions, and paragraphing preserved where available |
| Conditions | Timed/untimed; duration; paper/digital; notes, dictionary, spellcheck, translation, templates, feedback, copied text, or other assistance |
| Attempt identity | First draft, final exam-style submission, corrected draft, repeated prompt, or unseen parallel task |
| Decision requested | Language feedback, CEFR interpretation, task score, writing-module estimate, or broader exam-result check |

Do not ask again for information already present in the conversation. Ask one concise question only when the missing answer changes the applicable task, rubric, gate, or assessability.

### Missing-evidence fallbacks

| Missing evidence | Highest valid output |
| --- | --- |
| Provider unknown | Provider-neutral language feedback and provisional CEFR interpretation; no provider points or pass claim |
| Prompt incomplete or absent | Language, organisation, and register observations only where independently visible; no task fulfilment, provider points, or pass claim |
| Response edited, translated, or generated after the attempt | Feedback on the visible text; no claim about the learner's unaided or timed control |
| One task missing from a two-task module | Task-level estimate only; no writing-module pass claim |
| telc writing score without the other component totals | 0–45 writing estimate only; no standalone writing or whole-exam pass claim |
| Counting convention or boundary uncertain | Transparent coach count plus an uncertainty interval; do not force a zero-gate or pass decision |

If the original and rewrite are both available, label them separately as `O1` and `R1`. Preserve the original as the scoring object.

## 2. Preserve first, then count

### Original record

1. Assign the unchanged response an identifier such as `O1`.
2. Keep its original order, paragraphing, wording, casing, spelling, and punctuation.
3. Do not silently normalise apostrophes, hyphens, abbreviations, compounds, or whitespace before counting.
4. Cite only the short spans needed for rating and correction; do not needlessly reproduce a copyrighted public benchmark.

### Transparent coach count

When the provider has not published a detailed counting method, report a **coach count**, not an official count:

- count each whitespace-delimited orthographic token once;
- count a hyphenated or compounded form written without spaces as one token;
- count a number, abbreviation, email address, or URL without internal spaces as one token;
- ignore empty lines; punctuation attached to a token does not create another token;
- count the text as submitted before correction; and
- record any ambiguity that could change a published boundary.

Report, for example: `Coach count: 73 tokens under the stated rule; Goethe's public source does not publish a detailed counting convention, so the below-75 gate is boundary-uncertain.`

The count is task evidence, not a quality score. Do not invent an overlength penalty, a tolerance zone, or a provider gate that is absent from the selected card.

## 3. Map the prompt before judging language

Create one row per required function, point, or formal instruction:

| Requirement | Short learner evidence and location | Coverage | Development | Consequence |
| --- | --- | --- | --- | --- |
| Exact prompt function | Quote/paraphrase plus paragraph or sentence locator | adequate / partial / mentioned / missing / off-task | relevant detail, reason, example, result, or none | provider criterion affected, without double-counting |

Use the labels consistently:

- **adequate:** the requested function is recognisable, relevant, and developed enough for the selected rubric;
- **partial:** the function is attempted but incomplete, unclear, materially inaccurate, or insufficiently developed;
- **mentioned:** a phrase names the topic but does not perform or develop the function;
- **missing:** no identifiable attempt;
- **off-task:** content contradicts, replaces, or does not respond to the requested situation.

Map salutation, closing, subject line, stance, input reaction, audience, or country/experience requirements only when the actual prompt/provider requires them. Do not let a generally good paragraph compensate for a missing mandatory function unless the official rubric explicitly permits that trade.

## 4. Apply gates, criteria, and arithmetic in order

Use this fixed scoring order:

1. **Eligibility:** confirm provider, task, complete prompt, unchanged response, and scoring-object identity.
2. **Count:** record the coach count and any boundary uncertainty.
3. **Prompt map:** rate every requirement as adequate, partial, mentioned, missing, or off-task.
4. **Gate check:** apply only the selected provider's published topic, length, task-number, `n. b.`, or starred-zero rules.
5. **Criterion ratings:** judge each official criterion separately; never replace it with a blended general impression.
6. **Evidence justification:** record positive evidence, limiting/counterevidence, and communicative effect for every rating.
7. **Points:** use only the provider's permitted values and arithmetic. Keep derived calculations labelled as derived.
8. **Outcome:** state task score/range, applicable writing threshold, confidence, and whether a writing-module or pass estimate is valid from the available evidence.
9. **Teaching:** only after locking the original score, proceed to annotations, correction, model, and drills.

### Criterion evidence card

For each criterion, record:

| Field | Required content |
| --- | --- |
| Criterion and allowed bands | Exact selected provider criterion and permitted values |
| Rating | One band/point, or an adjacent-band range when genuinely unresolved |
| Supporting evidence | At least one concrete learner span or observable whole-text behaviour |
| Limiting evidence | At least one relevant weakness or explicit `none found in this sample` |
| Descriptor link | Why the evidence fits this band rather than the adjacent one |
| Confidence | high / medium / low, with the missing or ambiguous evidence named |

Do not reuse the same vague sentence as the sole justification for every criterion. A feature may legitimately affect more than one criterion, but explain the distinct effect under each and do not deduct it twice as if the rubric used error subtraction.

### Score and pass language

- Say `provisional provider-aligned estimate`, never `official score`.
- For ÖSD or Goethe, require both writing tasks before estimating the complete writing subtest/module.
- For telc, report the 0–45 contribution but never a standalone writing pass; the provider publishes component thresholds, not a writing-only threshold.
- State gates before totals. A high arithmetic subtotal cannot rescue a provider-published task zero or missing mandatory component.
- If a rating falls on a boundary, report the adjacent alternatives and the exact evidence that decides between them.
- A second pass by the same evaluator is a sensitivity check, not an independent rating. For consequential or borderline work, prefer a genuinely blinded second qualified rater; preserve criterion-level disagreement instead of forcing consensus.

## 5. Annotate observable writing problems

Provider criteria remain the scoring framework. The codes below support diagnosis and practice; they are not extra official criteria or point deductions.

### Writing-layer codes

| Code | Observable pattern | Boundary |
| --- | --- | --- |
| `W-PROMPT-MISS` | Required function/point absent | Use only against the complete prompt |
| `W-PROMPT-PART` | Required function attempted but incomplete or underdeveloped | Distinguish from a mere wording error |
| `W-OFFTOPIC` | Response or substantial content does not address the assigned topic/occasion | Apply provider gate only when its own definition is met |
| `W-SITUATION` | Topic retained but communicative situation, purpose, or recipient is wrong | Especially important where provider rules separate topic from situation |
| `W-GENRE` | Required text-type convention absent or incompatible | Do not impose conventions from another provider |
| `W-LENGTH` | Published length instruction or gate is at risk | Include count rule and uncertainty |
| `W-ORG` | Macro-organisation, progression, or paragraph function is unclear | Use `REF-COH`/`LINK-SEM` for local reference or relation problems |
| `W-ARG` | Claim, reason, example, or consequence does not support the intended argument | Do not reward length without relevance |
| `W-STYLE` | Wordiness, repetition, opacity, or awkwardness weakens effect without being a narrower grammar/lexis/register error | Style is not a demand for native-like elegance |

Use the existing language codes in `error-taxonomy.md` for morphology, syntax, valency, case, word order, agreement, reference, connectors, lexical sense/collocation, register/pragmatics, orthography, punctuation, and regional variation. Prefer the narrowest observable code.

### Impact tags

| Tag | Meaning |
| --- | --- |
| `BLOCKS` | Intended meaning or required function cannot be recovered |
| `DISTORTS` | Meaning, stance, actor, time, scope, or relation is materially changed |
| `STRAINS` | Meaning is recoverable but reader effort or appropriateness is materially affected |
| `LOCAL` | Local blemish with little effect on task success or understanding |

Each annotation must contain the locator and exact short span, intended meaning/function, primary code, impact, minimal correction, short explanation, and recurrence evidence if available. Do not infer a knowledge gap, transfer cause, or stable weakness from one occurrence. Consolidate repeated instances of one pattern rather than covering the text in duplicate labels.

Prioritise: task/situation failures; blocked or distorted meaning; recurrent high-utility language patterns; organisation/register that limits the rubric; then local polish.

## 6. Keep four artifacts separate

| Artifact | Permitted changes | Scoring status |
| --- | --- | --- |
| **Original `O1`** | None | The only learner performance scored |
| **Minimal correction `C1`** | Repair grammar, lexis, spelling, punctuation, and necessary local register while preserving the learner's ideas, stance, order, and approximate scope | Never rescore as learner performance |
| **B2 upgrade `U1`** | May reorganise, clarify, and develop existing ideas; every material addition or changed claim is disclosed in a change ledger | Newly assisted text; never learner-performance evidence |
| **Model `M1`** | A fresh, clearly labelled response to the prompt showing one defensible B2 solution | Coach-authored example; never attributed to the learner or used to raise `O1` |

The minimal correction must not silently supply a missing prompt point. Insert `[content needed: …]` or explain the gap outside the text. If a B2 upgrade adds a reason, example, function, or factual claim, list it under `Added/developed by the coach`.

One correct model is not the answer key. Avoid formulaic memorisation, unnecessary C1 ornament, and vocabulary that the learner cannot explain or reuse.

## 7. Turn feedback into a transfer test

Select two to four priorities from the criterion evidence and annotations. For each priority, use:

1. **current evidence:** the short original span and its task effect;
2. **target:** the criterion feature or language relationship to control;
3. **retrieval:** a brief cue-recall, contrast, or reconstruction item;
4. **controlled rewrite:** revise the relevant sentence or move without copying the model;
5. **new context:** produce the same function with different content, recipient, or lexical material; and
6. **parallel task:** complete an unseen prompt under the intended conditions.

A corrected same-text rewrite shows supported revision, not independent transfer. A repeated familiar prompt is practice evidence. Update confidence only after a novel matched task, and distinguish untimed control from timed control.

Written corrective feedback has positive average effects on later L2 accuracy across controlled studies, but the literature does not establish one universally best feedback type for every German B2 learner. Match explicitness and quantity to the observed pattern, then test the result rather than promising an effect.

## 8. Required evaluation output

Use this order and omit a scoring field only when it is explicitly marked not assessable:

1. **Basis and limits:** provider/CEFR standard, task, rubric snapshot, conditions, missing evidence.
2. **Original identity and count:** `O1`, transparent coach count, boundary note.
3. **Prompt coverage map:** every required point/function with evidence.
4. **Gate check:** each applicable provider gate and result.
5. **Criterion table:** rating/range, positive evidence, limiting evidence, adjacent-band reason, confidence.
6. **Arithmetic and provisional outcome:** permitted points, threshold relevance, and exact limitation on any pass language.
7. **Priority annotations:** codes, impacts, minimal fixes, pattern explanation.
8. **Minimal correction `C1`:** ideas preserved; missing content not invented.
9. **Optional B2 upgrade `U1`, then separate model `M1`:** label both clearly, disclose additions in `U1`, and always keep `M1` distinct from learner performance.
10. **Drill and novel retest:** two to four priorities plus the condition for reassessment.

Lock items 1–6 before producing items 7–10. Never revise the original score upward because the correction or model is stronger.

## 9. Scorer calibration protocol

For a public sample or local calibration set:

1. verify provider, prompt, task type, rubric version, and whether the published judgment is current;
2. hide published scores/commentary and rate the unchanged text;
3. record criterion evidence and uncertainty before seeing the anchor;
4. reveal the official judgment and compare by criterion, not only total;
5. diagnose whether disagreement came from prompt mapping, gate interpretation, descriptor interpretation, evidence weighting, or arithmetic;
6. do not alter the source's official score, and do not force a match by importing another rubric;
7. repeat on borderline and missing-prompt cases; and
8. retain exact agreement, adjacent-band agreement, unresolved differences, and source limitations.

Analytic criteria reduce neither rater judgment nor severity differences to zero. Evidence from writing-rating research supports explicit criterion use, independent evidence notes, and uncertainty reporting; it does not validate a deterministic or official machine score.

## 10. Failure checks

Reject an evaluation that:

- scores without the complete prompt or silently reconstructs missing instructions;
- blends ÖSD, Goethe, telc, or CEFR criteria;
- applies a length or zero rule from another provider;
- counts errors instead of applying descriptors;
- cites no learner evidence for a band;
- gives points not permitted by the official grid;
- treats an unscored exemplar as a calibrated anchor;
- calls a same-evaluator second look independent;
- scores the correction/model as the learner's work;
- supplies missing content inside a supposedly minimal correction;
- diagnoses transfer, attention, or a knowledge gap from surface form alone; or
- claims overall readiness from one familiar or assisted writing sample.

## Research basis and limits

- **LUMLEY-2002:** Lumley, “Assessment criteria in a large-scale writing test: what do they really mean to the raters?”, *Language Testing* 19(3), 246–276, [DOI 10.1191/0265532202lt230oa](https://doi.org/10.1191/0265532202lt230oa). Think-aloud evidence from four experienced raters supports examining how criteria are interpreted; it is not provider calibration.
- **ECKES-2008:** Eckes, “Rater types in writing performance assessments: A classification approach to rater variability”, *Language Testing* 25(2), 155–185, [DOI 10.1177/0265532207086780](https://doi.org/10.1177/0265532207086780). Sixty-four active raters showed distinguishable weighting patterns across nine criteria; this supports criterion-separated evidence and disagreement audit, not a score-correction formula.
- **KNOCH-2009:** Knoch, “Diagnostic assessment of writing: A comparison of two rating scales”, *Language Testing* 26(2), 275–304, [DOI 10.1177/0265532208101008](https://doi.org/10.1177/0265532208101008). In one English EAP setting, more explicit descriptors improved differentiation and reliability; the study does not authorise adding criteria to a provider rubric.
- **BROWN-LIU-NOROUZIAN-2026:** Brown, Liu, and Norouzian, “Effectiveness of written corrective feedback in developing L2 accuracy: A Bayesian meta-analysis”, *Language Teaching Research* 30(3), 1357–1389, [DOI 10.1177/13621688221147374](https://doi.org/10.1177/13621688221147374). Fifty-two controlled studies support moderate, durable average accuracy benefits; the evidence does not identify one best method for an individual German B2 learner.

Provider task rules, bands, gates, and public-sample limits come from the official sources in `writing-provider-cards.md`. Empirical studies inform only the coach protocol and uncertainty boundary; they never override an official provider rubric.
