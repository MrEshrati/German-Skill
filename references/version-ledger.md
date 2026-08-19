# Version and source ledger

## Current release

| Field | Value |
| --- | --- |
| Version | 0.3.0 |
| Snapshot date | 2026-08-19 |
| Integrated work packages | WP0, WP1, and WP2 |
| Primary exam target | ÖSD Zertifikat B2 |
| Additional selectable providers | Goethe-Zertifikat B2 and telc Deutsch B2 |
| Provider profiles and numeric rules | Isolated profiles and deterministic checks bundled; verify mutable facts live before consequential use |

`VERSION`, the current-version line and history in `README.md`, and this ledger must be updated in the same change for every material enhancement. A completed work package or backward-compatible capability addition increments the minor version during `0.x`; a correction or source refresh without a material capability change increments the patch version. Reserve `1.0.0` for the roadmap definition of done.

## Release history

| Version | Date | State | Integrated change |
| --- | --- | --- | --- |
| 0.3.0 | 2026-08-19 | Complete | WP2 isolated ÖSD, Goethe, and telc task/scoring profiles, current conflict decisions, deterministic pass calculator, and provider boundary tests |
| 0.2.0 | 2026-08-19 | Complete | WP1 source-located CEFR B2 construct, B1/B2/upper-B2/C1 boundaries, permitted imperfection, provider-alignment separation, and packaging/link repair |
| 0.1.0 | 2026-08-19 | Complete | WP0 operating contract, request-routing and input rules, acceptance prompts, source policy, research roadmap, and version ledger |

## Active source ledger

