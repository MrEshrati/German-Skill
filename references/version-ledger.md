# Version and source ledger

## Current release

| Field | Value |
| --- | --- |
| Version | 0.2.0 |
| Snapshot date | 2026-08-19 |
| Integrated work packages | WP0 and WP1 |
| Primary exam target | ÖSD Zertifikat B2 |
| Additional selectable providers | Goethe-Zertifikat B2 and telc Deutsch B2 |
| Provider profiles and numeric rules | Not bundled until WP2; verify live from current official documents |

`VERSION`, the current-version line and history in `README.md`, and this ledger must be updated in the same change for every material enhancement. A completed work package or backward-compatible capability addition increments the minor version during `0.x`; a correction or source refresh without a material capability change increments the patch version. Reserve `1.0.0` for the roadmap definition of done.

## Release history

| Version | Date | State | Integrated change |
| --- | --- | --- | --- |
| 0.2.0 | 2026-08-19 | Complete | WP1 source-located CEFR B2 construct, B1/B2/upper-B2/C1 boundaries, permitted imperfection, provider-alignment separation, and packaging/link repair |
| 0.1.0 | 2026-08-19 | Complete | WP0 operating contract, request-routing and input rules, acceptance prompts, source policy, research roadmap, and version ledger |

## Active source ledger

| ID | Evidence type | Issuer | Document/version | Direct URL | Landing URL | Retrieved | Claims supported | Printed location | Mutable? | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CEFR-2020 | CEFR interpretation | Council of Europe | *Common European Framework of Reference for Languages: Learning, teaching, assessment - Companion volume*, April 2020, ISBN 978-92-871-8621-8 | <https://rm.coe.int/common-european-framework-of-reference-for-languages-learning-teaching/16809ea0d4> | <https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-companion-volume-and-its-language-versions> | 2026-08-19 | Provider-neutral B1/B2/upper-B2/C1 construct; reception, production, interaction, mediation, strategies, linguistic, sociolinguistic, pragmatic, orthographic, and phonological competence | pp. 36-43, 47-122, 129-142; appendices pp. 173-190 | Low; links/version may change | Active |
| COE-FRAMEWORK | Official explanatory page | Council of Europe | “The framework”, current web page | <https://www.coe.int/en/web/common-european-framework-reference-languages/introduction-and-context> | <https://www.coe.int/en/web/common-european-framework-reference-languages/introduction-and-context> | 2026-08-19 | Six reference levels plus plus-levels; CEFR uses beyond scales; separation between framework and validation of examinations | Sections “Six levels of foreign language proficiency” and “The CEFR is much more than proficiency scales”; “Important note” | Yes | Active |
| OSD-B2-ALIGN | Provider alignment | ÖSD | “ÖSD Zertifikat B2 (ZB2)”, current web page | <https://www.osd.at/die-pruefungen/osd-prufungen/oesd-zertifikat-b2-zb2/> | <https://www.osd.at/die-pruefungen/osd-prufungen/oesd-zertifikat-b2-zb2/> | 2026-08-19 | ÖSD identifies ZB2 as a B2-level examination and describes broad communicative aims | “Prüfungsziel” | Yes | Alignment only; no numeric rules integrated |
| GOETHE-B2-ALIGN | Provider alignment | Goethe-Institut | “Goethe-Zertifikat B2”, current web page | <https://www.goethe.de/ins/de/en/m/prf/prf/gzb2.html> | <https://www.goethe.de/ins/de/en/m/prf/prf/gzb2.html> | 2026-08-19 | Goethe identifies the examination with level B2 of the CEFR scale | Introductory examination description | Yes | Alignment only; no numeric rules integrated |
| TELC-B2-ALIGN | Provider alignment | telc gGmbH | “telc Deutsch B2”, current web page | <https://www.telc.net/sprachpruefungen/zertifikatspruefung/deutsch/telc-deutsch-b2/> | <https://www.telc.net/sprachpruefungen/zertifikatspruefung/deutsch/telc-deutsch-b2/> | 2026-08-19 | telc identifies the examination and communicative target at GER/CEFR B2 | Section “Die GER-Stufe B2” | Yes | Alignment only; no numeric rules integrated |

## Claim change log

| Date | Version | Claim IDs | Change | Conflict or supersession decision |
| --- | --- | --- | --- | --- |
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
