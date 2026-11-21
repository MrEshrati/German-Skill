# Goethe-Zertifikat B2 provider profile

**Profile baseline snapshot:** 2026-08-19; receptive- and writing-source recheck: 2026-08-22; speaking-source recheck: 2026-08-23; full official-source recheck: 2026-11-21 (controlling text and public model links). See [current evidence](b2-source-review-2026-11-21.md) and [October evidence](release-source-review-2.0.0-b2.md). Historical full recheck: 2026-08-26.

Current-release check: the [Oct-13 B2 source review](release-source-review-2.0.0-b2.md) reconfirms the inspected rules and records current canonical landing/material URLs. The controlling-text snapshot and B2 calculator date advance to Oct 13; historical source/retrieval dates and scoring arithmetic remain unchanged.

**Profile:** Goethe-Zertifikat B2 for adults or young learners

**Controlling rule:** the 2025 Exam Guidelines and B2 Terms and Conditions govern administration and results; the August 2025 public model sets supply current task and rubric detail.

For receptive-task coaching, pair this profile with `reading-strategy-cards.md` or `listening-strategy-cards.md` and use `receptive-diagnostics.md` after the learner's attempt.

For writing assessment, pair this profile with `writing-evaluation-protocol.md` and the Goethe card in `writing-provider-cards.md`. Score only the unchanged response and apply the current fixed grid and task-zero gates before correction.

For speaking simulation or assessment, pair this profile with `speaking-exam-protocol.md` and the Goethe card in `speaking-provider-cards.md`. Require both parts and usable audio before a complete 0-100 estimate or module pass claim.

## Task map

| Module | Public task structure | Time | Result scale |
| --- | --- | ---: | ---: |
| Lesen | Five parts, 30 checkpoints: attitude matching, sentence insertion, multiple choice, heading matching, and regulation/instruction matching | 65 min | 0–100 |
| Hören | Four parts, 30 checkpoints: short utterances, an interview, a multi-speaker discussion, and a talk; parts are heard once or twice as instructed | About 40 min | 0–100 |
| Schreiben 1 | Approximately 150-word forum opinion post covering four communicative functions | Suggested 50 of 75 min | Part of 100 |
| Schreiben 2 | Approximately 100-word formal workplace message covering four functions | Suggested 25 of 75 min | Part of 100 |
| Sprechen 1 | Choose one of two topics; prepared talk of about 4 minutes, then questions | Part of about 15 min pair / 10 min solo | Part of 100 |
| Sprechen 2 | Joint discussion of a controversial topic | About 5 min | Part of 100 |

Speaking preparation is 15 minutes. The three written modules contain about 180 minutes of working time; if offered in one session, at least a 15-minute break is required between modules. `[G-DFB §§1–3; G-MODEL-A pp. 6–31]`

## Variants, delivery, and aids

- The four modules are separately bookable, repeatable, passable, and certifiable. Adult and youth variants share structure, timing, scoring, and rubrics; public content differs by audience. Recommended ages are 16+ and 15+ respectively, but there is no minimum-age eligibility rule. `[G-PO §§3,14–15; G-DFB §§1,7; G-MODEL-A; G-MODEL-Y]`
- Depending on the centre, the examination may be paper-based in-centre, digital in-centre, or online under the special annex. Structure, content, and grading are equivalent; never promise local availability. `[G-PO §§1 and online annex; G-DFB digital/online annexes]`
- Dictionaries, grammar references, phones, smartwatches, personal scratch paper, and unauthorised aids are prohibited. The centre supplies stamped rough paper for writing and speaking; brief speaking-preparation notes may be used. `[G-PO §11.2; G-DFB §§1.2,3.2]`

## Scoring map and pass algorithm

Each module is an independent 0–100 result. A module passes at 60. Predicates are 90–100 very good, 80–89 good, 70–79 satisfactory, 60–69 sufficient/pass, and 0–59 fail. There is no official 400-point total and no compensatory average. `[G-DFB §§6.1–6.3; G-RESULTS]`

