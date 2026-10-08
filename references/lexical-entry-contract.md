# Lexical and valency entry contract: foundations and academic German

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

## Advanced academic lexical extension — 2026-10-08

**Independent review:** 2026-10-08. This extension adds general academic German coaching through C1–C2; it leaves the 2026-08-19 snapshot, entry fields, examples, source IDs, and their historical evidence intact. It supplies language-reference evidence and original coaching design, not a universal advanced word list or TestDaF scoring rule. Use the [advanced construct](cefr-c1-c2-standard.md) for activity-level interpretation and the [academic functions](academic-language-functions.md) for argument, evidence, data, and attribution work.

The verb and noun contracts above still govern full academic entries. A familiar word used precisely can be the right choice for an advanced task. Do not require a C1/C2 vocabulary count, rare-word quota, ornamental idioms, or a synonym change merely to make a response look advanced.

### Context answer, pattern lesson, or full entry

Choose the smallest useful answer as an **original coach procedure**:

- **Quick context answer:** identify the intended sense, explain the immediate meaning or correction, give the relevant case/frame if it changes the answer, and cite material verification. For “What does *Annahme* mean here?”, explain the proposition being assumed before expanding to unrelated senses.
- **Pattern lesson:** teach the selected meaning and construction with an original contrast and retrieval task. Label it a scoped pattern lesson; it does not claim to be a complete word card.
- **Full entry:** when the learner requests a word card, systematic learning, or a full comparison, display all applicable fields above. Add the academic overlay below. Never use brevity to hide unresolved valency, sense, or register evidence.

For every mode, preserve the learner's original sentence and distinguish **grammatical acceptability**, **conventional usage/naturalness**, **register/audience fit**, and **task value**. A grammatically possible substitution may change the claim, sound unusual in the intended sense, or obscure who supplied the evidence. Keep valid regional standards and uncertainty labels from the foundational contract.

### Academic overlay for full entries

Add these fields when they help the intended use; they supplement, rather than replace, the required morphology and valency:

| Field | What to establish |
| --- | --- |
| Communicative job | Reporting a source, describing a basis, proposing an interpretation, comparing, qualifying, or recommending; show whose position it is. |
| Meaning boundary | What the word commits the speaker to in this sentence; distinguish observation, assumption, inference, and stronger evidential claims. |
| Construction and co-text | Teach the sense with its participants, case/preposition, correlate, and useful local combination; separate a dictionary-attested frame from a corpus candidate or original example. |
| Paraphrase boundary | State which reformulations preserve participants, direction, negation, qualification, numerical scope, and attribution, and which alter them. |
| Register and discipline | State only evidenced labels. A technical use in one discipline does not automatically govern ordinary academic prose. Give a plain alternative when it communicates the same meaning. |
| Word family | Verify each derivative/compound's spelling, word class, forms, sense, and construction separately; a shared root is a learning connection, not proof of identical meaning or valency. |
| Evidence status | Exact source/sense and date; corpus and query conditions if actually inspected; separate confidence in forms/frame from uncertainty about frequency, regional preference, or register. |
| Retrieval and transfer | A short meaning-to-form or construction prompt, followed by a fresh topic/audience task; keep cues, corrections, and later unaided evidence distinct. |

### Full adjective entries

