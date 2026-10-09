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

## Advanced academic listening extension — 2026-10-09

**Status:** original diagnostic design for academic German. This dated extension supplements the historical listening protocol; its newly inspected records do not overwrite the earlier research dates. Use [listening strategy cards](listening-strategy-cards.md) and the selected verified TestDaF format card for exact task mechanics. The shared E0–E5 ladder and state codes remain authoritative. C1/C2 stretch work may involve extended argument, multiple voices, qualification or combined sources; these are curriculum choices, not a validated difficulty algorithm or requirements imposed on every 4 × TDN 4 learner.

### Audio evidence and support conditions

- Retain usable audio, its actual version, speakers, task, all response material and private key. A production script or transcript alone supplies **receptive text evidence**, not evidence that the learner recognised spoken language. If the coach cannot access the audio, state that limit; do not claim to have heard a recording or verified its delivery.
- Record what the learner actually heard: number of plays known in advance, completed plays, pauses, replay windows, speed changes, device/channel problems, speaker changes and interruptions. Separate those observations from an unverified official-platform assumption. Use the selected card for response windows and whether another play is permitted.
- Preserve the unchanged first-play response, confidence, notes and working/final mark **before** the next play, transcript, translation, correction or model notes. In a planned two-play condition, preserve first- and second-play answers separately; first play of planned double play is not automatically equivalent to announced single play. A second play required by the verified standard task remains part of its original assessment condition; an extra teaching replay is a changed condition.
- Keep a transcript and the coach rationale private until the learner's audio attempt is captured. After that, a transcript contrast can test wording/source mapping. It changes the item to familiar assisted work; successful reading does not establish accurate hearing, identify a precise perceptual cause or replace the original result.
- For combined inputs, retain every written source, figure and audio segment, including what was visible before/during playback. Record which source supplied each answer premise. A written figure cannot establish that an audio-only qualification was understood.
- Distinguish a listening problem from productive formulation and recording. A learner can understand a proposition but struggle to spell, phrase or enter the answer; use a smaller meaning contrast when needed and retain its assistance record.

If no usable audio can be delivered, offer an explicitly labelled **transcript-based language analysis** or an audio-production specification. Do not silently present a written script as a completed listening exercise, timed listening evidence, a real play or a provider-compatible audio mock.

### Academic listening overlays on existing states

The labels below describe an observed task demand. They do not add psychological traits, infer a CEFR level or convert practice accuracy to TDN.

| Descriptive overlay | Shared state to investigate | Smallest useful contrast | Limit |
| --- | --- | --- | --- |
| Spoken form and segmentation | ACCESS-AURAL, then LEX/SYN if meaning still breaks | Contrast the preserved audio answer with a short replay and only then the transcript; test a new utterance containing the relevant boundary | Transcript success leaves segmentation, lexical access, attention and signal quality as alternatives |
| Speaker/source tracking | REF or MODEL; MAP when ownership is already understood | Reconstruct who asserts, quotes, challenges or qualifies the target claim; retain the source's actual spoken cue | The last speaker and a nearby name are not automatic owners of every proposition |
| Stance and commitment | SYN or MODEL; MAP for changed answer force | Compare possible, established, proposed, necessary and rejected claims, including the scope of negation | Prosody may contribute, but a script cannot verify the delivered prosody or an unheard cue |
| Extended argument and relation | MODEL or INFER after premises are recognised | Outline only the relevant claim, objection, reply and condition; justify any multi-window bridge | Remembering two keywords does not establish the causal/concessive relation |
| Recovery after a missed stretch | LOCATE or MODEL; keep ACCESS-AURAL/NOTE-LOAD alternatives | Compare what was understood before and after the loss and whether the next structural cue restored the topic | One lapse does not establish a stable attention or memory deficit |
| Selective note cost | NOTE-LOAD | Compare matched **novel** clips with/without a fixed compact note protocol, counterbalancing order | More words, tidier notes or same-clip improvement do not prove better comprehension |
| Written/audio source integration | REF, MODEL or INFER; TARGET if the requested comparison is misunderstood | Tag premises by source and distinguish agreement, addition and contradiction | A true written fact cannot substitute for missing audio evidence |
| Response field and transfer | ADMIN or TARGET; assess comprehension separately | Compare intended proposition with the recorded answer and actual response rule | Typed practice cannot verify official saving/navigation or paper transfer behaviour |

### Selective notes as a testable coach procedure