Lesen and Hören each contain 30 raw checkpoints. Use the official lookup rather than floating-point multiplication:

| Raw | 30 | 29 | 28 | 27 | 26 | 25 | 24 | 23 | 22 | 21 | 20 | 19 | 18 | 17 | 16 | 15 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Result | 100 | 97 | 93 | 90 | 87 | 83 | 80 | 77 | 73 | 70 | 67 | 63 | 60 | 57 | 53 | 50 |

| Raw | 14 | 13 | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Result | 47 | 43 | 40 | 37 | 33 | 30 | 27 | 23 | 20 | 17 | 13 | 10 | 7 | 3 | 0 |

Thus 18/30 is the receptive pass boundary and 17/30 fails. `[G-DFB §§4.1–4.2]`

```text
for each selected module:
    validate 0 <= final_points <= 100
    module_pass = final_points >= 60

all_four_pass = all four modules are present AND every module passes
```

Report each module independently. Never sum results to rescue a failed module.

### Productive scoring and zero gates

Schreiben is rated independently by two graders. Part 1 contributes 60: task fulfilment 14, coherence 14, vocabulary 16, and structures 16. Part 2 contributes 40, with 10 for each of the same four criteria. Only the fixed A/B/C/D/E grid values are permitted. Each grader totals the module; the two 0–100 ratings are averaged and rounded to a whole result point. If one rating is below 60, the other above 60, and their average below 60, a third assessment is required. The public rule does not expose a safe formula for combining that third assessment: return **official adjudication required** instead of guessing. `[G-DFB §4.3; G-MODEL-A pp. 46–47]`

If writing task fulfilment receives E/0, that entire task is zero. Off-topic work or a response below half the requested length receives E. The arithmetic cutoffs are therefore fewer than 75 words for an approximately 150-word task and fewer than 50 words for an approximately 100-word task; label these as derived because Goethe does not publish a detailed counting convention in these sources. A Part 1 zero caps the module at 40 and therefore fails; a Part 2 zero caps it at 60. `[G-MODEL-A p. 46]`

The current adult and youth models each publish one uncorrected B2 response for each writing task, but no numeric criterion scores or current official commentary. Treat the four texts as broad B2 exemplars, not calibrated A-band answers or a scored anchor bank. `[G-MODEL-A p. 48; G-MODEL-Y p. 48]`

Each speaking examiner rates Part 1 up to 44: task fulfilment, coherence/fluency, vocabulary, and structures each use 8/6/4/2/0, while questions/answers uses 12/9/6/3/0. Part 2 contributes 40: task fulfilment, interaction/register, vocabulary, and structures each use 10/7.5/5/2.5/0. Pronunciation across both parts uses 16/12/8/4/0. Only these fixed values are valid. A part with E/0 for task fulfilment is zero; E in another criterion zeros only that criterion. `[G-MODEL-A pp. 49-50]`

The two independent 0-100 examiner totals are averaged and rounded to a whole point, with `.50` rounded up. The speaking rules publish no writing-style third-rating procedure and no separate minimum for either part. Pronunciation covers sentence melody, word stress, individual sounds, and comprehension impact; without usable audio, a transcript cannot support the 16 pronunciation points, complete fluency evidence, a final total, or a pass claim. `[G-DFB §5; G-MODEL-A pp. 49-50]`

## Examiner behaviour

Two examiners conduct the oral module; one moderates and both rate independently. After a brief unscored acquaintance exchange, the moderator explains each task. In a pair, candidates present sequentially; the other candidate and one examiner ask questions after each Part 1 talk, and candidates discuss Part 2 together. In a solo exam, examiners ask the questions and one takes the Part 2 partner role. Part 2 requires a final for/against summary but not an unpublished consensus. Adult material uses `Sie`; youth material uses `du/ihr`. Invigilators may answer procedural questions, not explain task content. `[G-DFB §§3,5; G-PO §10; G-MODEL-A; G-MODEL-Y]`