An advanced adjective card must establish the **lemma and intended sense**, relevant comparative/superlative forms or limitations, attributive/predicative/adverbial uses needed in context, complement pattern with preposition and case, possible clause/correlate construction when verified, register/region, sense-matched combinations, an original example, a meaningful contrast, and dated evidence/confidence. Mark inapplicable or unestablished fields explicitly. Do not infer that every adjective accepts every complement or that every adjective is freely gradable. IDS distinguishes different adjective-group expansions and their lexical restrictions; inspect the actual item before teaching its construction. [LANG-LEX-06](https://grammis.ids-mannheim.de/sgt/2263).

### Verified pattern seeds

These are **scoped construction illustrations**, not full entries or frequency-ranked academic collocations. Meanings/frames below are language-reference evidence; the German sentences and teaching contrasts are original. Complete the full-entry fields when a learner requests a card.

| Item and selected sense | Verified pattern and forms | Original academic example / boundary |
| --- | --- | --- |
| *beruhen*, E-VALBU sense 1: have a basis | *beruht · beruhte · hat beruht*; non-reflexive, inseparable; *etwas beruht auf etwas (Dat.)*; *darauf, dass …* also realises the basis. [LANG-LEX-01](https://grammis.ids-mannheim.de/verbs/view/401510/1) | *Die Schätzung beruht auf einer kleinen Stichprobe.* Names the basis; inspect its quality separately. |
| *ableiten*, E-VALBU sense 2: draw an inference | *leitet ab · leitete ab · hat abgeleitet*; separable; *jemand leitet etwas (Akk.) aus etwas (Dat.) ab*; the result can be a *dass*-clause. IDS labels this sense *bildungssprachlich* and also records less frequent *von + Dat.* [LANG-LEX-02](https://grammis.ids-mannheim.de/verbs/view/401536/2) | *Aus diesen Zahlen leitet die Autorin ab, dass zusätzliche Lernräume nötig sind.* Keep the author's inference separate from the numbers themselves. |
| *sprechen*, E-VALBU sense 17: count as an argument | *spricht · sprach · hat gesprochen*; non-reflexive; *etwas spricht für/gegen jemanden/etwas (Akk.)*. A clause realising the prepositional complement uses *dafür/dagegen, dass …*; IDS separately permits a following subject clause, as in the original illustration *Für den Vorschlag spricht, dass er schnell umsetzbar ist*. [LANG-LEX-03](https://grammis.ids-mannheim.de/verbs/view/400904/17) | *Die geringe Beteiligung spricht gegen diese Erklärung.* This weighs evidence; check the supplied reasons before strengthening the conclusion. |
| *die Annahme*, here Duden sense 3: an assumed view | Genitive *der Annahme*; plural *die Annahmen*; *die Annahme, dass …*. Acceptance/receipt senses are separate. [LANG-LEX-04](https://www.duden.de/rechtschreibung/Annahme) | *Das Modell enthält die Annahme, dass alle Gruppen gleich gross sind.* The spelling *gross* is a valid Swiss convention; keep the learner's orthographic variety consistent. |
| *abhängig*, here Duden sense 1a: conditioned/influenced | *abhängig von + Dat.* in the selected use; dependency, employment, and addiction senses must not be merged. [LANG-LEX-05](https://www.duden.de/rechtschreibung/abhaengig) | *Die Aussagekraft ist von der Auswahl der Befragten abhängig.* Identify what depends on what before attempting a paraphrase. |

These source entries do not establish an exam vocabulary list, relative corpus rank, or universal register preference. No DWDS concordances or live word-profile results were inspected for these seeds.

### Precision, paraphrase, and evidence words

Apply the following **original coach design** to a supplied source and unchanged learner response:

1. Mark the source proposition and its owner. Ask whether the learner is reporting it, interpreting it, or adding a recommendation. Do not choose a reporting verb that silently endorses a quoted claim.
2. Compare the proposed wording with the actual evidence. A cautious formulation can still be misleading if it adds an unsupported relationship; a stronger formulation can be appropriate when the source establishes it. Explain the specific change rather than treating all stronger words as wrong.
3. Prefer a construction the learner can use accurately. Repair missing participants, case, collocation, and scope before adding lexical variety. Transparent repetition can preserve a technical distinction or referent.
4. For a nominal/verbal paraphrase, reconstruct who does what to whom, on which basis, and with what qualification. Verify the noun's complements independently instead of copying a verb frame into a noun phrase.
5. Preserve attribution and evidential limits in both the minimal correction and an optional advanced reformulation. If a new word changes certainty, stance, or causal commitment, disclose that change and require supporting source evidence.

**Original miniature source:** A campus survey records sixty respondents; forty prefer longer library opening hours. It reports preferences and gives no causal experiment or population-wide estimate.

- Faithful attribution: *In der Befragung bevorzugen vierzig von sechzig Teilnehmenden längere Öffnungszeiten.*
- Bounded recommendation: *Diese Antworten sprechen dafür, längere Öffnungszeiten zunächst zu erproben.* The recommendation is the writer's interpretation, not a survey result.
- Unsupported extension: *Längere Öffnungszeiten steigern die Studienleistungen aller Studierenden.* The supplied source establishes neither the causal effect nor the population-wide scope. Diagnose those meaning changes before replacing a word with a supposedly more advanced synonym.

### Word formation as a decoding and reformulation tool

**Language-reference evidence:** IDS distinguishes composition from derivation; the rightmost component normally governs a determinative compound's grammatical properties. Its derivation account includes affixation, internal change, and word-class conversion. These structural descriptions do not certify the sense or conventional use of every possible formation. [LANG-LEX-07](https://grammis.ids-mannheim.de/systematische-grammatik/585), [LANG-LEX-08](https://grammis.ids-mannheim.de/systematische-grammatik/631).

**Original coaching procedure:** segment an unfamiliar academic word, propose a context-sensitive reading, then verify the whole lemma. For *Stichprobenauswahl*, compare “the selection of the sample” with “the sample selected”; do not silently substitute one for the other. For a nominalised action, try a finite clause and recover any agent hidden in the noun phrase. If that agent is absent from the source, retain the uncertainty instead of inventing it. Teach derivatives and opposites in useful contrasts; do not attach an affix mechanically or assume a negative prefix yields the intended technical opposite. Apply the current orthographic rules to the resulting spelling.

### Corpus method and access limits

The BBAW project page describes DWDS as combining dictionary information with usage resources; that page does not verify an individual word-profile result. IDS COSMAS documentation describes corpus selection, query results, co-occurrence analysis, and concordance/source views. Those tools support inspection of usage in a selected collection. [LANG-LEX-09](https://www.bbaw.de/forschung/digitales-woerterbuch-der-deutschen-sprache), [LANG-LEX-10](https://www2.ids-mannheim.de/cosmas2/web-app/hilfe/allgemein/ablaeufe.html).

Use this **original corpus-review procedure** when a claim requires corpus evidence:

- Record the lemma/sense, exact query, corpus/version or access date, period, text types, region when available, grammatical relation, filters, and inspected sample. State whether the result comes from editorial dictionary content, automatic candidate output, or reviewed concordances.
- Inspect the surrounding sentence and, where needed, a wider passage. Exclude unrelated senses, names, quotation artifacts, duplicates, and annotation errors from the observation being reported.
- Compare relevant collections and denominators before making a frequency comparison. A large news corpus does not alone establish spoken seminar use or specialist disciplinary style. Do not infer regional standard status from a source's address.
- Report what was inspected and what remains unknown. Zero retrieved matches can reflect query or collection limits; raw counts and statistical association do not supply a learner level, mandatory word list, or an automatic naturalness verdict.
- Convert the verified construction into an original example and a new transfer prompt. Link the source; do not export copyrighted concordance collections into the skill.

**Access record, 2026-10-08:** direct DWDS word-profile/corpus documentation and the *Befund*/*abhängig* entries returned an internal access error in the research tool. They are retained as attempted entry points, not completed live lookups. The inspected substitutes are the specific IDS/Duden entries and IDS tool documentation listed here. This milestone did not run a corpus query, establish collocation frequencies, or refresh the old `DWDS-LIVE` evidence. [LANG-LEX-11](https://www.dwds.de/d/wortprofil).

### Retrieval and fresh transfer

These are **coach-selected probes**, not validated C1/C2 thresholds or promises about retention. Hide the model until the first attempt is saved; record cueing and feedback. Choose any later review from the learner's evidence and actual schedule, rather than a universal day ladder.

| Target | First retrieval probe | Fresh transfer / observable check |
| --- | --- | --- |
| Sense and construction | Given “the estimate has a basis”, complete an original sentence with *beruhen* and identify the basis. | Describe a new estimate with a different basis; check *auf + Dat.* and proposition fidelity without showing the earlier sentence. |
| Inference and attribution | Reconstruct *Die Autorin leitet … aus … ab* from a short source; label result versus basis. | Report a different author's inference to a new audience; check case, particle placement, attribution, and any added certainty. |
| Evidence direction | Choose *für* or *gegen* for two explicitly contrasting findings and justify the choice. | Explain a mixed evidence set in one qualification; inspect whether the learner preserves both directions rather than changing a preposition by habit. |
| Noun/adjective frame | Complete *die Annahme, dass …* and *abhängig von …* with independently chosen content. | Reformulate a new claim using a finite clause; preserve participants and dependency direction. |
| Word formation | Decode a new compound in its passage; mark the proposed meaning as a hypothesis until verified. | Explain another compound in plain German and test whether the expansion preserves its referent and role. |
| Register and useful combinations | Give a precise plain formulation, then one verified alternative for a specified audience. | Adapt a fresh message to a professor or seminar peer; inspect meaning and audience fit without rewarding rarity. |

A correct same-sentence repair demonstrates repair with those conditions. Later success with a new topic supports the observed transfer task, not an entire level or TestDaF result. Route whole-study scheduling through the existing learning-design and planning resources within their current capability limits.

### Advanced acceptance checks

An answer fails this extension when it merges receipt with hypothesis senses of *Annahme*, guesses an adjective's complement, converts an inference into a fact, removes attribution, changes a denominator or dependency direction during paraphrase, invents an agent during nominal/verbal reformulation, calls automatic associations verified collocations, claims a corpus lookup that did not occur, or presents rare vocabulary as necessary for admission-target adequacy. Also reject a fixed C1/C2 word count, a blanket prohibition on repetition, mechanical synonym substitution, and any correction that invalidates an evidenced regional standard.

### Independently dated language-reference records

All records below were reviewed or attempted on **2026-10-08**. They supplement the preserved source block above. Entry pages are usage-evolving; verify mutable register/collocation claims again when consequential. A method page supports a method description, not an attestation that a query was run. Source-derived summaries here are compact; procedures, examples, and probes are original coaching design.

| ID | Issuer / evidence type | Document and direct location | Version/section | Supported claim and status |
| --- | --- | --- | --- | --- |
| LANG-LEX-01 | IDS / primary valency dictionary | [*beruhen*, lemma](https://grammis.ids-mannheim.de/verbs/view/401510); [sense 1](https://grammis.ids-mannheim.de/verbs/view/401510/1) | Undated live E-VALBU; Stammformen, Strukturbeispiel, Belegungsregeln | Forms and basis sense with *auf + Dat.* / correlate; inspected, usage-evolving; no corpus rank. |
| LANG-LEX-02 | IDS / primary valency dictionary | [*ableiten*, lemma](https://grammis.ids-mannheim.de/verbs/view/401536); [sense 2](https://grammis.ids-mannheim.de/verbs/view/401536/2) | Undated live E-VALBU; Stammformen, Strukturbeispiel, Belegungsregeln | Inferential frame/forms, *bildungssprachlich*, less frequent *von*; inspected, usage-evolving; not all senses. |
| LANG-LEX-03 | IDS / primary valency dictionary | [*sprechen*, lemma](https://grammis.ids-mannheim.de/verbs/view/400904); [sense 17](https://grammis.ids-mannheim.de/verbs/view/400904/17) | Undated live E-VALBU; Stammformen, Strukturbeispiel, Belegungsregeln | Argument-for/against frame and correlates; inspected, usage-evolving; separate from conversational senses. |
| LANG-LEX-04 | Duden/Cornelsen / primary editorial dictionary substitute | [*Annahme*](https://www.duden.de/rechtschreibung/Annahme) | Undated live entry; Bedeutungen 3, Grammatik | Feminine forms and assumed-view sense/*dass* construction; inspected, usage-evolving; computer-generated profile not used as attestation. |
| LANG-LEX-05 | Duden/Cornelsen / primary editorial dictionary substitute | [*abhängig*](https://www.duden.de/rechtschreibung/abhaengig) | Undated live entry; Bedeutungen 1a | Conditioned/influenced sense and *von* construction; inspected, usage-evolving; no frequency or regional preference established. |
| LANG-LEX-06 | IDS / primary grammar reference | [Adjektivgruppe](https://grammis.ids-mannheim.de/sgt/2263) | Changed 2024-01-30; Definition, Erläuterungen | Lexically restricted adjective-group expansion; inspected, reference-stable; does not verify every adjective. |
| LANG-LEX-07 | IDS / primary grammar reference | [Komposition](https://grammis.ids-mannheim.de/systematische-grammatik/585) | Changed 2024-03-12; opening description | Normally rightmost grammatical head; inspected, reference-stable; no universal sense prediction. |
| LANG-LEX-08 | IDS / primary grammar reference | [Derivation](https://grammis.ids-mannheim.de/systematische-grammatik/631) | Changed 2018-08-27; opening classification | Affixation, internal change, conversion in this account; inspected, reference-stable; not automatic lexical acceptability. |
| LANG-LEX-09 | BBAW / primary project documentation | [DWDS project](https://www.bbaw.de/forschung/digitales-woerterbuch-der-deutschen-sprache) | Undated live page; Kernstück paragraph and project scope | Dictionary and usage-resource scope only; inspected, mutable; individual DWDS lookups remain inaccessible. |
| LANG-LEX-10 | IDS / primary corpus-tool documentation | [COSMAS workflow](https://www2.ids-mannheim.de/cosmas2/web-app/hilfe/allgemein/ablaeufe.html); [features](https://www2.ids-mannheim.de/cosmas2/projekt/leistungen/) | Workflow dated 2018-01-18; Archiv/Korpus, Kookkurrenzanalyse, KWIC/Beleg views | Corpus choice, association analysis and context/source inspection; inspected, method documentation; no query executed or current interface version asserted. |
| LANG-LEX-11 | BBAW/DWDS / incomplete access record | [Word-profile documentation](https://www.dwds.de/d/wortprofil); [corpus documentation](https://www.dwds.de/d/korpora); [*Befund*](https://www.dwds.de/wb/Befund); [*abhängig*](https://www.dwds.de/wb/abh%C3%A4ngig) | Direct access attempted 2026-10-08 | Internal access errors; unavailable for fresh lexical/corpus attestation. No live lookup or frequency claim. |
