# telc Deutsch B2 provider profile

**Profile baseline snapshot:** 2026-08-19; receptive- and writing-source recheck: 2026-08-22; speaking-source recheck: 2026-08-23; full official-source recheck: 2026-11-21 (controlling text and public model links). See [current evidence](b2-source-review-2026-11-21.md) and [October evidence](release-source-review-2.0.0-b2.md). Historical full recheck: 2026-08-26.

Current-release check: the [Oct-13 B2 source review](release-source-review-2.0.0-b2.md) reconfirms inspected controlling text. The calculator date advances with this profile; historical research and retrieval dates remain unchanged.

**Profile:** general-language, single-level telc Deutsch B2

**Excluded:** B2+ Beruf, Medizin, Pflege, dual-level B1·B2/B2·C1, and specialist examinations

The current examination regulations control administration, aids, misconduct, and retakes. The official model test and handbook supply the public task and scoring detail.

For receptive-task coaching, pair this profile with `reading-strategy-cards.md` or `listening-strategy-cards.md` and use `receptive-diagnostics.md` after the learner's attempt.

For writing assessment, pair this profile with `writing-evaluation-protocol.md` and the telc card in `writing-provider-cards.md`. Score only the unchanged response, keep telc's three bundled criteria intact, and do not invent a standalone Writing pass threshold.

For speaking simulation or assessment, pair this profile with `speaking-exam-protocol.md` and the telc card in `speaking-provider-cards.md`. Preserve the four bundled criteria in every part and require usable audio before a complete 0-75 score or Oral pass claim.

## Task map

| Area | Public task structure | Time | Points |
| --- | --- | ---: | ---: |
| Reading | Three parts: global matching, detailed multiple choice, selective matching | Shared 90 min with language elements | 75 |
| Language elements | Two parts: grammar multiple choice and lexical matching | Shared 90 min with reading | 30 |
| Listening | Three parts: global, detailed, and selective comprehension; all heard once | About 20 min | 75 |
| Writing | Choose one of two email tasks; at least 150 words; cover 3 of 4 points or 2 plus one relevant original aspect | 30 min | 45 |
| Speaking intro | Brief acquaintance exchange | About 1 min | Unscored |
| Speaking 1 | Talk about experiences | About 5 min | 25 |
| Speaking 2 | Discuss a text/topic | About 5 min | 25 |
| Speaking 3 | Plan something jointly | About 5 min | 25 |

The written sitting is 140 minutes without a break. Speaking is normally a pair exam of about 15 minutes after 20 minutes of preparation for Parts 2 and 3; Part 1 is normally prepared in advance from seven published experience themes. A three-candidate exam takes about 25 minutes; if only one candidate appears, an examiner assumes the partner role. No separate solo duration is published. `[T-LAND; T-MODEL pp. 5,15-24,32-38]`

## Delivery and aids

