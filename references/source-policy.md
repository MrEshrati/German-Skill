# Source and claim policy

## Claim labels

Label a consequential statement by the kind of evidence that supports it:

- **Official rule:** a provider's current regulation, execution rule, task sheet, rubric, or other controlling publication.
- **CEFR interpretation:** a faithful application of Council of Europe descriptors or explanatory text to the evidence at hand.
- **Language-reference evidence:** an attested grammar, valency, meaning, orthography, collocation, register, or regional-usage claim from an authoritative language resource or corpus.
- **Research evidence:** a bounded finding from peer-reviewed primary research or a systematic synthesis; state the population, target/task, conditions, outcome, delay, transfer distance, and material limitation.
- **Curriculum choice:** a pedagogical placement or sequence selected for a learner or course; it is not a universal CEFR requirement.
- **Coach recommendation:** a pedagogical or test-strategy choice, not a provider requirement.
- **Inference:** a conclusion drawn from incomplete or indirect evidence; state the reasoning and uncertainty.

Do not present research evidence, a curriculum choice, coach recommendation, or inference as an official rule. An average research effect does not guarantee an individual outcome, and a narrow L2 study does not establish a complete German-B2 plan. Provider statements that an examination is aligned to CEFR B2 do not make the provider's task format, scoring, or pass rule part of the provider-neutral CEFR construct. A corpus association supports investigation of usage; it does not by itself establish a fixed collocation, standard status, learner level, or pedagogical sequence.

## Source hierarchy

Use the strongest available source for the claim:

1. current official regulations or primary issuer documents;
2. current official landing pages, rubrics, model materials, and issuer guidance;
3. Council of Europe CEFR publications for proficiency constructs;
4. official language authorities and primary corpus or reference resources for German usage;
5. peer-reviewed primary research or high-quality systematic reviews for learning design; and
6. reputable secondary explanation only when a primary source is unavailable and the limitation is material.

Search snippets, commercial preparation sites, unsourced answer keys, forum posts, and remembered rules are discovery aids, not controlling evidence.

## Current release boundary

Version 0.8.0 contains a provider-neutral CEFR B2 construct, a curriculum-synthesis A1-to-B2 language map, lexical/valency entry rules, an error taxonomy, isolated provider profiles, deterministic pass checks, task-specific reading/listening cards with an evidence-graded diagnostic protocol, evidence-preserving writing and speaking protocols with isolated provider cards, and an adaptive learning-plan protocol with bounded research evidence for ÖSD ZB2, Goethe-Zertifikat B2, and telc Deutsch B2. Therefore:

