# Receptive-skill diagnostic protocol

## Purpose

Use this protocol to explain and repair reading or listening errors without inferring an invisible trait from one wrong answer. Diagnosis is an iterative evidence-to-intervention process. Task results are observations under stated conditions; they do not by themselves prove a stable vocabulary, inference, attention, memory, or metacognitive deficit.

Load `reading-strategy-cards.md` or `listening-strategy-cards.md` for the selected modality and the chosen provider profile whenever exact mechanics matter.

## Minimum artifact

Record, as applicable:

- complete text or usable audio, task instruction, stem, all options, and key;
- unchanged learner response and confidence before feedback;
- provider, variant, task, delivery mode, and scored response location;
- unseen or familiar status, timing, number of plays, preview, notes, dictionary use, interruptions, and equipment quality;
- intended working answer and final recorded or transferred answer.

With an answer list alone, the cause is **UNRESOLVED**. Ask for the missing artifact rather than inventing why an option is right or wrong. With a transcript but no audio, analyse wording and mapping but do not diagnose listening access.

## Evidence ladder

| Level | Evidence | Permitted conclusion |
| --- | --- | --- |
| E0 | Answer or score only | Correct/incorrect only; cause unresolved |
| E1 | Complete artifact and conditions | Item-level observation and plausible alternatives |
| E2 | Same-item contrast: option hidden, evidence span, untimed/replay/transcript/short chunk | Tentative condition-sensitive hypothesis; item is now familiar |
| E3 | Novel matched probes with support faded | Pattern supported across novel items |
| E4 | Unseen provider-compatible timed task with real plays and response procedure | Timed control demonstrated for that task distribution |
| E5 | Later task with different topic, genre, speaker/accent, or response format | Transfer demonstrated within the sampled range |

Use the confidence language **unresolved**, **plausible**, **supported across novel items**, **timed control demonstrated**, or **transfer demonstrated**. Do not assign fixed probabilities.

## Diagnostic tree

```text
Wrong scored response
├─ Did the final mark differ from the intended working answer?
│  └─ Yes → ADMIN
├─ Can the learner accurately paraphrase the instruction, stem, and response rule?
│  └─ No → TARGET
├─ Hide the options: can the learner state the needed proposition and identify evidence?
│  ├─ No
│  │  ├─ form is not reliably identified → ACCESS-PRINT or ACCESS-AURAL
│  │  ├─ word/sense, clause relation, or reference breaks → LEX, SYN, or REF
│  │  ├─ local sentences work but gist/structure/stance/relation does not → MODEL
│  │  ├─ evidence is present but the licensed connection is missed → INFER
│  │  └─ relevant evidence is not found or wrong segment selected → LOCATE
│  └─ Yes
│     └─ evidence maps to the wrong choice after feature comparison → MAP
├─ Do several matched novel items succeed untimed but fail timed?
│  └─ Yes → TIMED
└─ Does supported success disappear on a later novel distribution?
   └─ Yes → TRANSFER; otherwise retain UNRESOLVED or the supported earlier state
```

Stop at the earliest state the evidence establishes. A downstream wrong choice does not erase an upstream access or parsing problem, and correct guessing does not prove the intended process.

## Observable state codes

