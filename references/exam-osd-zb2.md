# ÖSD Zertifikat B2 provider profile

**Profile baseline snapshot:** 2026-08-19; receptive- and writing-source recheck: 2026-08-22; speaking-source recheck: 2026-08-23; full official-source recheck: 2026-11-21 (controlling text and public model links). See [current evidence](b2-source-review-2026-11-21.md) and [October evidence](release-source-review-2.0.0-b2.md). Historical full recheck: 2026-08-26.

Current-release check: the [Oct-13 B2 source review](release-source-review-2.0.0-b2.md) reconfirms inspected numeric/procedural claims and records the current August model publication and corrected writing-rubric locator. The January ZIP remains HTTP-accessible and its original ledger row/date stays historical; no byte/content comparison with that older bundle is claimed. The latest controlling-text snapshot and B2 calculator date advance to Oct 13; original research/retrieval dates remain historical. The late current-link check also reconciles Speaking Version 4.0; its scoring and descriptors are unchanged from Version 3.0.

**Profile:** general ÖSD Zertifikat B2 (ZB2), adult or youth variant

**Controlling rule:** use the current general examination regulations together with the current ZB2-specific execution rules, result sheet, and productive-skill rubrics. Recheck them before a consequential decision.

This profile does not cover ZB2 / Pflege und medizinische Berufe or the separately named `/ Österreich` variant. The youth variant uses the same requirements and format with age-adapted topics.

For receptive-task coaching, pair this profile with `reading-strategy-cards.md` or `listening-strategy-cards.md` and use `receptive-diagnostics.md` after the learner's attempt.

For writing assessment, pair this profile with `writing-evaluation-protocol.md` and the ÖSD card in `writing-provider-cards.md`. Score only the unchanged response and apply the Version 6.0 grid and gates before correction.

For speaking simulation or assessment, pair this profile with `speaking-exam-protocol.md` and the ÖSD card in `speaking-provider-cards.md`. Require all three tasks and usable audio before a complete 0-30 estimate or oral pass claim.

## Task map

| Module | Public task structure | Working time | Points |
| --- | --- | ---: | ---: |
| Written: Lesen | Four tasks, 40 response items: multiple choice, heading matching, reconstructed word parts, and one-word cloze | 90 min | 20 |
| Written: Hören | Two tasks, 40 response items: a twice-heard radio programme and a once-heard information exchange | About 30 min | 20 |
| Written: Schreiben | Two texts: an approximately 120-word formal or semi-formal complaint and one of two approximately 120-word argumentative opinion tasks | 90 min shared | 30 |
| Oral: Sprechen 1 | Exchange information, experiences, advice, and suggestions | About 5 min | Part of 30 |
| Oral: Sprechen 2 | Choose one of three images; justify the choice, describe, interpret, speculate, and answer follow-up questions | About 5 min per candidate | Part of 30 |
| Oral: Sprechen 3 | Exchange opposing positions and add arguments | About 5 min | Part of 30 |

The written module therefore contains about 210 minutes of working time, excluding breaks. A break of at least 15 minutes follows Hören; a centre may also schedule one after Lesen. Speaking preparation is 15 minutes. The binding task allocation totals about 15 minutes solo or 20 minutes in a pair; the current landing page gives wider centre-facing schedule ranges of 15–20 and 20–25 minutes respectively. `[OSD-EXEC pp. 4–10; OSD-LAND]`

## Variants, materials, and aids

- The Written and Oral modules can be booked and certified separately or together. Paper and digital forms have the same structure and test formats. Digital written responses are entered on the platform; digital Hören uses headphones; digital speaking is conducted virtually by two ÖSD examiners and recorded. `[OSD-EXEC pp. 3, 13–15]`
- The current regulations allow paper and computer modules to be combined. Record the booked delivery mode for each module when planning practice. Confirm the option with the centre. `[OSD-REG §1]`
- Adult use is recommended from age 16; the youth variant is intended from age 14 and changes topics rather than requirements. `[OSD-LAND; OSD-YOUTH]`
- An inspected physical monolingual or bilingual dictionary is permitted. Specialist dictionaries, inserted sheets, and notes in the dictionary are prohibited. Personal notes, learning materials, phones, watches, smart devices, and other unauthorised electronics are not permitted. `[OSD-EXEC pp. 4, 7–10; OSD-REG §§8–10]`
- Paper speaking uses stamped concept paper; brief preparation notes may be used. Digital speaking permits the platform's preparation notes. Drafts are not scored. `[OSD-EXEC pp. 3, 8–10, 14]`

