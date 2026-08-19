# Coach German B2

Current version: **0.2.0** ([`VERSION`](VERSION) is the source of truth)

Source snapshot: **2026-08-19**

Coach German B2 is a research-grounded Codex skill for German learning from foundations through CEFR B2 and for provider-aware B2 exam preparation. It separates teaching, deliberate-practice coaching, test strategy, examiner-style simulation, and provisional assessment so that each mode follows the right evidence and constraints.

ÖSD Zertifikat B2 is the primary exam target. Goethe-Zertifikat B2 and telc Deutsch B2 are supported only after the provider and variant are identified and their current official rules are verified.

## Capabilities

The skill is designed to:

- route learning, practice, simulation, and assessment requests to the appropriate workflow;
- explain grammar, vocabulary, usage, pronunciation, and regional standard variation;
- correct sentences and writing with rule-based explanations and targeted follow-up practice;
- diagnose reading, listening, writing, speaking, grammar, vocabulary, and pronunciation separately;
- build adaptive A1-to-B2 study plans around observed needs, available time, and exam risk;
- teach reading and listening strategies without relying on keyword matching alone;
- evaluate writing against CEFR B2 or a verified provider rubric when the required evidence is available;
- run neutral, examiner-style speaking simulations and give feedback after the simulation ends; and
- report readiness with evidence, uncertainty, and provider-specific threshold checks.

The capability envelope is broader than the currently integrated research. Version 0.2.0 establishes routing/version control and the CEFR B2 construct; later work packages add provider maps, language-system depth, skill-specific protocols, learning design, calibration, and maintenance automation.

## Limits and safeguards

- This is an educational coaching tool, not an official examination service. It cannot issue a certificate, official score, or guaranteed pass prediction.
- ÖSD, Goethe, and telc formats, timing, scoring, aids, and pass rules are not interchangeable.
- Mutable exam facts must be checked against current official provider material before high-stakes use.
- A transcript cannot support a pronunciation or intonation score; usable audio is required.
- Generated assessment is provisional and should be calibrated against human or official benchmark judgments for consequential decisions.
- The skill uses public sample material or original practice material. It does not reproduce confidential, leaked, or substantial copyrighted exam content.
- The active scope is general-adult German through B2. C1 transition planning is possible, but C1 exam simulation and scoring are outside the current scope.

## Install

Clone or copy the repository into a discoverable Codex skills directory:

```text
$CODEX_HOME/skills/coach-german-b2
```

If `CODEX_HOME` is not set, use:

```text
~/.codex/skills/coach-german-b2
```

The installed directory must contain `SKILL.md` at its root. Start a new Codex session after installation so skill discovery can refresh. Invoke it explicitly with `$coach-german-b2`, or ask a matching German-learning or B2-preparation question and allow normal skill selection.

## Repository layout

```text
German-Skill/
├── SKILL.md                 Skill entry point, routing, and operating contract
├── README.md                GitHub overview, status, and public version history
├── VERSION                  Canonical current version
└── references/              Mode-specific guidance, source records, and version ledger
    ├── scope-routing.md      Work Package 0 routing and input rules
    ├── acceptance-prompts.md Behavioral routing and boundary checks
    ├── source-policy.md      Source hierarchy, freshness, and claim labels
    ├── version-ledger.md     Internal release and source-change record
    ├── research-roadmap.md   Work packages, research rules, and definition of done
    └── cefr-b2-standard.md   Work Package 1 CEFR B2 construct
```

Additional focused references and deterministic scripts are added only when their work package provides a concrete need for them.

## Roadmap status

| Work package | Version | Status on 2026-08-19 | Outcome |
| --- | --- | --- | --- |
| WP0 — Scope, user cases, and version control | 0.1.0 | Complete | Mode routing, input requirements, defaults, safe fallbacks, provider separation, and version tracking |
| WP1 — Define the B2 construct | 0.2.0 | Complete | CEFR-aligned reception, production, interaction, mediation, strategies, competence, permitted imperfection, and B1/B2/upper-B2/C1 boundary guidance |
| WP2–WP10 | Future versions | Planned | Provider profiles, language map, receptive/productive skills, learning design, calibration, live interaction, and maintenance |

See [`references/research-roadmap.md`](references/research-roadmap.md) for research questions, acceptance criteria, and the full definition of done.

## Source freshness

The bundled research is a dated snapshot, not a promise that external rules remain unchanged. The repository snapshot date is **2026-08-19**. The CEFR construct is anchored in Council of Europe material, while exact provider rules must come from the provider's current official documents.

Before stating current task counts, timing, point scales, word limits, permitted aids, pass thresholds, or retake rules:

1. check the official provider landing page and controlling documents when current web access is available;
2. record the issuer, title, version or publication date, URL, retrieval date, and supported claim in `references/version-ledger.md`; and
3. if live verification is unavailable, use only a dated bundled reference that actually contains the claim, state its snapshot date and limitation, and withhold exact provider rules when no provider profile is bundled.

Source or scoring changes must replace superseded active claims rather than leaving conflicting versions in force.

## Versioning and release policy

This project follows Semantic Versioning:

- **MAJOR** (`X.0.0`) for incompatible changes to the skill's public behavior, routing contract, supported scope, or resource structure;
- **MINOR** (`0.X.0`) for backward-compatible material capabilities, completed work packages, new provider coverage, or substantial new workflows; and
- **PATCH** (`0.0.X`) for backward-compatible corrections, source refreshes, calculation fixes, and instruction clarifications.

[`VERSION`](VERSION) is the single source of truth and contains exactly one SemVer value. Every material enhancement must bump that value. In the same release change, maintainers must also update:

- the current-version line, roadmap status, and version history in this README;
- `references/version-ledger.md`, including the source snapshot and changed claims; and
- any release notes or Git tag that a maintainer chooses to publish.

The three required records—`VERSION`, README, and version ledger—must agree before a release is considered complete. If a Git tag is published, it must use `vX.Y.Z`, match the same version, and be created only after the acceptance checks pass.

## Version history

| Version | Date | State | Summary |
| --- | --- | --- | --- |
| 0.2.0 | 2026-08-19 | Complete | Work Package 1: source-located CEFR B2 construct, permitted imperfection, explicit B1/B2/upper-B2/C1 boundaries, and honest fallbacks for planned provider profiles |
| 0.1.0 | 2026-08-19 | Complete | Work Package 0: scope, request routing, input/default rules, safe fallbacks, provider separation, and version ledger |

## Disclaimer

This independent project is not affiliated with, endorsed by, or authorised by the Council of Europe, ÖSD, Goethe-Institut, or telc. Provider names are used only to identify public exam profiles. Always rely on the relevant provider's current official regulations for registration, permitted aids, scoring, results, and certification decisions.
