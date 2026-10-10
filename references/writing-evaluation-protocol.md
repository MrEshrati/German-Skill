# Writing evaluation and feedback protocol

**Snapshot:** 2026-08-22  
**Purpose:** evidence-preserving CEFR B2 and provider-aligned writing assessment, correction, modelling, and transfer practice

The historical body below supports CEFR B2 and ÖSD/Goethe/telc B2 writing. Add `writing-provider-cards.md` and exactly one matching B2 profile for a B2 exam estimate. Use `cefr-b2-standard.md` for a provider-neutral B2 interpretation and `error-taxonomy.md` for diagnosis. The independently dated TestDaF/C1–C2 extension at the end enables formative writing feedback with its own cards and source contract; it does not import the B2 grids or enable official-equivalent TDN grading. See [scope-routing.md](scope-routing.md).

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

## TestDaF and advanced writing extension — 2026-10-10

Use this extension for TestDaF writing or ordinary academic C1/C2 writing. Select [digital](testdaf-writing-digital.md) or [paper](testdaf-writing-paper.md) only when the format changes the work. Use the independent [writing ledger](testdaf-writing-source-ledger.md), [advanced feedback research/examples](advanced-writing-feedback.md), and [academic functions](academic-language-functions.md). This extension provides strategies, original practice and formative criterion evidence. It does not supply an official-equivalent TDN scoring engine, a complete mock or readiness prediction.

### Preserve, assess, then teach

1. **Identify the object.** Preserve the unchanged original with paragraph/sentence locators. Record task, format if relevant, target, actual timing, source exposure, dictionary/translation/AI/template help and revision history. An assisted or generated text remains assessable as text; it cannot establish the learner's unaided control. Ask only for indispensable missing evidence and continue useful observations that do not depend on it.
2. **Retain the complete input.** Keep the exact prompt, audience/purpose, every source text, complete figure and its title, axes, labels, legend, units, dates, sample/base and source note. A transcription or table adaptation must be declared. Missing input limits prompt/source-fidelity judgement; do not reconstruct a source from the learner's answer. A missing digital task prevents a complete writing-section judgement.
3. **Count transparently.** Use the historical whitespace-token coach convention when no published detailed rule is available, preserving the original. Distinguish a minimum, approximate range and an original practice instruction using the selected card. Counts are descriptive evidence; no imported B2 shortness zero, tolerance or raw-to-TDN formula.
4. **Map requirements and propositions.** Use one row per actual required function and source-supported proposition, with learner locator and adequate/partial/mentioned/missing/off-task status. Separate whether a requirement is addressed from whether its meaning is accurate. For argument tasks check claim → reason → evidence/example → qualification/reply where the prompt warrants it; do not require a canned five-paragraph essay. For synthesis, organise the relevant contribution of each input around the question instead of joining unrelated summaries.
5. **Audit fidelity.** Track who says what, measured versus proposed outcomes, group/base, unit, time, polarity, causality, conditions and uncertainty. Distinguish percentage points from relative change; preserve different sample bases. A graphic trend cannot prove a benefit mentioned only as an opinion. Source fidelity may require repairing content, even when every sentence is grammatical. Flag copying/over-close wording with evidence, without inventing a similarity percentage or provider penalty. Correct numbers, names and necessary terms need not be replaced with awkward synonyms.
6. **Lock formative assessment.** Use only the selected public criteria, with positive evidence, counterevidence and effect for each. Mark unavailable criteria/inputs explicitly. Keep task fulfilment/source fidelity, organisation, lexical precision/register, and grammatical control distinct as coaching dimensions; these are not an invented weighted official rubric. General C1/C2 observations use the [activity-profile procedure](cefr-c1-c2-standard.md). Report activity-specific strengths/gaps and uncertainty, not a whole-level certificate. Do not invent TDN points/bands from word count, error count, linguistic complexity, public unscored models or B2 arithmetic. Lock this record before teaching.
7. **Prioritise repair.** Choose the smallest useful set of consequential source/task problems, recurrent high-utility language patterns and organisation/register issues. Cite the original span and impact. Diagnose an observable error before proposing a causal hypothesis; one error cannot establish a knowledge, memory or transfer deficit. A qualified independent reader may help with consequential borderline work; another pass in the same automated context is not independent calibration.
8. **Separate revision artifacts.** Apply the labels below. Preserve every assessment of the original; a stronger coach rewrite cannot raise it. Do not fill missing prompt content under the label minimal correction. Explain an incorrect source claim and show its repair separately rather than silently replacing the original's stance. Added reasons, examples, qualifications or source interpretations in an upgrade must be disclosed. Broader C2 enrichment remains optional for the ≥4-per-section admission target.
9. **Check new performance.** Use a short retrieval/contrast and learner rewrite, followed by a new matched prompt with new sources under declared conditions. Same-text revision measures supported revision. A later check records its actual delay; repeated-content retention and a new task's transfer remain separate. No fixed hours, feedback dose or revision success proves future TestDaF readiness.

### Artifact labels and delivery

| Human-facing artifact | Meaning | Evidence status |
| --- | --- | --- |
| Original | Unchanged learner submission | Only this declared attempt supplies original performance evidence |
| Minimal correction | Local language repair retaining recoverable ideas, stance and structure; unresolved content gaps remain annotated | Assisted correction; source-content repairs identified separately |
| C1-target rewrite / C2-target rewrite | Optional coach-assisted reformulation for the selected activity, with disclosed additions and changes | Teaching design, not proof of a CEFR level or unaided learner skill |
| Fresh model | Independently composed example answering the prompt, with its own declared source use | Coach-authored example; neither an official benchmark nor the learner's work |

Legacy B2 identifiers O1/C1/U1/M1 remain intact. In advanced delivery, **C1 alone is never a label for minimal correction**; spell out Minimal correction or CEFR C1-target rewrite. A learner asking for “C1 correction” may mean a level-target rewrite: infer from context and label the result explicitly. Offer only the artifact requested or useful to the current goal; do not bury brief feedback in four unsolicited full rewrites.

Deliver the assessment basis/limits, transparent count where useful, prompt/source map, criterion evidence and priorities before revision. Then supply the selected correction/rewrite/model with a brief change ledger and a new unsolved practice item. If sources are missing, give visible language/organisation feedback now and keep source fidelity unavailable. See [original learner prompts](academic-writing-practice.md) and the separate [coach guide](academic-writing-coach-guide.md); withhold model answers and task-specific repair guidance until the original attempt is captured.