## Scoring map and pass algorithm

| Result | Maximum | Mandatory pass conditions | Predicate bands |
| --- | ---: | --- | --- |
| Lesen | 20 | At least 10 | No separate certificate predicate |
| Hören | 20 | At least 10 | No separate certificate predicate |
| Schreiben | 30 | At least 15 | No separate certificate predicate |
| Written module | 70 | Lesen ≥10, Hören ≥10, Schreiben ≥15, **and** total ≥42 | 62–70 very good; 53–61 good; 42–52 pass; otherwise fail |
| Oral module | 30 | Total ≥18 **and** no zero in a starred global criterion | 27–30 very good; 23–26 good; 18–22 pass; otherwise fail |
| Combined result | 100 | Both modules pass | 88–100 very good; 75–87 good; 60–74 pass; otherwise fail |

`[OSD-GB; OSD-EXEC pp. 12–13; OSD-SPEAK]`

```text
written_pass =
    0 <= lesen <= 20 AND 0 <= hoeren <= 20 AND 0 <= schreiben <= 30
    AND lesen >= 10 AND hoeren >= 10 AND schreiben >= 15
    AND lesen + hoeren + schreiben >= 42

oral_pass =
    0 <= sprechen <= 30 AND sprechen >= 18
    AND no_starred_global_oral_criterion_is_zero

full_pass = written_pass AND oral_pass
```

Never let the combined total rescue a failed subtest, module, or oral knockout. The bundled calculator accepts already-established result points; it does not derive productive scores from learner work.

### Receptive conversions

- Lesen Tasks 1 and 2 contribute their correct counts directly, up to 5 each. Task 3 converts 20–18/17–15/14–11/10–7/6–4/3–0 correct to 5/4/3/2/1/0 points. Task 4 converts 10–9/8–7/6–5/4–3/2–1/0 correct to 5/4/3/2/1/0. `[OSD-MODEL pp. 20–22]`
- Hören Task 1 contributes up to 10 directly; a blank or double-marked item scores zero, and all ten responses marked identically make the task zero. Task 2 first awards measurement points and converts totals 45–43/42–40/39–37/36–33/32–29/28–24/23–19/18–14/13–9/8–4/3–0 to 10/9/8/7/6/5/4/3/2/1/0 result points. `[OSD-MODEL pp. 20–22]`

### Productive criteria and zero gates

Writing uses task fulfilment `A` as a deduction of 0, −1, −2, −3, or `n. b.*` (`nicht bestanden`), plus appropriateness `K`, cohesion `T`, lexis `L`, and formal accuracy `F`. In Task 1, `K` is worth 3 and `T` 2; in Task 2, `K` is worth 2 and `T` 3. `L` and `F` are worth 5 each in both tasks. `A = n. b.*` or a starred zero in `K/T/L/F` makes that entire task zero. Task 2 below half the requested length receives `n. b.*`; for an approximately 120-word instruction, this means fewer than 60 words. The current public sheet does not state the same standalone length gate for Task 1. `[OSD-WRITE PDF pp. 1–2]`

The public `Mustertexte` file supplies performances for blind rating practice, but it does not print an authoritative current criterion score and written commentary for every text. Keep general ZB2, `/Österreich`, youth, and other-prompt material separate, and do not treat the set as a scored Version 6.0 anchor bank. `[OSD-WRITE-SAMPLES]`

Speaking Version 4.0 awards 3/2/1/0 for the communicative goal and appropriateness of each task. Across all three tasks, expression/resources, intelligibility/pronunciation/intonation/fluency, and formal accuracy each receive an integer from 0 to 7 within the published 7-6, 5-4, 3-2, and 1-0 bands. The task criteria contribute 9 and the global criteria 21, for 30 maximum. A task-specific zero is not an automatic failure; a zero in any starred global criterion fails the Oral module even if its arithmetic total reaches 18. `[OSD-SPEAK]`