This is original instructional design, not an officially required TestDaF note method. Start with the actual question or academic purpose. Try a compact trace of **source → claim → relation/qualification → requested detail**. Write only what helps the response: a speaker initial, contrast arrow, date/quantity, condition or unresolved marker may be enough. Do not require a full transcript, a fixed word quota, Cornell columns or a particular note language.

Keep the learner's notes exactly as produced. Judge whether they preserve the needed meaning, source, polarity, unit and temporal status, and whether later relevant content was missed while writing. Missing detail in notes alone does not prove it was unheard. If the learner already captured the target proposition, investigate option mapping or response formulation before reteaching all of the lecture.

To test note cost, design comparable unseen clips for the same target, content load, speaker clarity, play condition and response form. Alternate which clip receives the note protocol and reverse order on a later pair. Record topic familiarity and any delivery difference. Compare relevant answers and evidence, missed later propositions, note usefulness and reported burden; these are observations, not a validated memory score. A small pilot can motivate another test, not establish that a method causes improvement. Keep practising only when novel results support its usefulness; reduce writing when its cost appears consequential.

### Original microprobe specifications: learner delivery first

These are **original, provider-neutral prototypes**, not playable assets, official tasks or calibrated C1/C2 items. A coach must make and verify actual audio from the private specifications below before treating them as listening practice. Keep the script and key hidden, deliver only the instruction and needed written material, capture the response, then expose the minimum repair. Speaker identities must be audibly distinguishable where the task depends on them. Record any synthetic/teacher-recorded delivery and verify that wording and speaker labels were rendered accurately; do not invent duration or accent authenticity.

| ID | Learner instruction, without script/key | Diagnostic purpose and fresh check |
| --- | --- | --- |
| AL1 | Listen and state who proposes what, including any condition. | Source ownership and commitment; later use a new topic, separated source mentions and an attributed objection without a supplied map. |
| AL2 | Listen and select whether passing the data on is unrestricted, conditional or ruled out. Give the condition if one is stated. | Negation/condition scope; after any repair, use a new construction and speaker, not a memorised echo. |
| AL3 | Listen and report the supported relationship between the events; name one conclusion the recording does not establish. | Temporal versus causal integration; use new events with the same inferential demand and no prompted premise list. |
| AL4 | Written notice: *Der Lesesaal schließt freitags um 18 Uhr.* Listen and state whether the proposed event can occur there under the stated conditions. | Combined-input source tracking; retain the notice and audio premise separately, then test a fresh schedule with a different relation. |
| AL5 | Listen and note only information needed to state the planned trial and its limitation. | Selective note cost; compare a second **novel** clip under a counterbalanced note/no-note design, not two plays of the same clip. |
| AL6 | Listen to the discussion and state the resulting position, acknowledging the objection and any condition. | Extended speaker/argument/stance integration; optional more demanding retest adds a reported source without increasing unsupported inference. |

### Private production scripts and evidence — reveal after the attempt

The scripts and keys in this section are **coach-only** material. They are not text to show before an audio attempt. Each key follows from the entire supplied script; a new or faulty recording must be checked again rather than assumed to match it.

| ID | Original production script | Private evidence/key and competing interpretation |
| --- | --- | --- |
| AL1 | One speaker: *Frau Roth möchte die Beratung ausweiten. Herr Seifert schlägt zunächst einen befristeten Versuch vor, allerdings nur, wenn zusätzliches Personal verfügbar ist.* | Roth wants expansion; Seifert proposes a temporary trial conditional on extra staff. Unconditional expansion by Seifert swaps source and removes the condition. |
| AL2 | One speaker: *Die Daten dürfen nicht ohne Zustimmung weitergegeben werden. Mit Zustimmung ist die Weitergabe für dieses Projekt zulässig.* | Conditional: disclosure is allowed for this project with consent. “Always prohibited” ignores the second clause; “unrestricted” removes consent and project scope. |
| AL3 | One speaker: *Die Befragung wurde im März abgeschlossen. Das neue Beratungsangebot begann erst im April. Ob es die Zufriedenheit verändert hat, wurde bisher nicht untersucht.* | Survey completion preceded the service. Neither an improvement nor a causal effect is established; the missing evaluation is explicitly stated. |
| AL4 | One speaker: *Die Gruppe plant ihr Treffen für Freitag um siebzehn Uhr dreißig. Es dauert eine Stunde und muss vollständig im Lesesaal stattfinden. Eine Ausnahme von der Schließzeit gibt es nicht.* | No: the hour runs to 18:30, beyond the written 18:00 closure, and neither relocation nor an exception is available. Preserve both sources; the notice alone lacks duration. |
| AL5 | One speaker: *Ab November testen zwei Seminare die neue Plattform für sechs Wochen. Die Teilnahme ist freiwillig. Wir erfassen nur die Nutzung; bessere Prüfungsergebnisse lassen sich damit nicht nachweisen.* | November; two seminars; six-week voluntary trial; usage is recorded, not a demonstrated exam-outcome gain. Notes need not reproduce every word; these requested propositions and their limitation control the answer. |
| AL6 | Two clearly identified speakers. Weber: *Ein zusätzlicher Abendtermin könnte Studierenden mit Berufstätigkeit helfen. Die höheren Personalkosten sprechen gegen einen sofortigen dauerhaften Ausbau.* Malik: *Den Einwand halte ich für berechtigt. Trotzdem befürworte ich einen Versuch für ein Semester, sofern die Finanzierung gesichert ist. Über eine dauerhafte Fortsetzung sollten wir erst nach der Auswertung entscheiden.* | Weber suggests a possible benefit and objects to immediate permanent expansion. Malik accepts the cost objection and supports a one-semester trial conditional on funding; permanent continuation is deferred until evaluation. Acknowledging cost is not rejection of the trial; trial support is not permanent approval or a proven benefit. |