| ID | Evidence type | Issuer | Document/version | Direct URL | Landing URL | Retrieved | Claims supported | Printed location | Mutable? | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CEFR-2020 | CEFR interpretation | Council of Europe | *Common European Framework of Reference for Languages: Learning, teaching, assessment - Companion volume*, April 2020, ISBN 978-92-871-8621-8 | <https://rm.coe.int/common-european-framework-of-reference-for-languages-learning-teaching/16809ea0d4> | <https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-companion-volume-and-its-language-versions> | 2026-08-19 | Provider-neutral B1/B2/upper-B2/C1 construct; reception, production, interaction, mediation, strategies, linguistic, sociolinguistic, pragmatic, orthographic, and phonological competence | pp. 36-43, 47-122, 129-142; appendices pp. 173-190 | Low; links/version may change | Active |
| COE-FRAMEWORK | Official explanatory page | Council of Europe | “The framework”, current web page | <https://www.coe.int/en/web/common-european-framework-reference-languages/introduction-and-context> | <https://www.coe.int/en/web/common-european-framework-reference-languages/introduction-and-context> | 2026-08-19 | Six reference levels plus plus-levels; CEFR uses beyond scales; separation between framework and validation of examinations | Sections “Six levels of foreign language proficiency” and “The CEFR is much more than proficiency scales”; “Important note” | Yes | Active |
| OSD-B2-ALIGN | Provider alignment | ÖSD | “ÖSD Zertifikat B2 (ZB2)”, current web page | <https://www.osd.at/die-pruefungen/osd-prufungen/oesd-zertifikat-b2-zb2/> | <https://www.osd.at/die-pruefungen/osd-prufungen/oesd-zertifikat-b2-zb2/> | 2026-08-19 | ÖSD identifies ZB2 as a B2-level examination and describes broad communicative aims | “Prüfungsziel” | Yes | Active alignment; detailed rules in `exam-osd-zb2.md` |
| GOETHE-B2-ALIGN | Provider alignment | Goethe-Institut | “Goethe-Zertifikat B2”, current web page | <https://www.goethe.de/ins/de/en/m/prf/prf/gzb2.html> | <https://www.goethe.de/ins/de/en/m/prf/prf/gzb2.html> | 2026-08-19 | Goethe identifies the examination with level B2 of the CEFR scale | Introductory examination description | Yes | Active alignment; detailed rules in `exam-goethe-b2.md` |
| TELC-B2-ALIGN | Provider alignment | telc gGmbH | “telc Deutsch B2”, current web page | <https://www.telc.net/sprachpruefungen/zertifikatspruefung/deutsch/telc-deutsch-b2/> | <https://www.telc.net/sprachpruefungen/zertifikatspruefung/deutsch/telc-deutsch-b2/> | 2026-08-19 | telc identifies the examination and communicative target at GER/CEFR B2 | Section “Die GER-Stufe B2” | Yes | Active alignment; detailed rules in `exam-telc-b2.md` |
| OSD-REG-2026 | Official rule | ÖSD | *Prüfungsordnung*, effective 2026-08-01 | <https://www.osd.at/wp-content/uploads/2026/08/OSD-Prufungsordnung_gu%E2%95%A0eltig-ab-01.08.2026.pdf> | <https://www.osd.at/die-pruefungen/osd-prufungen/oesd-zertifikat-b2-zb2/> | 2026-08-19 | Current general eligibility, aids, evaluation authority, certification, and repetition rules | pp. 3–5, 8–16, 19 | Yes | Active; replaces earlier general regulations |
| OSD-EXEC-2023 | Official rule | ÖSD | *Durchführungsbestimmungen ÖSD Zertifikat B2*, effective 2023-10-01 | <https://www.osd.at/wp-content/uploads/2023/09/ZB2-Durchfuhrungsbestimmungen_10_2023.pdf> | <https://www.osd.at/die-pruefungen/osd-prufungen/oesd-zertifikat-b2-zb2/> | 2026-08-19 | Module/task structure, timing, dictionary use, examiner behaviour, scoring framework, and digital differences | pp. 3–15 | Yes | Active where not replaced by newer general rules or sheets |
| OSD-WRITE-2024 | Official rubric | ÖSD | *Auswertungsbogen Schreiben*, version 6.0, 2024-09-24 | <https://osd.at/wp-content/uploads/2024/09/ZB2-AW_s_Ver.6.0_WEB_24_09_24.pdf> | <https://www.osd.at/die-pruefungen/osd-prufungen/oesd-zertifikat-b2-zb2/> | 2026-08-19 | Writing weights, bands, not-assessable and starred-zero gates | pp. 1–2 | Yes | Active; replaces older model criteria |
| OSD-SPEAK-2024 | Official rubric | ÖSD | *Auswertungsbogen Sprechen*, version 3.0, 2024-09-24 | <https://osd.at/wp-content/uploads/2024/09/ZB2-AW_m_Ver.3.0_WEB_24_09_24.pdf> | <https://www.osd.at/die-pruefungen/osd-prufungen/oesd-zertifikat-b2-zb2/> | 2026-08-19 | Speaking weights and starred global zero gates | p. 1 | Yes | Active |
| OSD-RESULT-2026 | Official score sheet | ÖSD | *Gesamtbogen*, version 5.0, file dated 2026-06-05 | <https://osd.at/wp-content/uploads/2026/08/ZB2-GB_Ver.5.0_05_06_26.pdf> | <https://www.osd.at/die-pruefungen/osd-prufungen/oesd-zertifikat-b2-zb2/> | 2026-08-19 | Current maxima, subtest minima, module thresholds, and conditional predicate bands | p. 1 | Yes | Active |
| OSD-MODEL-2026 | Official public model | ÖSD | *ZB2 Modellsatz* bundle, server version 2026-01 | <https://osd.at/wp-content/uploads/2026/01/ZB2-Modellsatz.zip> | <https://www.osd.at/die-pruefungen/osd-prufungen/oesd-zertifikat-b2-zb2/> | 2026-08-19 | Public task examples and receptive score conversions | internal pp. 1–22 | Yes | Active public model; do not reproduce tasks |
| OSD-YOUTH-2026 | Official product page | ÖSD | “ÖSD Zertifikat B2 / Jugendliche”, current page | <https://www.osd.at/die-pruefungen/osd-prufungen/oesd-zertifikat-b2-jugendliche-zb2-j/> | <https://www.osd.at/die-pruefungen/osd-prufungen/oesd-zertifikat-b2-jugendliche-zb2-j/> | 2026-08-19 | Same requirements/format with youth-adapted topics; age 14+ audience | `Prüfungsziel`, `Prüfungsmodule` | Yes | Active |
| OSD-PATH-2026 | Official procedural page | ÖSD | “Ihr Weg zum ÖSD-Zertifikat”, current page | <https://osd.at/pruefungen-machen/ihr-weg-zum-oesd-zertifikat/> | <https://osd.at/pruefungen-machen/ihr-weg-zum-oesd-zertifikat/> | 2026-08-19 | Unlimited attempts, whole-Written-module repetition, recommended four-week wait | section 9 | Yes | Active |
| GOETHE-PO-2025 | Official rule | Goethe-Institut | *Prüfungsordnung / Exam Guidelines*, version 2025-09-01 | <https://www.goethe.de/pro/relaunch/prf/de/Pruefungsordnung.pdf> | <https://www.goethe.de/ins/de/de/prf/prf/gzb2.html> | 2026-08-19 | Delivery modes, age guidance, aids, certificate combination, and retakes | pp. 3–4, 9–10, 13–15, 20–21 | Yes | Active |
| GOETHE-DFB-2025 | Official rule | Goethe-Institut | *Durchführungsbestimmungen Goethe-Zertifikat B2*, version 2025-09-01 | <https://www.goethe.de/pro/relaunch/prf/de/Durchfuehrungsbestimmungen_B2.pdf> | <https://www.goethe.de/de/spr/prf/ueb/pb2.html> | 2026-08-19 | Modules, timings, receptive conversion, productive rating process, pass bands, and digital/online differences | pp. 3–17 | Yes | Active; German controls |
| GOETHE-MODEL-A-2025 | Official public model/rubric | Goethe-Institut | *Modellsatz Erwachsene*, second edition 2025-08 | <https://www.goethe.de/pro/relaunch/prf/materialien/B2/b2_modellsatz_erwachsene.pdf> | <https://www.goethe.de/de/spr/prf/ueb/pb2.html> | 2026-08-19 | Adult task map, instructions, writing and speaking rubrics | pp. 6–50 | Yes | Active public model |
| GOETHE-MODEL-Y-2025 | Official public model/rubric | Goethe-Institut | *Modellsatz Jugendliche*, second edition 2025-08 | <https://www.goethe.de/pro/relaunch/prf/materialien/B2/b2_modellsatz_jugendliche.pdf> | <https://www.goethe.de/de/spr/prf/ueb/pb2.html> | 2026-08-19 | Youth task map and identical scoring structure with youth-adapted content | pp. 6–50 | Yes | Active public model |
| GOETHE-RESULTS-LIVE | Official explanatory page | Goethe-Institut | “Informationen zu den Prüfungsergebnissen – Goethe-Zertifikat B2”, current page | <https://www.goethe.de/de/spr/prf/pes/pab2.html> | <https://www.goethe.de/de/spr/prf/pes/pab2.html> | 2026-08-19 | Independent module result scale, pass threshold, and predicates | B2 result table | Yes | Active |
| TELC-REG-2025 | Official rule | telc gGmbH | *Prüfungsregularien*, valid 2025-04-15 | <https://www.telc.net/fileadmin/user_upload/pdfs/AGB_Pruefungsordnung/9994-P00-150010.pdf> | <https://www.telc.net/sprachpruefungen/zertifikatspruefung/deutsch/telc-deutsch-b2/> | 2026-08-19 | Current aids, administration, misconduct, component credit, and 12-month partial-retake rule | pp. 13–16, 19, 23–24, 26 | Yes | Active; replaces conflicting older model procedures |
| TELC-MODEL-2021 | Official public model/rubric | telc gGmbH | *telc Deutsch B2 Übungstest 1 / Modelltest*, tenth edition 2021 | <https://shop.telc.net/media/catalog/product/file/2/0/20201223_5023-b00-010201_web.pdf> | <https://www.telc.net/sprachpruefungen/zertifikatspruefung/deutsch/telc-deutsch-b2/> | 2026-08-19 | Task map, scoring maxima, productive rubrics, component thresholds, and predicate bands | pp. 5, 15–20, 32–46 | Yes | Active for task/scoring detail; newer regulation controls conflicts |
| TELC-HANDBOOK-2019 | Official handbook | telc gGmbH | *telc Deutsch B2 Handbuch*, eighth revised edition 2019 | <https://www.telc.net/fileadmin/user_upload/pdfs/Handbuch_und_Tipps_fuer_Pruefungsvorbereitung/Deutsch_B2_Handbuch.pdf> | <https://www.telc.net/sprachpruefungen/zertifikatspruefung/deutsch/telc-deutsch-b2/> | 2026-08-19 | Scope, minimum writing length, and public task/rubric explanation | pp. 18, 36–47 | Yes | Active where consistent with current regulation/model |
| TELC-MODES-LIVE | Official explanatory page | telc gGmbH | “Papierbasierte, hybride und digitale Prüfungen”, current page | <https://www.telc.net/sprachpruefungen/infos-fuer-pruefungszentren/pruefungen-papierbasiert-hybrid-digital/> | <https://www.telc.net/sprachpruefungen/zertifikatspruefung/deutsch/telc-deutsch-b2/> | 2026-08-19 | Delivery-mode definitions and equivalence statement | mode sections | Yes | Active |

