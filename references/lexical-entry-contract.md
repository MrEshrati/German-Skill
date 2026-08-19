# Lexical and valency entry contract

**Snapshot:** 2026-08-19
**Purpose:** make noun, verb, meaning, usage, and collocation answers complete, source-aware, and learnable

## Evidence contract

Do not answer a lexical question from a translation equivalent alone. Establish the lemma, intended sense, grammatical behaviour, conventional combinations, register, and regional distribution that matter in the supplied context.

Use this lookup order when verification is needed:

1. **Context and sense:** identify the exact use in the learner's sentence. If several senses remain plausible, explain the most likely one and the contrast instead of merging their grammar.
2. **Forms and valency:** check IDS grammis, especially E-VALBU, for principal forms, syntactic complements, case/preposition, sense distinctions, passivisation, and style labels.
3. **Meaning and current use:** check the DWDS dictionary for meaning, morphology, labels, usage, and authentic examples.
4. **Collocation candidates:** inspect the DWDS word profile/corpus for statistically salient combinations in the intended sense. Frequency or co-occurrence is evidence of use, not proof that every combination is a fixed collocation or suitable for the target register.
5. **Orthography:** use the 2024 official rules and word list for spelling and punctuation questions.
6. **Regional status:** verify Austrian, German, or Swiss distribution with a source that actually distinguishes standard from colloquial or dialectal use.

E-VALBU covers a selected inventory rather than every German verb. Absence from it is not evidence that a verb or frame is invalid. Its sentence patterns are context-neutral baselines; an “optional” complement may still be recoverable or pragmatically required in a particular context.

Paraphrase dictionary definitions and create short original examples. Do not reproduce a dictionary article, a large corpus extract, or a provider task.

### Copyright-safe handling