The sound criterion is bundled: ÖSD publishes no separate subweights for intelligibility, pronunciation, intonation, and fluency. A retained accent is not itself a deduction; judge clarity, prosody, pace, pausing, and conversational effort. Without usable audio this global criterion and its starred gate are unresolved, so a transcript cannot support a complete total or oral pass/fail conclusion. `[OSD-SPEAK]`

## Examiner behaviour

Two examiners conduct and assess the oral module. One moderates; in a solo examination the interlocutor partners Tasks 1 and 3 and asks short, non-leading open questions after Task 2 while keeping their own speaking share low. A brief opening exchange is not scored, and paper recording starts afterward. Pair candidates are rated individually, not comparatively. Both examiners rate independently, then seek consensus after the candidate leaves; the recording can be checked, and current general rules control unresolved disagreement. `[OSD-EXEC pp. 9-12; OSD-CHECKLIST; OSD-REG]`

Officially linked pair, digital-format, and digital-solo videos demonstrate flow and examiner roles but have no public completed current Version 4.0 score sheet or criterion commentary. The public `Megi` trial-rating form is blank. Use these assets for procedure, never as numeric anchors. `[OSD-SPEAK-VIDEOS; OSD-SPEAK-TRIAL]`

## Boundary tests

| Case | Inputs | Expected result |
| --- | --- | --- |
| Clear pass | L16, H15, W24, S24; no oral zero | Both modules pass; total 79, overall `good` |
| Clear fail | L8, H9, W12, S14 | Both modules fail |
| High total, knockout | L9, H20, W30, S30 | Written fails because Lesen <10; total 89 cannot rescue it |
| Exact boundary | L10, H10, W22, S18; no oral zero | Both modules pass; total 60, overall `pass` |

Mutation check: the boundary case fails the Oral module if any starred global speaking criterion is zero.

## Retakes and certificates

Each module may be repeated without a numerical limit; for this two-module examination the entire Written module, not an individual Lesen/Hören/Schreiben subtest, is repeated. ÖSD recommends waiting at least four weeks after failure, while centres may set an interval. Passing both modules in one sitting yields a combined certificate; results passed within one year at the same centre can also be combined. `[OSD-REG §13; OSD-PATH; OSD-LAND]`

## Official source ledger

Sources were originally retrieved 2026-08-19; provider landing pages, receptive models, and writing evidence were rechecked 2026-08-22; speaking task, rubric, examiner, and public-video evidence was rechecked 2026-08-23; the complete active official set was rechecked 2026-08-26. No numeric or procedural rule changed in the 2026-08-26 review.