For any additional options, write the complete private rationale for **each** before delivery. Keep all options parallel and exactly one defensible answer unless the verified selected task explicitly requires several. Repair an ambiguous original item; do not force a key by inventing a premise. These short scripts cannot establish full-task endurance or readiness.

### Fade support and distinguish retention from transfer

First repair may use an extra teaching replay, a short chunk, a transcript contrast or a jointly completed speaker map. Record it as E2 familiar supported work. This does not recategorise a standard task's required second play as teaching assistance. Then hide the specific cue and test new content with matched demands; successful novel work may support E3. Do not combine transcript-supported success with single-play scores as though conditions were identical.

Restore the selected format's verified length, play count, input visibility, timing and response procedure only when those conditions are actually available. E4 concerns that complete unseen task, not a typed script, a teacher's estimated duration or an unofficial interface. General academic listening can proceed without a format decision; exact exam controls require the chosen verified card.

At a later check, record the **actual delay**. Recalling the earlier clip/notes tests retention of that content; a new clip tests performance on new content. A later new speaker, topic, genre or source arrangement samples E5 transfer only within that range. Include both where useful and fade transcripts/replays/model notes visibly. No universal optimal replay quota, note language, vocabulary threshold, schedule or hours-to-C1/C2 conversion follows from these records. An original practice percentage, corrected script or strategy explanation cannot establish TDN 4/5, overall C2 or university admission.

### Newly inspected listening research and applicability

Reviewed **2026-10-09**. Summaries below are deliberately compact; the overlays, note trial and microprobes are original coach design. None validates this diagnostic system, a German C1/C2 algorithm or TestDaF scoring. The two syntheses overlap substantially and are not independent replications. Historical citations retain their earlier retrieval dates.

