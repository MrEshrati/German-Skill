# Source and claim policy

## Claim labels

Label a consequential statement by the kind of evidence that supports it:

- **Official rule:** a provider's current regulation, execution rule, task sheet, rubric, or other controlling publication.
- **CEFR interpretation:** a faithful application of Council of Europe descriptors or explanatory text to the evidence at hand.
- **Coach recommendation:** a pedagogical or test-strategy choice, not a provider requirement.
- **Inference:** a conclusion drawn from incomplete or indirect evidence; state the reasoning and uncertainty.

Do not present a coach recommendation or inference as an official rule. Provider statements that an examination is aligned to CEFR B2 do not make the provider's task format, scoring, or pass rule part of the provider-neutral CEFR construct.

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

Version 0.3.0 contains a provider-neutral CEFR B2 construct plus isolated provider profiles and deterministic pass checks for ÖSD ZB2, Goethe-Zertifikat B2, and telc Deutsch B2. Therefore:

- load only the selected provider profile and verify mutable facts from current official documents before consequential use;
- identify bundled rules by the 2026-08-19 snapshot rather than presenting them as timeless;
- do not combine ÖSD, Goethe, and telc tasks, rubrics, aids, conversions, or knockout rules;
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
- A familiar or coached task is practice evidence, not an unseen readiness check.
- Missing parts, poor recording quality, translation assistance, or interrupted timing must lower confidence or make a criterion not assessable.

## Copyright and exam security

- Link to official public materials and paraphrase their guidance.
- Quote only the short wording necessary to identify or explain a rule.
- Do not reproduce substantial descriptor tables, model tests, copyrighted passages, or benchmark performances.
- Refuse leaked, confidential, recalled secure, or unlawfully shared exam content; offer original practice or official public samples instead.

## Public entry points

These are discovery and alignment entry points, not substitutes for the controlling documents needed for detailed provider claims:

- Council of Europe CEFR Companion Volume: <https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-companion-volume-and-its-language-versions>
- ÖSD Zertifikat B2: <https://www.osd.at/die-pruefungen/osd-prufungen/oesd-zertifikat-b2-zb2/>
- Goethe-Zertifikat B2: <https://www.goethe.de/ins/de/en/m/prf/prf/gzb2.html>
- telc Deutsch B2: <https://www.telc.net/sprachpruefungen/zertifikatspruefung/deutsch/telc-deutsch-b2/>

Record the exact documents actually used, rather than citing only these landing pages for detailed claims.