- load only the selected provider profile and verify mutable facts from current official documents before consequential use;
- identify bundled claims by their recorded retrieval dates and the current 2026-08-24 release snapshot rather than presenting them as timeless;
- do not combine ÖSD, Goethe, and telc tasks, rubrics, aids, conversions, or knockout rules;
- label A1-B2 placement of German forms as a curriculum choice and never as a universal CEFR checklist;
- use IDS grammis for grammar/valency, DWDS for current lexical and corpus evidence, and the 2024 official rules for orthography; date usage-evolving lookups and preserve source limitations;
- treat public model sets as format-calibration evidence, not a basis for estimating distractor frequency in secure live forms; record when fewer than two complete public sets are available;
- preserve paper/digital response procedures, plays, preview, option-reuse rules, and transfer windows by provider and task; never generalise a tactic across incompatible formats;
- require a proposition-level rationale for the key and every distractor, and grade diagnostic confidence from complete artifact through novel timed transfer rather than inferring a stable trait from one item;
- require the complete prompt and unchanged response before provider writing points; preserve the original as the sole scoring object, cite supporting and limiting learner evidence for every criterion, and lock the score before correction or modelling;
- keep ÖSD starred zeros and Task 2 length logic, Goethe fulfilment-E task zeros, and telc topic/situation/task-number rules isolated; use a transparent coach count and uncertainty note where the provider publishes no detailed counting convention;
- distinguish a minimal correction, disclosed B2 upgrade, and fresh model, and treat same-text improvement as supported revision rather than independent transfer or readiness;
- use official writing samples only to the calibration extent their published scores/commentary support: telc's nine commented texts come from one prompt pair, while current Goethe and public ÖSD sets are not complete scored criterion-anchor banks;
- route speaking work through `speaking-exam-protocol.md` and only the selected card in `speaking-provider-cards.md`; keep setup, unscored warm-up, scored performance, rating lock, and feedback as distinct states;
- require the complete provider/variant task set, speaker labels, conditions/assistance record, and usable audio before a complete speaking total or pass estimate; missing evidence is not assessable rather than zero;
- use transcripts only for text-visible content, interaction moves, lexis, and grammar; pronunciation, prosody, actual timing, pause/hesitation load, overlap, sound-based intelligibility, and complete fluency claims require usable audio;
- keep ÖSD global-zero gates, Goethe task-fulfilment zeros and two-rater averaging, and telc per-part bundled criteria isolated; never import examiner, partner, timing, variant, or scoring rules across providers;
- limit official speaking demonstrations to the calibration evidence actually published: format and role behaviour where no completed score form exists, and only documented criterion comments where they do;
- route whole-study planning through `adaptive-learning-plan.md` and use `learning-design-evidence.md` for consequential scheduling, spacing, retrieval, feedback, repetition, self-regulation, or adherence claims;
- allocate work ordinally from observed consequence, target-like evidence, persistence/transfer, and sustainable plan fit; use the four learning functions as a coverage audit rather than a mandatory equal-time ratio;
- separate process completion, same-item repair, practised-task improvement, delayed retention, near transfer, and far transfer; never convert hours, streaks, flashcard scores, or calendar completion into a personal B2 date;
- use flexible performance-responsive retrieval bands rather than presenting one fixed day ladder, repetition quota, or expanding schedule as scientifically optimal;
- preserve simulation and fluency runs, use selective delayed correction for nonblocking fluency errors, and reserve comprehensive post-attempt correction for accuracy/product work while keeping later independent transfer separate;
- use `scripts/score_b2.py` only with complete, already-established input points; and
- if live verification is unavailable, state what could not be rechecked and label the calculation as a dated, provisional application rather than an official result.

## Verification workflow

Before publishing or using a mutable high-stakes claim:

1. open the current official landing page;
2. identify the controlling document for the exact provider, level, audience, variant, and delivery mode;
3. record issuer, document title, publication/version date, direct URL, retrieval date, precise page/section, and supported claim in `version-ledger.md`;
4. compare overlapping official documents and prefer the newer controlling rule over an older model booklet;
5. keep raw component values and mandatory subthresholds separate when checking arithmetic;
6. replace or explicitly retire superseded active claims; and
7. label any remaining ambiguity and reduce confidence rather than resolving it by guesswork.

For CEFR claims, cite the scale title and printed page number in the 2020 Companion Volume. PDF viewer indices may differ from printed pagination.

## Language-reference workflow

Before making a consequential or disputed German-language claim:

1. identify the exact lemma, sense, clause, register, region, and learner context;
2. check the governing structure in IDS grammis or another primary linguistic resource;
3. for verbs, keep principal forms, auxiliary, separability, reflexivity, complements, case, and governed preposition together and separate materially different senses;
4. for nouns, keep article, plural, meaning, register/region, and sense-matched collocations together;
5. use DWDS editorial data for current meaning and usage, and human-review automatic word-profile/corpus results before calling a combination conventional;
6. apply the 2024 official spelling rules for orthography and punctuation; do not rely on a stale pre-2024 comma rule;
7. verify regional status before correcting Austrian or Swiss usage, and distinguish standard, colloquial, dialectal, dated, and rare; and
8. paraphrase definitions and write original examples rather than reproducing dictionary entries or corpus sentences.

If an authoritative resource does not cover the item, say so. Absence from a selected dictionary is not proof that the form is invalid.

## Learning-design research workflow

Before making or revising a consequential learning-design claim:

1. classify the source as an official construct, direct L2 synthesis, direct L2 primary study, general learning evidence, or pedagogical framework;
2. record the language, population, proficiency, target, modality, setting, practice comparison, feedback, spacing definition, tests, delay, outcome, transfer distance, sample/attrition, and material limitation;
3. prefer a high-quality L2 synthesis for a broad tendency, but inspect its heterogeneity and measure mix before turning it into an operational rule;
4. label general-memory, general-education, or other-language transfer explicitly rather than calling it direct German-B2 evidence;
5. distinguish an average benefit from a guarantee and immediate practice performance from delayed retention or fresh-task transfer;
6. preserve conflicting or materially different syntheses and choose a robust bounded rule rather than averaging incompatible constructs or selecting the larger effect;
7. use `learning-design-evidence.md` for the active evidence cards and `adaptive-learning-plan.md` for the resulting coach protocol; and
8. reject universal hour forecasts, strand ratios, spacing ladders, repetition counts, or feedback winners unless a future source directly establishes the exact claim for the exact population and outcome.