| Code | Observable breakdown | Smallest useful probe | Do not overclaim |
| --- | --- | --- | --- |
| `ADMIN` | Intended answer differs from scored mark; blank, shifted row, double mark, or mode rule missed | Compare working trace with scored surface and numbering | Not a comprehension failure unless both also failed |
| `TARGET` | Instruction, stem polarity/scope, reuse rule, or requested form misunderstood | Learner paraphrases rule before viewing content/options | Not a language-process diagnosis yet |
| `ACCESS-PRINT` | Written form is not identified reliably | Word/phrase recognition and morphological boundary probe | Do not infer dyslexia or a clinical condition |
| `ACCESS-AURAL` | Spoken form is not identified reliably | Audio–transcript contrast, recognition, then new speaker/phrase | Transcript success does not localise the exact aural cause |
| `LEX` | Contextual sense or paraphrase is unavailable | Sense choice and original-context paraphrase | One word does not establish vocabulary size |
| `SYN` | Negation, modality, agreement, clause scope, or relation breaks the proposition | Minimal contrast plus whole-clause paraphrase | Do not call every grammar error a global grammar deficit |
| `REF` | Pronoun, demonstrative, ellipsis, or speaker/source is attached incorrectly | Identify antecedent/source and justify from agreement/discourse | Nearby noun is not automatic antecedent |
| `MODEL` | Local propositions are understood but gist, structure, temporal/causal relation, or stance is not integrated | Option-hidden retell, section labels, timeline, speaker map | “Weak comprehension” is too broad |
| `INFER` | Necessary bridge is missed or background plausibility replaces evidence | State premises and shortest licensed inference chain | Do not reward an inference the input does not license |
| `LOCATE` | Relevant span/window is not found or wrong one selected | Evidence-location trace untimed and timed | Slow reading alone is not a locate failure |
| `MAP` | Evidence is understood before options but mapped to a distractor | Compare actor, action, polarity, time, scope, degree, and stance for every option | Do not reteach the whole text when option control failed |
| `NOTE-LOAD` | A fixed note protocol may aid external memory or consume attention | Counterbalanced matched novel clips with and without notes | One clip cannot prove note benefit or a memory weakness |
| `TIMED` | Reliable novel untimed work degrades repeatedly under matched timing | Several comparable untimed/timed items | Do not infer processing speed from one slow item |
| `TRANSFER` | Success remains tied to familiar content, support, speaker, genre, or format | Later novel item with support removed | Same-item correction is not transfer |
| `UNRESOLVED` | Available evidence supports multiple causes | Run the smallest contrast separating the leading alternatives | Uncertainty must be reported, not guessed away |

Use modality-specific tags such as `READ-STRUCT`, `READ-CONSTRAINT`, `READ-DICTIONARY`, or `LISTEN-SPEAKER` as descriptive refinements only after the shared state is established.

## Distractor codes

Assign a code only when the stimulus and rationale demonstrate it.

| Code | Mechanism | Rejection question |
| --- | --- | --- |
| `DIST-KEYWORD` | Repeated word, different proposition | Does the actor/action/relation actually match? |
| `DIST-PARTIAL` | One clause is true but the complete option is not | Is every required clause supported? |
| `DIST-TRUE-ELSEWHERE` | True detail from the wrong segment or question | Does this detail answer this stem at this location? |
| `DIST-ACTOR` | Wrong actor, speaker, source, or referent | Who owns the claim or action? |
| `DIST-POLARITY` | Negation or positive/negative stance reversed | What is affirmed, denied, or rejected? |
| `DIST-SCOPE` | Quantity, certainty, frequency, modality, or degree changed | Are `some/all`, `may/must`, or strength preserved? |
| `DIST-TIME` | Time, sequence, or status changed | Is this past, current, planned, predicted, or conditional? |
| `DIST-RELATION` | Cause/effect, condition/result, concession, or comparison reversed | Which relation connects the propositions? |
| `DIST-OVERCLAIM` | Evidence supports a narrower claim | What is the smallest proposition actually licensed? |
| `DIST-NO-EVIDENCE` | Plausible world knowledge without textual/audio support | Which exact span or audio event licenses it? |
| `DIST-NEARBY-Q` | Answers a nearby but different question | What information type did the stem request? |
| `DIST-LITERAL` | Literal gloss replaces contextual/metaphorical meaning | What meaning does the surrounding discourse require? |

Every incorrect option requires its own rationale. Do not infer that all distractors in a provider or live exam use a mechanism because it appeared in a public model.

## Discriminating probes

### Reading

1. Hide options and request a one-sentence answer plus the minimum evidence span.
2. Ask for paragraph functions or a two-column speaker/position map.
3. For reference, require antecedent plus agreement and discourse justification.
4. For sentence insertion, test both boundaries of the gap.
5. For selective matching, list all mandatory constraints and mark each pass/fail.
6. Compare intended response with final paper/digital record.
7. Compare novel untimed and timed items only after accurate untimed work is stable.