- **OSD-LAND:** ÖSD, [ÖSD Zertifikat B2](https://osd.at/portfolio-item/osd-zertifikat-b2-zb2/), current page; sections `Prüfungsziel`, `Prüfungsmodule`, and `Prüfungsdurchführung`. The former `/die-pruefungen/osd-prufungen/` landing URL returned 404 on 2026-08-22 and was replaced.
- **OSD-REG:** ÖSD, [Prüfungsordnung](https://osd.at/wp-content/uploads/2026/08/OSD-Prufungsordnung_gueltig-ab-01.08.2026.pdf), effective 2026-08-01; printed pp. 3–5, 8–16, 19.
- **OSD-EXEC:** ÖSD, [Durchführungsbestimmungen ÖSD Zertifikat B2](https://www.osd.at/wp-content/uploads/2023/09/ZB2-Durchfuhrungsbestimmungen_10_2023.pdf), effective 2023-10-01; printed pp. 3–15.
- **OSD-MODEL:** ÖSD, [current adult ZB2 model-set bundle](https://osd.at/wp-content/uploads/2026/08/ZB2-Modellsatz.zip), August 2026 upload. The bundle contains the four-section booklet and two listening tracks.
- **OSD-WRITE:** ÖSD, [Auswertungsbogen Schreiben, version 6.0](https://osd.at/wp-content/uploads/2024/09/ZB2-AW_s_Ver.6.0_WEB_24_09_24.pdf), 2024-09-24, PDF pp. 1–2 (Task 1 / Task 2); historical locator corrected 2026-10-13.
- **OSD-WRITE-SAMPLES:** ÖSD, [Mustertexte zu Schreiben ÖSD Zertifikat B2](https://www.osd.at/wp-content/uploads/2022/03/Mustertexte-zu-Schreiben-OeSD-Zertifikat-B2.pdf), eight public pages; blind-practice evidence rather than a current scored anchor key.
- **OSD-SPEAK:** ÖSD, [current Auswertungsbogen Sprechen, version 4.0](https://osd.at/wp-content/uploads/2026/10/ZB2-AW_m_Ver.4.0_WEB_11_09_26.pdf), PDF p. 1. Use the version linked from the adult and youth product pages.
- **OSD-SPEAK-HISTORICAL:** [Version 3.0](https://osd.at/wp-content/uploads/2024/09/ZB2-AW_m_Ver.3.0_WEB_24_09_24.pdf), 2024-09-24; historical baseline, superseded as the current linked rubric.
- **OSD-SPEAK-INDIVIDUAL:** ÖSD, [Einzelbewertung Sprechen, version 3.0](https://www.osd.at/wp-content/uploads/2024/08/ZB2_Einzelbewertung_m_Ver.3.0_13_08_24.pdf), 2024-08-13; historical detailed descriptors; the current final Version 4.0 sheet controls current wording and scoring.
- **OSD-CHECKLIST:** ÖSD, [Checkliste - Mündliche Prüfung Papierversion](https://www.osd.at/wp-content/uploads/2024/01/checkliste-muendlich.pdf), November 2023; interlocutor restraint, question form, and paper recording flow.
- **OSD-SPEAK-VIDEOS:** ÖSD current landing-page links to the [pair example](https://www.youtube.com/watch?v=nFQljN4Oeio), [digital format demonstration](https://www.youtube.com/watch?v=AnBadVsFSu4), and [digital solo example](https://www.youtube.com/watch?v=3H8VMowHb-o); procedure evidence without public criterion scores.
- **OSD-SPEAK-TRIAL:** ÖSD, [Probebewertungen ZB2 - mündliche Prüfung](https://www.osd.at/wp-content/uploads/2025/02/EQ_ZB2_Name_Vorname_m_27_02_25.pdf), 2025-02-27; blank trainee form, not a scoring key.
- **OSD-GB:** ÖSD, [Gesamtbogen, version 5.0](https://osd.at/wp-content/uploads/2026/08/ZB2-GB_Ver.5.0_05_06_26.pdf), file dated 2026-06-05, p. 1.
- **OSD-YOUTH:** ÖSD, [ÖSD Zertifikat B2 / Jugendliche](https://osd.at/portfolio-item/osd-zertifikat-b2-jugendliche-zb2-j/). Under *Prüfungsmodule*, open the matching youth subtest links. The [youth listening ZIP](https://osd.at/wp-content/uploads/2026/08/ZB2_Jugendliche_Modellsatz_HV.zip) contains its booklet and two audio tracks.
- **OSD-PATH:** ÖSD, [Frequently asked questions](https://osd.at/faq/), items 13–15 on certificates and retakes.

Conflict decisions: current-linked Speaking Version 4.0 controls over Version 3.0. The Oct-13 complete-sheet comparison found only reference-heading and version-footer changes; scoring, starred-zero gates and descriptors are unchanged. No printed effective date or actual examination-cycle applicability was established. The 2026 result sheet controls current minima and bands; historically Speaking Version 3.0 replaced the obsolete Version 2.0 sheet and its native-speaker-oriented wording; the 2024 productive rubrics replace older model-booklet criteria; the 2026 model replaces older public model files; the August 2026 general regulations replace earlier general regulations. The current Version 4.0 final sheet controls over the historical August 2024 individual sheet. On 2026-08-26 the former retake-guidance URL returned 404 and was replaced by the current official page; its unlimited-attempt, whole-Written-module, and recommended four-week-wait guidance was unchanged. No newer ZB2-specific execution rules were linked or indexed at the snapshot date.