The official practice page's 16:13 adult pair demonstration has no public completed score form or criterion commentary, and the current model books contain no scored speaking performance. Use the video for format and role behaviour, not as a numeric anchor. `[G-SPEAK-VIDEO; G-MODEL-A; G-MODEL-Y]`

## Boundary tests

| Case | Inputs | Expected result |
| --- | --- | --- |
| Clear pass | L raw24→80, H raw21→70, W72, S76 | All four modules pass |
| Clear fail | L raw15→50, H raw14→47, W55, S52 | All four modules fail |
| High informal sum, one fail | L100, H100, W100, S59 | Sprechen fails; an informal 359/400 cannot rescue it |
| Exact boundary | L raw18→60, H raw17→57, W60, S60 | Three pass; Hören fails |

Passed modules may be repeated without a numerical limit, subject to centre capacity and any centre-set interval. Certificate-combination rules depend on where and when modules were passed; verify organisational eligibility rather than treating the four numbers as a universal combined certificate. `[G-PO §§14–15; G-DFB §7]`

## Official source ledger

Sources were originally retrieved 2026-08-19; the public receptive models, writing evidence, and B2 Terms and Conditions were rechecked 2026-08-22; speaking task, rubric, examiner, and public-video evidence was rechecked 2026-08-23; the complete active official set was rechecked 2026-08-26. No numeric or procedural rule changed in the 2026-08-26 review, and no newer controlling B2 rule, model, conversion, or rubric was located.

- **G-LAND:** Goethe-Institut, [Goethe-Zertifikat B2](https://www.goethe.de/ins/de/de/prf/gzb2.cfm), current page.
- **G-PO:** Goethe-Institut, [Prüfungsordnung / Exam Guidelines](https://www.goethe.de/pro/relaunch/prf/de/Pruefungsordnung.pdf), version 2025-09-01; printed pp. 3–4, 9–10, 13–15, 20–21.
- **G-DFB:** Goethe-Institut, [Durchführungsbestimmungen Goethe-Zertifikat B2](https://www.goethe.de/pro/relaunch/prf/de/Durchfuehrungsbestimmungen_B2.pdf), version 2025-09-01; printed pp. 3–17; German controls.
- **G-MODEL-A:** Goethe-Institut, [Modellsatz Erwachsene](https://www.goethe.de/pro/relaunch/prf/materialien/B2/b2_modellsatz_erwachsene.pdf), second edition 2025-08; pp. 6–50.
- **G-MODEL-Y:** Goethe-Institut, [Modellsatz Jugendliche](https://www.goethe.de/pro/relaunch/prf/materialien/B2/b2_modellsatz_jugendliche.pdf), second edition 2025-08; pp. 6–50.
- **G-RESULTS:** Goethe-Institut, [Informationen zu den Prüfungsergebnissen B2](https://www.goethe.de/de/spr/prf/pes/pab2.html), current page.
- **G-PRACTICE:** Goethe-Institut, [Übungsmaterialien B2](https://www.goethe.de/ins/de/de/prf/gzb2/ue9.html), entry point for both models and matching listening downloads.
- **G-SPEAK-VIDEO:** Goethe-Institut, [official B2 practice-material page](https://www.goethe.de/ins/de/de/prf/gzb2/ue9.html), current page; embedded 16:13 adult pair demonstration without public criterion scores.
- **G-BFU:** Goethe-Institut, [legacy accessible writing portal](https://bfu.goethe.de/b2_mod_2MX6/schreiben.php) and [legacy help](https://bfu.goethe.de/b2_mod_2MX6/hilfe.php), ©2018; superseded for conflicting length and delivery wording.

Conflict decisions: the 2025 rules and model PDFs control over the obsolete pre-modular B2 handbook and conflicting delivery/length wording on the accessible ©2018 practice portal. Legacy form codes printed inside the current model PDFs are document identifiers, not evidence that an older model supersedes the current second-edition publication. `[G-BFU]`