Weekly reassessment, flexible interval bands, one self-repair opportunity, and core/optional workload tiers are operational coach choices informed by evidence and adherence constraints; they are not experimentally proven universal optima.

## Freshness classes

| Class | Examples | Treatment |
| --- | --- | --- |
| Construct-stable | CEFR 2020 descriptor scales and conceptual distinctions | Recheck when the Council of Europe publishes a replacement or correction; review links during releases |
| Provider-mutable | Format, timing, scoring, thresholds, aids, variants, regulations | Verify at the point of high-stakes use and during each provider-profile release |
| Usage-evolving | Register, frequency, collocation, regional usage | Prefer current authoritative dictionaries/corpora and date the lookup when material |
| Research-developing | Learning and feedback recommendations | Record study design and limits; do not turn a single study into a universal rule |

## Evidence and modality

Match claims to observable evidence:

- A transcript supports wording, grammar, vocabulary, coherence, and some interactional content; it does not support sound articulation, stress, rhythm, intonation, rate, or listening accuracy.
- One polished text does not establish a learner's reading, listening, spontaneous speaking, or overall B2 profile.
- A provider writing score requires the complete task input and unchanged response. A translated, generated, corrected, or heavily assisted text can be described, but it cannot establish the learner's unaided or timed writing control.
- A familiar or coached task is practice evidence, not an unseen readiness check.
- Planned hours, app streaks, completed cards, and finished calendar blocks are process evidence; they do not establish CEFR level, durable retrieval, spontaneous control, or exam readiness.
- One immediate retrieval success does not establish retention. Keep delayed and fresh-context evidence separate, and record cueing, feedback, and actual review dates.
- A corrected rewrite supports revision evidence only; confirm writing transfer on an unseen matched prompt and keep untimed and timed control separate.
- A replayed, transcript-revealed, or reworked item supports same-item analysis, not independent listening/reading control; confirm hypotheses on novel matched items.
- Transcript success after audio failure supports an aural-access hypothesis but does not by itself identify segmentation, attention, regional colouring, lexical access, or processing speed.
- Missing parts, poor recording quality, translation assistance, or interrupted timing must lower confidence or make a criterion not assessable.

## Copyright and exam security

- Link to official public materials and paraphrase their guidance.
- Quote only the short wording necessary to identify or explain a rule.
- Do not reproduce substantial descriptor tables, model tests, copyrighted passages, or benchmark performances.
- Refuse leaked, confidential, recalled secure, or unlawfully shared exam content; offer original practice or official public samples instead.

## Public entry points

Use these public entry points for discovery, then cite the exact provider document, grammar entry, dictionary zone, corpus tool, rule section, or curriculum page that supports the detailed claim:

- Council of Europe CEFR Companion Volume: <https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-companion-volume-and-its-language-versions>
- ÖSD Zertifikat B2: <https://osd.at/portfolio-item/osd-zertifikat-b2-zb2/>
- Goethe-Zertifikat B2: <https://www.goethe.de/ins/de/en/m/prf/prf/gzb2.html>
- telc Deutsch B2: <https://www.telc.net/sprachpruefungen/zertifikatspruefung/deutsch/telc-deutsch-b2/>
- IDS grammis: <https://grammis.ids-mannheim.de/>
- DWDS: <https://www.dwds.de/>
- Official Rules of German Orthography 2024: <https://grammis.ids-mannheim.de/orthos/>
- ÖIF current A1-B2 curricula: <https://www.integrationsfonds.at/sprache/deutschlernen/curricula-fuer-deutschkurse/>
- DVV/vhs-Lernportal topic and grammar maps: <https://www.vhs-lernportal.de/wws/anleitungen-und-handreichungen.php>

Record the exact documents actually used, rather than citing only these landing pages for detailed claims.