**LIST-R-JIN-WEBB-META-2024 — full primary synthesis.** Twenty-one studies (N = 1,992) compared note/no-note conditions across varied educational levels and reading, listening or mixed L2 input. Pooled immediate learning was positive and heterogeneous; the listening-input average was smaller than the overall average. Only three studies supplied delayed results, so the synthesis pooled immediate outcomes. It establishes neither durable transfer nor an advanced-German advantage for a fixed note method. [Publisher full text](https://www.cambridge.org/core/journals/studies-in-second-language-acquisition/article/effectiveness-of-note-taking-through-exposure-to-l2-input-a-metaanalysis/C5CA68C9A1B1E873754EFCFEFF55A005), Method, Results and Limitations.

**LIST-R-NOROUZIAN-META-2025 — abstract plus primary supplement.** This multivariate/multilevel update includes 27 studies and 55 retained effects, adjusts dependence/design differences and analyses baseline-to-post-test change. The authors' supplement reports an uncertain high-intermediate/advanced gain and only three studies/four later-test effects. Its estimates are not interchangeable with the earlier immediate-only pooled contrast. The full article was unavailable through the inspected publisher route; the abstract and detailed author-hosted supplement were inspected. Exact delay distributions and durable advanced listening transfer remain unverified. [Publisher abstract](https://onlinelibrary.wiley.com/doi/10.1111/modl.12985), [primary supplement](https://rnorouzian.github.io/m/p.html), §§3, 8.1.1, 8.2.8.

**LIST-R-IRGIN-EAP-2025 — full adult primary study.** Forty-five Turkish university EAP learners, aged 18–20, completed a 14-week English listening/note course and IELTS pre/post tests. English-note, mixed-language-note and no-note groups were self-selected; all received instruction. Post-test differences favoured note groups, but there was no randomised untreated comparison, verified CEFR sample or delayed/novel-genre transfer test. It motivates checking note-language fit, not prescribing monolingual or mixed-language notes or attributing causal improvement to them. [Publisher full text](https://journals.sagepub.com/doi/full/10.1177/00336882251322253), Methodology and Results/Discussion.

**LIST-R-HOLZKNECHT-REPLAY-2024 — full primary reinspection.** In 306 Austrian secondary learners, mostly aged 16–17, counterbalanced English B2-target Matura multiple-choice and note-completion tasks compared announced single/double play. Double play improved final performance; first play of planned double play differed from single play. Strategy/anxiety questionnaires changed modestly. This was a same-session condition study, not a delayed learning/transfer intervention or adult German C1/C2 validation. Keep replay and announced-play conditions visible instead of treating scores as equivalent. [Institutional accepted text](https://eprints.lancs.ac.uk/id/eprint/200100/1/Holzknecht_Harding_Repeating_the_listening_text_AAM.pdf), manuscript pp. 9–13, 21–23.

The bounded recommendation is to try selective notes and purposeful support, then check fresh unaided performance and later retention/transfer separately. Do not average the syntheses, turn the update's model percentages into a personal success probability, infer advanced proficiency from an EAP enrolment, or import the English task calibration into German.

### New listening source records

These independent records are dated 2026-10-09; document versions are fixed, while access and the research base can develop. The source table describes actual inspection, not every cited underlying study. Titles, metadata and summaries are kept compact to leave room for the consolidated ledger.

| ID | Issuer / evidence type | Title and version | Direct URL / landing URL | Retrieved | Supported use and location | Mutable / access status |
| --- | --- | --- | --- | --- | --- | --- |
| LIST-R-JIN-WEBB-META-2024 | Jin and Webb; Cambridge / primary meta-analysis | *The effectiveness of note taking through exposure to L2 input: A meta-analysis*, SSLA 46(2), 404–426; online 2023, issue 2024; DOI 10.1017/S0272263123000529 | [Publisher full text](https://www.cambridge.org/core/journals/studies-in-second-language-acquisition/article/effectiveness-of-note-taking-through-exposure-to-l2-input-a-metaanalysis/C5CA68C9A1B1E873754EFCFEFF55A005) | 2026-10-09 | Immediate-outcome scope; Method, Results, Limitations | Fixed research; full publisher text inspected |
| LIST-R-NOROUZIAN-META-2025 | Norouzian, Jin and Webb; Wiley / primary update and authors' supplement | *Increasing meta-analytic quality: A multivariate multilevel meta-analysis of note-taking through exposure to L2 input*, Modern Language Journal; first published 2025-02-09; DOI 10.1111/modl.12985 | [Abstract](https://onlinelibrary.wiley.com/doi/10.1111/modl.12985) / [Supplement](https://rnorouzian.github.io/m/p.html) | 2026-10-09 | Different estimand, sparse later evidence, advanced subgroup; supplement §§3, 8.1.1, 8.2.8 | Fixed research; abstract plus detailed primary supplement inspected; full-article link redirected to abstract |
| LIST-R-IRGIN-EAP-2025 | Irgin; SAGE / primary study | *Note-taking in Academic Listening: A Translanguaging Perspective*, RELC Journal OnlineFirst, 2025-02-25; DOI 10.1177/00336882251322253 | [Publisher full text](https://journals.sagepub.com/doi/full/10.1177/00336882251322253) | 2026-10-09 | Self-selection and population/measurement limits; Methodology, Results/Discussion | Fixed research; full publisher text inspected |
| LIST-R-HOLZKNECHT-REPLAY-2024 | Holzknecht and Harding; Lancaster/Wiley / primary study | *Repeating the listening text: Effects on listener performance, metacognitive strategy use, and anxiety*, TESOL Quarterly 58(1), 451–478; DOI 10.1002/tesq.3249 | [Accepted text](https://eprints.lancs.ac.uk/id/eprint/200100/1/Holzknecht_Harding_Repeating_the_listening_text_AAM.pdf) / [Institutional record](https://eprints.lancs.ac.uk/id/eprint/200100/) | 2026-10-09 | Announced play/replay contrast; manuscript pp. 9–13, 21–23 | Fixed research; full accepted text and institutional metadata inspected |