## Claim change log

| Date | Version | Claim IDs | Change | Conflict or supersession decision |
| --- | --- | --- | --- | --- |
| 2026-08-19 | 0.3.0 | OSD-REG-2026, OSD-EXEC-2023, OSD-WRITE-2024, OSD-SPEAK-2024, OSD-RESULT-2026, OSD-MODEL-2026, OSD-YOUTH-2026, OSD-PATH-2026, GOETHE-PO-2025, GOETHE-DFB-2025, GOETHE-MODEL-A-2025, GOETHE-MODEL-Y-2025, GOETHE-RESULTS-LIVE, TELC-REG-2025, TELC-MODEL-2021, TELC-HANDBOOK-2019, TELC-MODES-LIVE | Added isolated provider task/scoring profiles and deterministic pass checks with boundary cases | Newer controlling regulations and rubrics supersede conflicting aid, retake, and scoring wording in older public models; provider arithmetic remains isolated |
| 2026-08-19 | 0.2.0 | CEFR-2020, COE-FRAMEWORK | Added a paraphrased B2 construct with exact scale/page routing and explicit permitted imperfection | The 2020 Companion Volume descriptor set controls over the replaced 2001 illustrative descriptors; the 2001 conceptual framework remains valid where the Companion Volume points back to it |
| 2026-08-19 | 0.1.0 | COE-FRAMEWORK, OSD-B2-ALIGN, GOETHE-B2-ALIGN, TELC-B2-ALIGN | Recorded official entry points and narrow alignment-only scope claims without importing provider task or scoring rules | Provider-neutral construct research is deferred to WP1; provider-specific operationalisation is deferred to isolated WP2 profiles |

## Maintenance record template

Add one row to the active source ledger or change log for every material source update. Include:

- a stable claim ID;
- evidence type and issuer;
- exact document and version/publication date;
- direct and landing URLs;
- retrieval date and exact page/section;
- the narrow claim supported;
- whether the claim can become stale;
- active, superseded, or alignment-only status; and
- the decision taken when official sources conflict.

Do not leave two conflicting rows active. Preserve superseded rows for traceability, label them superseded, and point to the replacement claim ID.