### Listening

1. Preserve the first-play answer and confidence before any replay.
2. Ask for an option-hidden gist or proposition.
3. Use the transcript only after the audio attempt; immediate transcript success supports an aural-access hypothesis.
4. Use a short audio chunk to test segmentation, then a novel chunk or speaker to reduce familiarity.
5. Build a speaker/source map or event timeline for discourse integration.
6. Compare evidence understanding with option selection to isolate `MAP`.
7. Test one fixed concise note protocol on counterbalanced matched clips.
8. Compare working mark and scored surface under the provider's actual response procedure.

A replay changes the condition and may change first-pass strategy. Record **first-pass condition sensitivity** when it helps; do not name a precise cause without the next probe. If chunks succeed but whole discourse fails, keep retention load, attention, recovery, integration, and note cost as alternatives until separated.

## From diagnosis to intervention

| Supported state | First repair | Novel retest |
| --- | --- | --- |
| `TARGET` | Teach the exact task rule and have the learner paraphrase it | Same response rule, different original content |
| `ACCESS-AURAL` | Connected-speech discrimination and spoken-form retrieval | New sentence and speaker containing the target pattern |
| `LEX/SYN/REF` | Focused meaning, clause, or reference contrast | New proposition with the same governing feature |
| `MODEL` | Gist/section map, timeline, cause chain, or speaker-stance map | Different topic and text/audio structure |
| `INFER` | Separate stated premises, necessary bridge, and plausible background | New item requiring the same length of licensed bridge |
| `LOCATE` | Purpose-led text/audio navigation and evidence-window marking | Different layout or genre with the same search demand |
| `MAP` | Proposition-feature comparison and explicit distractor falsification | New options with different surface vocabulary |
| `ADMIN` | Numbering, blank convention, and transfer/marking audit | Original mock with a deliberate skipped item |
| `TIMED` | Accurate short sets, then gradually restore full limit and task length | Complete unseen task under real conditions |
| `TRANSFER` | Vary topic, genre, speaker, accent, and response format while fading support | Later unseen task without coaching |

Treatment follows diagnosis. Do not prescribe generic “more practice” when a smaller repair is supported, and do not preserve a strategy that does not improve novel performance.

## Security and original-material contract

- Link to official public samples; analyse them through task IDs, locations, and paraphrased rationales rather than republishing passages, recordings, transcripts, or option sets.
- Refuse leaked, recalled, secure, or unlawfully shared material.
- Label generated work **original, provider-neutral practice**, or **original provider-compatible practice** only after current mechanics are verified. Never call it official or empirically calibrated.
- Create exactly one defensible key. Make distractors plausible but false, grammatically parallel, free of length/style giveaways, and accompanied by a written rationale.
- Preserve the answer and confidence before feedback. Familiar or revealed items are deliberate-practice evidence, not readiness evidence.

## Research basis and limits

The protocol draws on the following peer-reviewed primary research and reviews, checked 2026-08-22:

- Harding, Alderson, and Brunfaut (2015), [“Diagnostic assessment of reading and listening in a second or foreign language: Elaborating on diagnostic principles”](https://doi.org/10.1177/0265532214564505), *Language Testing*, 32(3). It supports iterative, targeted diagnosis and cautions that higher-level subskills do not operate as clean isolated traits.
- Rupp, Ferne, and Choi (2006), [“How assessing reading comprehension with multiple-choice questions shapes the construct: a cognitive processing perspective”](https://doi.org/10.1191/0265532206lt337oa), *Language Testing*, 23(4), 441–474. It supports separating comprehension from assessment-specific option processing.
- Holzknecht and Harding (2024), [“Repeating the listening text: Effects on listener performance, metacognitive strategy use, and anxiety”](https://doi.org/10.1002/tesq.3249), *TESOL Quarterly*, 58(1), 451–478. Its 306 Austrian secondary-school participants show that repetition can affect both scores and strategy; this does not establish the same effect for German B2 providers.
- Dalman and Plonsky, [“The effectiveness of second-language listening strategy instruction: A meta-analysis”](https://doi.org/10.1177/13621688211072981), *Language Teaching Research*. The positive average and substantial moderators support adaptable strategy instruction, not universal tricks.
- Jin and Webb (2024), [“The effectiveness of note taking through exposure to L2 input: A meta-analysis”](https://doi.org/10.1017/S0272263123000529), *Studies in Second Language Acquisition*, 46(2), 404–426. The effects vary by input, treatment, and measure; the listening-specific average was smaller than the overall average.

Most empirical studies concern languages and populations other than German B2 candidates. Their process distinctions guide diagnostic design; their effect sizes, item difficulty, and population conclusions must not be transferred directly to ÖSD, Goethe, telc, or an individual learner.

## Advanced academic reading extension — 2026-10-09

**Status:** original diagnostic and practice design for academic German, with separately inspected reading research. The historical protocol and 2026-08-22 source records above remain intact. This extension concerns **reading**; it does not refresh the earlier listening research or prescribe new listening procedures. Use [the advanced competence reference](cefr-c1-c2-standard.md) to interpret activity-level evidence, [academic language functions](academic-language-functions.md) for meaning-preserving reformulation, and the selected [reading card](reading-strategy-cards.md) for verified task mechanics.

Select the challenge from the learner's observed problem. An admission-target task requires the actual TestDaF reading demand, not every C2 stretch below. More demanding work may involve longer discourse, competing source positions, qualified argument, or less explicit relations; these are **curriculum choices**, not a required word count, difficulty algorithm, or official level assignment. Do not infer TDN, overall C1/C2, future readiness, or university admission from these probes or a practice percentage.

### Preserve the long-text artifact and first attempt

Extend the minimum artifact only where the task needs it:

- Retain the complete passage, paragraph boundaries, headings, source labels, quoted speakers, captions/footnotes and accompanying material that can affect the answer. An isolated sentence may omit the qualification or source boundary that controls its meaning.
- Record each text/source separately. Distinguish the passage author's position, an attributed study finding, a quoted participant's opinion, and the learner's inference. A citation does not automatically make every surrounding sentence that source's claim.
- Preserve the exact stem, polarity, requested information, options or response fields, key and unchanged learner answer. Record the working answer and final recorded answer separately when both are available.
- Keep unseen/familiar status, actual timing, aids, notes, assistance, screen/paper conditions, interruptions and source access attached to the attempt. Revealing a paragraph, translation, source map, answer or rationale changes the evidence state; later success cannot replace the first attempt.
- Record claimed prior topic familiarity without treating it as a measured knowledge score. If a technical concept or ambiguous stimulus prevents interpretation, keep the diagnosis unresolved rather than attributing the failure to language alone.

The **E0–E5 ladder remains the authority**. A source map made together is E2 analysis of familiar content. A fresh matched text with faded support can test E3; only a complete unseen task under the verified response and timing conditions can supply the relevant E4 evidence. E5 transfer describes the new sampled distribution, not every academic discipline or exam form.

### Academic reading overlays on the existing codes

These labels refine an established state; they are not independent psychological traits or a second scoring system. Several explanations may still fit the same item.

| Descriptive overlay | Shared state to investigate | Small discriminating probe | Boundary |
| --- | --- | --- | --- |
| Source ownership | REF or MODEL; MAP if ownership is understood before options | Mark who asserts each relevant proposition, where the source boundary starts/ends, and whether another voice endorses, reports or contests it | One wrong name does not prove a general inability to evaluate sources |
| Commitment and stance | SYN or MODEL; MAP for an option's altered force | Paraphrase what is possible, established, proposed, required or rejected; preserve hedge, negation and scope | Recognising a hedge word does not establish the scope of the whole claim |
| Long-text cohesion/reference | REF or MODEL | Trace the antecedent of a pronoun, summary noun, ellipsis or proposition reference across the relevant paragraphs; test alternatives against the discourse | Neither the closest noun nor grammatical agreement alone settles reference |
| Argument/counterargument | MODEL | Label the function of each relevant span: claim, evidence, objection, reply or qualification; then state the author's resulting position | A quoted objection is not automatically the author's conclusion; paragraphs need no fixed five-part pattern |
| Multi-span inference | INFER, after the premises are understood and located | List the separate premises and the shortest connection that licenses the requested conclusion; identify a tempting unsupported extension | A coherent story, background fact or causal explanation is not textual evidence by itself |
| Paraphrase equivalence | LEX or SYN; MAP when the text proposition is already understood | Compare actor, action, polarity, time, quantity, certainty, source and relation between passage and paraphrase | Shared vocabulary is insufficient; different wording is not automatically a contradiction |
| Task/option control | TARGET or MAP | State the requested information without options; then compare each whole option with the evidence and stem | An option true elsewhere may still fail this question; a correct guess does not identify the reading process |
| Digital/paper recording | ADMIN, with TARGET if the instruction is misunderstood | Compare the intended response with the actual recorded field/mark under the selected format's verified procedure | A navigation/entry observation does not establish a reading deficit or an official interface rule |

If an oral retell or written explanation is itself difficult, do not automatically recode that production difficulty as a reading failure. Use a smaller meaning comparison or pointing-to-evidence probe while retaining its assistance record. Reading understanding, productive formulation and successful option selection are separate observations.

### Evidence and rationale contract for academic items

The following is a **coach procedure**, not an official TestDaF solution algorithm:

1. Establish the question's target before choosing a strategy. A request for an author's final position, a stated detail, paragraph function or an inference can require different evidence. No universal order of passage-first or question-first reading is prescribed.
2. Locate the smallest **sufficient** evidence set. It may be one span or several non-adjacent spans. Add context when a source boundary, antecedent, concession or condition controls the answer; do not crop away an inconvenient qualification.
3. Reconstruct the supported proposition in plain terms. Preserve source, participants, direction, polarity, temporal status, quantity, commitment and relation. Keep a source's warranted strong claim strong; do not insert hedges mechanically.
4. For inference, distinguish what is stated, the licensed connecting step and what remains unknown. A prediction or background association can guide a search, but it must be checked against the passage before becoming an answer. Do not supply a missing premise from unannounced specialist knowledge.
5. Compare the complete proposed answer or option with both the evidence and the stem. For a multi-clause option, all required parts must fit. For sentence/paragraph placement, justify both surrounding boundaries and the wider discourse role rather than matching one repeated noun.
6. Give an evidence-grounded rationale for the key and each competing option, using the existing distractor codes only where demonstrated. A negative or unavailable-information response, when the selected task allows one, requires the task's verified distinction; absence of a supporting sentence alone must not be treated as an explicit contradiction.

If two answers remain defensible because the original item is underspecified, flag the ambiguity and repair the **practice item**. Do not invent a rationale to make the supplied key appear inevitable. Complete original passages and keys are supplied separately; these short probes do not constitute full provider tasks or calibrated difficulty.

### Compact original probes and fresh transfer

All German material below is **original, provider-neutral micropractice**. These probes target a contrast after the original attempt is preserved. They are not official tasks or sufficient evidence of exam readiness.

| Probe input and request | Supported contrast / repair | Fresh matched check |
| --- | --- | --- |
| *Der Senat hält den Ausbau für notwendig. Die Bibliotheksleitung empfiehlt zunächst einen befristeten Versuch.* Identify which source expresses necessity and which recommends a trial. | The Senate expresses necessity; the library management proposes a temporary trial. Neither position should be silently assigned to the other source. | Use two new source positions in separated paragraphs, including one quoted objection; identify the final position without the earlier source-map cue. |
| *Die Daten deuten darauf hin, dass einzelne Erstsemester von dem Angebot profitieren könnten.* Compare with *Alle Studierenden profitieren nachweislich von dem Angebot.* | The latter adds a population-wide, established benefit; the source only suggests a possible benefit for some first-year students. Identify both population and commitment changes. | Use a different topic and hedge construction; request the narrowest faithful paraphrase with no supplied hedge list. |
| *Die Bibliothek verlängerte ihre Öffnungszeiten. Die Cafeteria änderte ihren Speiseplan. Diese Verlängerung wurde nach vier Wochen überprüft.* Identify what was reviewed and justify the summary noun. | The extension of opening hours, not the changed menu, supplies the antecedent. The nominal reference and discourse relation matter together. | Introduce two plausible events across paragraphs; justify the reference from the complete context or keep it unresolved if the text does not decide. |
| Span A: *Die Befragung fand im Oktober statt.* Span B: *Das neue Programm begann im November desselben Jahres.* State only the temporal relation licensed by both. | The survey preceded the programme's start. No result about programme effectiveness follows from these two statements. | Change the events, paragraph separation and date expression; retain the same inferential demand without signalling which spans to join. |
| *Die Verfasserin erkennt die höheren Personalkosten an. Dennoch unterstützt sie einen befristeten Versuch, sofern die Finanzierung gesichert ist.* State the objection and final qualified position. | She acknowledges the cost objection and supports a temporary trial conditional on secured funding. The concession is not a rejection of the trial or unconditional approval. | Use a new objection/reply structure with the source's conclusion earlier in the text; avoid relying on the last sentence as a universal answer shortcut. |
| Stem: which group reported a preference? Text: *In der freiwilligen Befragung bevorzugte die Mehrheit der Teilnehmenden die neuen Öffnungszeiten.* Compare *die Mehrheit der Befragten* with *alle Studierenden der Hochschule*. | Only the first preserves the sampled group and quantity. Its correct scope does not establish that the procedure improves grades or includes the entire university. | Use new surface vocabulary and one partly true two-clause option; justify each clause against the new stem and text. |

For a longer original passage, preserve paragraph IDs and separate the public learner sheet from a coach key. The key should list evidence spans, proposition boundaries, any licensed inference and every option's supported/unsupported features. A learner summary may omit material that its question does not request; judge against the actual target rather than requiring a complete essay for a selective item.

### From assisted repair to matched unseen performance

Retain the original intervention logic and make the support visible:

- Use the smallest useful contrast first: hide options, unpack a hedge, trace one referent or ask whose claim is being reported. Record the prompt and response before revealing the answer.
- Explain the strategy's purpose and the observed problem it may address. Modelling, annotated maps and collaborative reasoning are teaching; record their contribution instead of treating them as independent learner evidence.
- Hide the model, fade the specific cue and retest on new content. Match relevant demands such as genre, lexical/syntactic load, passage organisation, question target, number/location of required spans and response format. These are design checks, not empirical equivalence or a validated difficulty scale.
- Keep length/timing/aids unchanged when testing the effect of a strategy where feasible. If they change, record the change and keep competing explanations. Do not diagnose a stable speed, memory or attention deficit from one easier untimed reread.
- Check later with a fresh task and record the actual delay and retained assistance. No universal repetition quota, vocabulary threshold, reading rate or optimal interval is prescribed. Distinguish familiar-item repair, new-item performance under similar demands and transfer to another genre/source arrangement.
- Continue a tactic only when the relevant new performance supports its usefulness. A correct same-item answer after a rationale has been shown does not verify skimming, scanning, highlighting, self-questioning or another tactic as the cause of improvement.

### Keep response administration and reading distinct

Use only the selected format's currently verified card for task types, response actions, navigation, timing and aids. Paper handling and digital interaction need their own trace. Do not assume backward navigation, automatic saving, drag-and-drop behaviour, a transfer window or scoring treatment from a generic practice interface.

Record what the learner intended, what was actually entered/marked, and what interface behaviour was directly observed or officially documented. A skipped item, altered selection, field mismatch or interruption can coexist with a comprehension problem; retain both observations when independently evidenced. If the official behaviour is unavailable, practise a labelled provider-neutral recording check and keep official compatibility unresolved. A browser recreation is original practice, not the official platform or proof of an authentic timed exam condition.

### Newly inspected reading research and applicability

Reviewed **2026-10-09**. Both full texts below were inspected through primary publisher/institutional sources. These summaries are deliberately compact; the diagnostic overlays and probes above are original coach design. They support trying and checking purposeful instruction, not an experimentally validated German C1–C2 diagnostic algorithm, a compulsory strategy package, or TestDaF calibration. The intervention is a separate later study; its strategy selection was informed by the same authors' meta-analysis, so it is not an independent replication of that synthesis's strategy ranking.

**READ-R-YAPP-META-2021 — systematic meta-analysis.** Forty-six studies (6,675 learners) sampled secondary/higher education, mixed experimental/quasi-experimental and within-group designs, and varied proficiency. Strategy instruction was assessed with standardised/local comprehension tests. The positive pooled result (g = .91) was heterogeneous; standardised measures yielded smaller effects. Delay/transfer: no pooled retention/far-transfer estimate or uniform German C1/C2 sample was established. Small samples and incomplete task descriptions limit interpretation. [Full text](https://research-portal.uu.nl/ws/files/110304632/art00007.pdf), printed pp. 160–165, 175.

**READ-R-YAPP-HE-2023 — higher-education intervention.** The 801 Dutch first-year undergraduates, aged 17–22 with mixed entry backgrounds, received seven weeks of English strategy instruction. Alternate CAE forms sampled B2–C1 demands, not verified individual levels. Three waves compared pre-course/course growth, without a randomised untreated group; improvement increased during the course. Delay/transfer: the post-test was one week later, with no subsequent retention or new-discipline test. Missing occasions (359 learners) and digital-first/paper-later administration limit interpretation; this was not German/TestDaF validation. [Full text](https://journals.sagepub.com/doi/pdf/10.1177/1362168820985236), printed pp. 1460–1467, 1472–1473.

**Advanced applicability gaps:** neither record validates this coach's state codes, causal diagnosis for an individual, C2 text/source synthesis, the microprobes, TestDaF timing or practice-to-TDN conversion. The study's separate test forms are useful evidence beyond one corrected passage, but do not show sustained independent performance across academic genres. A research average or an institution's expected entry level must not replace the learner's unchanged artifacts and novel retests. Historical diagnostic and multiple-choice sources above retain their original dates and bounded claims.

### New reading source records

The records below are separate from the historical source snapshot. Document versions are fixed research publications; access routes and subsequent research can change. Retrieving a source does not establish every uninspected study it cites.

| ID | Issuer / evidence type | Title and version | Direct URL / landing URL | Retrieved | Supported use and printed location | Mutable / access status |
| --- | --- | --- | --- | --- | --- | --- |
| READ-R-YAPP-META-2021 | Yapp, de Graaff and van den Bergh; John Benjamins / primary systematic meta-analysis; publisher version in Utrecht repository | *Improving second language reading comprehension through reading strategies: A meta-analysis of L2 reading strategy interventions*, Journal of Second Language Studies 4(1), 154–192; online 2021-04-16; DOI 10.1075/jsls.19013.yap | [Full text](https://research-portal.uu.nl/ws/files/110304632/art00007.pdf) / [Publisher record](https://benjamins.com/catalog/jsls.19013.yap) | 2026-10-09 | Bounded strategy-instruction synthesis and heterogeneous measures/designs; §§2.1–3.1, 4.1, pp. 160–165, 175 | Fixed article; research-developing. Full repository text and publisher metadata inspected; publisher download requires authorisation, repository supplied the inspected text |
| READ-R-YAPP-HE-2023 | Yapp, de Graaff and van den Bergh; SAGE / primary intervention study | *Effects of reading strategy instruction in English as a second language on students' academic reading comprehension*, Language Teaching Research 27(6), 1456–1479; online 2021, issue 2023; DOI 10.1177/1362168820985236 | [Publisher PDF](https://journals.sagepub.com/doi/pdf/10.1177/1362168820985236) / [Utrecht publication record](https://research-portal.uu.nl/en/publications/effects-of-reading-strategy-instruction-in-english-as-a-second-la/) | 2026-10-09 | Population, course/trend comparison, alternate forms, one-week post-test and limitations; §§III–VI, pp. 1460–1473 | Fixed article; research-developing. Full publisher PDF and institutional metadata inspected; plain publisher DOI-page access returned an internal error, not a full-text restriction |
