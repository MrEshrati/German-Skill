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