Use IDS and DWDS as evidence, not as text banks. Paraphrase definitions, cite the exact entry, and write original examples. Short labels such as principal forms, case frames, and register markers may be reported as facts; do not copy a full dictionary article, a sequence of corpus examples, or a word-profile table. Follow the [IDS grammis legal notice](https://grammis.ids-mannheim.de/impressum), [DWDS terms of use](https://www.dwds.de/d/nutzungsbedingungen), [DWDS rights notes](https://www.dwds.de/d/urheberrechte), and [DWDS citation guidance](https://www.dwds.de/d/zitieren).

## Verb entry: required fields

Every full verb entry must support all fields below. Omit a field from the displayed answer only when it is genuinely inapplicable; never silently leave it unverified.

| Field | Required content |
| --- | --- |
| Headword | Infinitive, spelling, stress/pronunciation only when useful |
| Principal forms | Third-person present, Präteritum, Partizip II, and perfect auxiliary |
| Word structure | Separable or inseparable; relevant prefix behaviour |
| Reflexivity | Non-reflexive, obligatory reflexive, or optional/sense-dependent; accusative or dative reflexive pronoun where relevant |
| Sense ID and meaning | A concise label and paraphrase for each sense needed in context; do not combine frames from different senses |
| Valency frame | Required and optional complements, their semantic roles, and realisation as nominative/accusative/dative/genitive, prepositional phrase, infinitive, or clause |
| Governed preposition | Exact preposition and case for each fixed frame; distinguish it from a free place/time/manner supplement |
| Clausal realisations | Relevant *dass, ob,* W-clause, or *zu*-infinitive alternatives and correlates such as *daran* |
| Register and region | Neutral/formal/informal/technical/dated and Austrian/German/Swiss distribution when evidenced |
| Collocations | A small set of useful, sense-matched combinations; label corpus-based observations when material |
| Examples | At least one short original example for each taught frame, with a translation when the learner needs one |
| Contrast/error | A likely confusion, meaning change, or valency error when it helps the learner |
| Evidence | Direct sense/source URL, lookup date for evolving usage, and confidence; use explicit “none”, “not applicable”, or “not established” rather than a silent blank |

### Verb display template

```text
VERB — meaning in this context
Forms: er/sie/es … · Präteritum … · Partizip II … · auxiliary …
Structure: separable/inseparable · reflexive status
Sense: stable source sense ID or concise context label.
Frame: SUBJECT [role] + VERB + COMPLEMENT [role; requiredness; case/preposition]
Clausal realisations: dass/ob/W-clause/zu-infinitive and correlate, or not applicable/not established.
Register/region: …
Useful combinations: …
Examples: …
Watch out: …
Evidence: …
Confidence: high/medium/limited, with the reason for any limit.
```

### Model verb entry

**warten — to wait**

- **Forms:** *er wartet · wartete · hat gewartet*
- **Structure:** not separable; non-reflexive
- **Sense:** E-VALBU sense 2, spend time expecting a person, thing, or event.
- **Core frame:** *jemand/etwas wartet auf jemanden/etwas*; the subject names the waiting participant and the expected target is a prepositional complement with *auf + accusative*. The target belongs to the base frame but can be omitted in a general statement or when context makes it recoverable.
- **Clausal realisations:** the expected event may be a *dass*-, *ob*-, or W-clause, or a *zu*-infinitive; *darauf* can serve as the correlate, for example *Wir warten darauf, dass der Bus kommt.*
- **Register/region:** neutral in this sense; no regional restriction was established in the consulted IDS and DWDS entries.
- **Useful combinations:** *auf eine Antwort warten, lange warten, geduldig warten*
- **Examples:** *Ich warte auf den Bus.* — “I am waiting for the bus.” / *Wir warten noch auf eine Entscheidung.* — “We are still waiting for a decision.”
- **Watch out:** English *wait for* does not map to **für** here. The error *für den Bus warten* is a valency/preposition error, not merely a free case choice.
- **Evidence:** IDS E-VALBU [*warten*, lemma page](https://grammis.ids-mannheim.de/verbs/view/401186) for principal forms and [*warten auf*, sense 2](https://grammis.ids-mannheim.de/verbs/view/401186/2) for the complement frame and clausal realisations; [DWDS *warten*](https://www.dwds.de/wb/warten) for current meaning/use and corpus combinations; consulted 2026-08-19. Examples are original.
- **Confidence:** high for forms and the core *auf + accusative* frame; medium for corpus-derived combination ranking because the live corpus changes.

For a polysemous or alternant verb, show separate frames. For example, distinguish reflexive *sich an etwas (Akk.) erinnern* from causative *jemanden an etwas (Akk.) erinnern* rather than labelling *erinnern* simply “reflexive.”

## Noun entry: required fields

| Field | Required content |
| --- | --- |
| Headword | Correct spelling and capitalisation |
| Article and gender | *der, die,* or *das*; list legitimate regional gender variation when evidenced |
| Genitive singular | Give the form when useful or potentially irregular |
| Plural | Full plural form, including umlaut or unchanged plural; state “usually no plural” when sense-dependent |
| Meaning | Concise sense-specific paraphrase; countability where it changes use |
| Register and region | Neutral/formal/informal/technical/dated and Austrian/German/Swiss distribution when evidenced |
| Grammar pattern | Common case/preposition or complement pattern when conventional, e.g. *Entscheidung über + Akk.* |
| Collocations | Useful adjective-noun, verb-noun, or noun-preposition combinations in the intended sense |
| Examples | Short original examples showing article, number, and at least one useful combination |
| Contrast/error | Confusable word, false friend, gender/plural trap, or register issue when useful |
| Evidence | Direct source URL, lookup date for evolving usage, and confidence; use explicit “none”, “not applicable”, or “not established” rather than a silent blank |

### Noun display template

```text
ARTICLE + NOUN, PLURAL — meaning
Genitive singular: …
Register/region: …
Pattern: …
Useful combinations: …
Examples: …
Watch out: …
Evidence: …
Confidence: high/medium/limited, with the reason for any limit.
```

### Model noun entry

**die Entscheidung, die Entscheidungen — decision**

- **Genitive singular:** *der Entscheidung*
- **Sense:** in these examples, a choice or result reached after considering alternatives; institutional, legal, and sports uses must be checked separately before transferring their register or collocations.
- **Register/region:** neutral; broadly standard
- **Patterns:** *eine Entscheidung über etwas (Akk.); eine Entscheidung für/gegen etwas (Akk.)*
- **Useful combinations:** *eine Entscheidung treffen, zu einer Entscheidung kommen, eine Entscheidung begründen*
- **Examples:** *Die Entscheidung über den Antrag fällt nächste Woche.* / *Nach langer Diskussion haben wir eine Entscheidung getroffen.*
- **Watch out:** learn the noun with its support-verb combinations; a literal translation may select an unnatural verb.
- **Evidence:** [DWDS *Entscheidung*](https://www.dwds.de/wb/Entscheidung) for forms, meaning/use, and word-profile evidence; checked 2026-08-19. Examples are original.
- **Confidence:** high for article, forms, meaning, and the displayed patterns; medium for corpus-derived combination ranking because the live corpus changes.

## Collocation decision rules

1. Match the collocation to the intended sense and grammatical frame.
2. Prefer a small number of high-utility combinations to an unranked word cloud.
3. Treat automated corpus salience as a candidate signal; inspect authentic concordance context before calling an item natural for the target meaning and register.
4. Distinguish a free combination, a conventional collocation, a noun-verb combination, and an idiom when the distinction affects learning.
5. Never infer CEFR level from frequency rank alone and never turn a corpus count into a universal vocabulary requirement.
6. Give original examples that preserve the verified pattern without copying corpus sentences.

The current DWDS word profile is an automatically extracted syntactic-collocation resource. Human-review every candidate against its grammatical relation, intended sense, and concordance context; ordinary corpus results are not automatically sense-disambiguated.

## Regional-entry rules

- Label the status precisely: **standard in Austria**, **standard in Switzerland**, **standard in Germany**, **widely standard**, **regional colloquial**, or **dialectal** only when the source supports that distinction.
- A Germany-preferred form may be offered as a broadly recognised alternative, but it does not invalidate a documented Austrian or Swiss standard form.
- Keep orthographic conventions consistent. In Switzerland and Liechtenstein, official rules permit *ss* wherever other standard varieties use *ß*.
- If sources disagree or do not establish standard status, state the uncertainty instead of marking the form wrong.

## Quick-entry and full-entry modes

A user asking only “What does this mean here?” usually needs a concise contextual answer, not every field printed. Still check the fields that could change the answer. Show the full entry when the user asks to learn the word, requests a word card, supplies an error involving the word's grammar, or asks for regional/register detail.

## Acceptance checks

A lexical answer fails this contract if it:

- gives a verb without its auxiliary or principal forms when a full entry was requested;
- states a preposition without its case;
- calls every *sich* use “reflexive” without distinguishing optional or sense-specific frames;
- gives a noun without article and plural;
- mixes collocations from different senses;
- treats raw corpus frequency as a proficiency threshold;
- copies dictionary or corpus prose instead of paraphrasing and creating examples; or
- marks a documented regional standard form wrong because it differs from Germany-preferred usage.

## Sources

All sources were retrieved on 2026-08-19.

- **IDS-EVALBU:** Leibniz Institute for the German Language, grammis, [Wörterbuch zur Verbvalenz / E-VALBU](https://grammis.ids-mannheim.de/verbs/), [VALBU methodology](https://grammis.ids-mannheim.de/systematische-grammatik/2912), and [complement classes](https://grammis.ids-mannheim.de/systematische-grammatik/6468). The selected inventory supplies sense-specific structures, realisation rules, forms, passivisation, meaning, and style. Exact entries used for bundled checks: [*warten* lemma](https://grammis.ids-mannheim.de/verbs/view/401186), [*warten auf*, sense 2](https://grammis.ids-mannheim.de/verbs/view/401186/2), and [*teilnehmen an/bei*, sense 1](https://grammis.ids-mannheim.de/verbs/view/400947/1).
- **DWDS-LIVE:** Berlin-Brandenburg Academy of Sciences and Humanities, [DWDS project description](https://www.bbaw.de/forschung/digitales-woerterbuch-der-deutschen-sprache), [live dictionary](https://www.dwds.de/), [dictionary documentation](https://www.dwds.de/d/wb-dwdswb), [word-profile documentation](https://www.dwds.de/d/wortprofil), and [corpus documentation](https://www.dwds.de/d/korpora). Usage and corpus outputs evolve; automated data require sense/register review.
- **ORTHO-2024:** Council for German Orthography, [Official Rules 2024](https://www.rechtschreibrat.com/DOX/RfdR_Amtliches-Regelwerk_2024.pdf) and the [interactive IDS edition](https://grammis.ids-mannheim.de/orthos/).
- **IDS-STANDARD-VARIATION:** IDS grammis, [What is Standard German?](https://grammis.ids-mannheim.de/korpusgrammatik/4742) and related corpus-grammar material on regional standard variation. Unlike orthography, standard grammar is not fixed by one legally binding rulebook.