- Paper means written work on paper and oral work on site; hybrid means paper written work plus oral video conference; digital means computer written work plus oral video conference. telc describes the content and recognition as equivalent. Availability is centre-specific. `[T-MODES]`
- Book through a telc centre for the delivery mode you plan to practise. The separately branded [telc Remote Tests](https://www.telc.net/sprachpruefungen/zertifikatspruefung/telc-remote-tests/) currently exclude German.
- Dictionaries, books, personal notes, phones, watches, connected/storage devices, and unauthorised aids are prohibited. Candidates may have writing tools, an eraser/sharpener, a transparent unlabeled drink, and specified hygiene items. Written-exam notes stay in the test booklet; the centre issues stamped paper for oral preparation. `[T-REG pp. 13–14, 19, 23–24]`

## Scoring map and pass algorithm

| Area | Maximum |
| --- | ---: |
| Reading | 75 |
| Language elements | 30 |
| Listening | 75 |
| Writing | 45 |
| **Written component** | **225** |
| Speaking | 75 |
| **Overall** | **300** |

`[T-MODEL p. 45]`

Writing has three criteria: task achievement, communicative design, and formal accuracy. Each receives A/B/C/D = 5/3/1/0; the sum is multiplied by 3, for 45 maximum. A wholly unrelated/off-topic response receives D on every criterion. If the topic remains but the communicative situation is wrong, task achievement is D while the other criteria remain assessable. The public rubric gives a minimum-150-word instruction but no automatic zero or fixed band cap solely for being shorter. In paper delivery, however, a missing or different writing-task number is expressly unratable and makes the subtest zero; do not transfer that manual-entry gate to a digital interface that fixes task selection. `[T-MODEL pp. 42–44; T-TIPS pp. 14–15; T-REG p. 25]`

Two licensed telc raters assess writing. The public model/guide states that the second rating confirms or modifies the first and overrides it when different; central sampling may occur and telc determines the valid result. The official preparation guide publishes nine commented performances from one prompt pair, with A–D judgments for all three criteria. Use them for blinded criterion calibration, but not as a representative anchor corpus or evidence that a coach estimate is official. `[T-TIPS pp. 19–30; T-REG pp. 20,23–24]`

Each speaking part is scored independently: expression 7/5/3/0, task management 7/5/3/0, formal accuracy 7/5/3/0, and pronunciation/intonation 4/2/1/0. That makes 25 per part and 75 overall. Fluency is bundled into task management; do not invent a fifth criterion. There is no published knockout for one part, one criterion, pronunciation, off-topic content, or memorisation. A zero part can be offset: `25 + 20 + 0 = 45` passes Oral, while `25 + 19 + 0 = 44` fails. `[T-MODEL pp. 40-41,45]`

A complete speaker-labelled transcript can support visible content, interaction moves, expression, and syntax/morphology, but not pronunciation/intonation, actual rate, pauses, overlap, sound-based intelligibility, or the full fluency evidence bundled into task management. Without usable audio, report only criterion-level text evidence and limitations; do not issue a complete score or Oral pass verdict.

Arithmetic derived from those published grids makes the attainable Writing totals 0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 39, and 45. The attainable aggregate Speaking totals are 0–73 and 75; 74 cannot be formed because no single part can total 24. The bundled calculator rejects values outside these grids as likely input errors. `[Derived from T-MODEL pp. 40–45]`

```text
written = reading + language_elements + listening + writing
oral = speaking

written_pass = 0 <= written <= 225 AND written >= 135
oral_pass = 0 <= oral <= 75 AND oral >= 45
full_pass = written_pass AND oral_pass

if full_pass:
    270–300   very good
    240–269.5 good
    210–239.5 satisfactory
    180–209.5 sufficient/pass
else:
    fail
```

There is no published independent floor for Reading, Language Elements, Listening, Writing, or one speaking part. A total of 180 or more cannot rescue a Written or Oral component below its threshold. `[T-MODEL pp. 45–46]`

The objective item weights can be derived from the official task counts and maxima: Reading Parts 1/2 = 5 points per item and Part 3 = 2.5; Language Elements = 1.5; Listening Parts 1/3 = 5 and Part 2 = 2.5. Label these arithmetic derivations rather than quoted rules. `[T-MODEL pp. 5,45]`

## Examiner behaviour

Two licensed examiners conduct and rate the oral component. One normally moderates while the other observes; both rate independently and then agree the result. Examiner intervention should be limited to balancing participation, restarting a stalled exchange with open prompts, managing transitions/time, or interrupting memorised material to elicit spontaneous language. Candidates primarily interact with each other. In a solo examination, one examiner takes the partner role without changing the criteria. `[T-MODEL pp. 35–38; T-REG §§20–22]`

The 2020 official preparation guide provides incomplete excerpts and 24 criterion decisions/comments for two successful candidates, but no underlying public audio. The official 2014 video labels both candidates B2 and describes candidate B as stronger, particularly in formal accuracy, but supplies no complete criterion-by-part grid and uses older task labels. Use both only for limited process or criterion comparison, not as a current multi-band audiovisual anchor bank. `[T-TIPS pp. 30-38; T-SPEAK-VIDEO]`

## Boundary tests

| Case | Written | Oral | Total | Expected result |
| --- | ---: | ---: | ---: | --- |
| Clear pass | 180 | 60 | 240 | Pass, `good` |
| Clear fail | 120 | 30 | 150 | Fail; both component thresholds missed |
| High total, component fail | 225 | 44 | 269 | Fail; Oral below 45 |
| Exact boundary | 135 | 45 | 180 | Pass, `sufficient` |

## Retakes and conflicts

A complete exam may be repeated without a numerical limit. After failure, this single-level B2 exam permits repeating the entire Written or entire Oral component, not an individual subtest, within 12 months from issue of the first result sheet. Credit must be requested at registration and the newest component result is used. `[T-REG §7 and Appendix 1]`

The 2021 model's older “same or following calendar year” wording is superseded by the 2025 regulation's 12-month rule. Older preparation guidance that allowed a wristwatch or separate written note paper is also superseded by the current regulations. Treat the landing page's `Teilprüfung` wording as availability language and apply the regulation for eligibility and credit.

## Official source ledger

Sources were originally retrieved 2026-08-19; the public receptive and writing model, handbook, guide, and current rules were rechecked 2026-08-22; speaking task, rubric, examiner, and public-sample evidence was rechecked 2026-08-23; the complete active official set was rechecked 2026-08-26. No numeric or procedural rule changed in the 2026-08-26 review, and no newer controlling B2 regulation or current-linked model was located.

- **T-LAND:** telc gGmbH, [telc Deutsch B2](https://www.telc.net/sprachpruefungen/zertifikatspruefung/deutsch/telc-deutsch-b2/), current sections `Prüfungsaufbau` and `Prüfungsablauf`.
- **T-MODES:** telc gGmbH, [paper, hybrid, and digital examinations](https://www.telc.net/sprachpruefungen/infos-fuer-pruefungszentren/pruefungen-papierbasiert-hybrid-digital/), current page.
- **T-REG:** telc gGmbH, [Prüfungsregularien](https://www.telc.net/fileadmin/user_upload/pdfs/AGB_Pruefungsordnung/9994-P00-150010.pdf), valid 2025-04-15; printed pp. 13–16, 19, 23–24, 26.
- **T-MODEL:** telc gGmbH, [telc Deutsch B2 Übungstest 1 / Modelltest](https://shop.telc.net/media/catalog/product/file/2/0/20201223_5023-b00-010201_web.pdf), tenth edition 2021, printed pp. 5, 15–20, 32–46. The [ZIP on the exam page](https://www.telc.net/fileadmin/user_upload/mock_exams/Deutsch/telc_deutsch_b2.zip) contains the ninth edition (2019) of Übungstest 1 and the MP3. Use the key in the booklet you attempt and follow the current regulations for exam-day procedure.
- **T-HANDBOOK:** telc gGmbH, [telc Deutsch B2 Handbuch](https://www.telc.net/fileadmin/user_upload/pdfs/Handbuch_und_Tipps_fuer_Pruefungsvorbereitung/Deutsch_B2_Handbuch.pdf), eighth revised edition 2019; printed pp. 18,36–47.
- **T-TIPS:** telc gGmbH, [Tipps zur Prüfungsvorbereitung: telc Deutsch B2](https://www.telc.net/fileadmin/user_upload/pdfs/Handbuch_und_Tipps_fuer_Pruefungsvorbereitung/Deutsch_B2_tipps_zur_Pruefungsvorbereitung.pdf), sixth fully revised edition 2020; writing procedure/rubric pp. 14-21 and nine annotated performances pp. 22-30.
- **T-SPEAK-VIDEO:** telc gGmbH, [Mündliche Prüfung telc Deutsch B2](https://www.youtube.com/watch?v=D2epCDXIZ2g), published 2014-07-21; official legacy demonstration without a complete public score grid.

The current regulation and latest official model are binding together. Where they conflict on a mutable procedure, the newer regulation controls.
