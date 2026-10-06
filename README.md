# Coach German B2

Current version: **1.0.0** ([`VERSION`](VERSION) is the source of truth)

Source snapshot: **2026-08-26**

Coach German B2 is a research-grounded Codex skill for German learning from foundations through CEFR B2 and for provider-aware B2 exam preparation. It separates teaching, deliberate-practice coaching, test strategy, examiner-style simulation, and provisional assessment so that each mode follows the right evidence and constraints.

ÖSD Zertifikat B2 is the primary exam target. Goethe-Zertifikat B2 and telc Deutsch B2 are supported through separate, dated profiles after the provider and variant are identified. Mutable rules are still verified against current official material for high-stakes use.

## Planned C1–C2 and TestDaF upgrade

The [upgrade roadmap](references/testdaf-c1-c2-upgrade-roadmap.md) defines eleven implementation milestones for a German coach through C1–C2, primarily preparing learners for TestDaF TDN 4 in all four sections and higher. It preserves and extends the existing research, keeps digital and paper TestDaF separate, and specifies acceptance checks and a commit/push checkpoint after each step in this repository. Version 1.0.0 remains the current B2 release; the planned stable upgrade is 2.0.0.

Step 1 research is available in the [preservation inventory](references/research-preservation-map.md), [dated TestDaF ledger](references/testdaf-source-ledger.md), separate [digital](references/exam-testdaf-digital.md) and [paper](references/exam-testdaf-paper.md) profiles, and [university-language requirement workflow](references/university-language-requirements.md). These are research inputs for later implementation; TestDaF coaching and C1/C2 assessment are not yet active capabilities of version 1.0.0.

Step 2 adds the [C1–C2 academic German construct](references/cefr-c1-c2-standard.md), reviewed on 2026-10-06. It supplements the preserved B2 research with official scale locations, compact level contrasts, original academic diagnostic tasks, evidence limits, and separate admission-target, TDN 5, and broader C2 priorities. It remains staged research for the later coaching workflows.

## Capabilities

The skill is designed to:

- route learning, practice, simulation, and assessment requests to the appropriate workflow;
- explain grammar, vocabulary, usage, pronunciation, and regional standard variation;
- map A1-A2 prerequisites, B1 automation, and B2 expansion while distinguishing recognition, controlled production, available production, and timed control;
- produce complete sense-specific noun and verb entries with morphology, valency, case/preposition, register/region, collocations, and original examples;
- correct sentences and writing with rule-based explanations and targeted follow-up practice;
- classify observable errors before testing knowledge, retrieval, timed-control, distribution, or transfer hypotheses;
- diagnose reading, listening, writing, speaking, grammar, vocabulary, and pronunciation separately;
- build evidence-responsive A1-to-B2 study plans with ordinal priorities, a reliable core and removable optional work, cumulative retrieval, feedback by mode, fresh transfer checks, weekly reassessment, and disruption recovery;
- teach task-specific reading and listening strategies with proposition-level evidence, explicit distractor rejection, and provider-accurate plays, preview, timing, response, and transfer rules;
- diagnose receptive errors through an evidence ladder that separates task rules, input access, language parsing, discourse/inference, option mapping, timed control, response recording, and novel transfer;
- evaluate unchanged writing through a fixed preserve/count/prompt-map/gate/criterion-evidence sequence against CEFR B2 or one verified provider rubric;
- keep the original score separate from a minimal correction, disclosed B2 upgrade, fresh model, targeted drills, and unseen transfer evidence;
- run interruption-safe examiner-style speaking simulations with one guarded state machine, unscored warm-ups, neutral examiner conduct, realistic non-dominating partner behaviour, explicit task transitions, immediate stop handling, verified pause checkpoints, and feedback only after the performance is locked;
- assess complete speaking performances with isolated ÖSD, Goethe, or telc grids while separating text-visible interaction/language evidence from audio-dependent pronunciation, prosody, intelligibility, and full-fluency evidence;
- preserve live speaking evidence as append-only source, transcript, amendment, and grounded-summary layers, with permanent exposure/assistance records and segment-specific voice/text limits;
- report readiness with E0-E4 evidence eligibility, criterion ranges, provider-specific gates, scoped decision labels, and separate confidence dimensions; and
- maintain releases through a repeatable gate that records changed and explicitly unchanged claims, retires superseded rules, validates repository invariants offline, reruns scoring and package checks, and requires independent behavioural forward tests.

Version 1.0.0 completes the planned capability envelope by integrating Work Packages 0-10: routing and version control; the CEFR B2 construct; isolated ÖSD, Goethe, and telc profiles with deterministic scoring; the A1-to-B2 language, lexical, and diagnostic system; receptive, writing, speaking, adaptive-planning, readiness, calibration, and interruption-safe live-interaction protocols; and repeatable quality assurance and maintenance. WP10 keeps dated live-source review, deterministic offline validation with mutation tests, provider-scoring tests, official skill-package validation, and independent behavioural forward tests as separate required gates; a pass in one stream cannot compensate for a failure or unresolved item in another.

## Limits and safeguards

- This is an educational coaching tool, not an official examination service. It cannot issue a certificate, official score, or guaranteed pass prediction.
- ÖSD, Goethe, and telc formats, timing, scoring, aids, and pass rules are not interchangeable.
- Mutable exam facts must be checked against current official provider material before high-stakes use.
- A transcript cannot support pronunciation, prosody, sound-based intelligibility, actual timing/pauses/overlap, a complete fluency rating, or a full provider speaking result; usable audio and all scored tasks are required.
- Live-session transcripts and summaries are derived layers: they never silently replace source audio, typed turns, earlier transcripts, speaker attribution, or a recorded gap.
- Pause/checkpoint recovery is a conservative coaching safeguard, not a claim that ÖSD, Goethe, or telc permits a real interrupted oral examination to resume; the selected provider's current administrative rules control.
- Generated assessment is provisional. Consequential productive ratings preserve unsupported ranges and call for genuinely independent qualified human review; one general-purpose automated rating is not an authorised provider result.
- Study hours, teaching-unit estimates, app streaks, flashcard scores, and calendar completion do not establish a personal B2 date or guaranteed result.
- The skill uses public sample material or original practice material. It does not reproduce confidential, leaked, or substantial copyrighted exam content.
- The active scope is general-language German through B2, including only the adult or youth variants named in the provider profiles. Specialist B2 products and C1 exam simulation/scoring are outside the current scope.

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
├── references/              Mode-specific guidance, source records, and version ledger
│   ├── scope-routing.md      Work Package 0 routing and input rules
│   ├── acceptance-prompts.md Behavioral routing and boundary checks
│   ├── source-policy.md      Source hierarchy, freshness, and claim labels
│   ├── version-ledger.md     Internal release and source-change record
│   ├── research-roadmap.md   Work packages, research rules, and definition of done
│   ├── cefr-b2-standard.md   Work Package 1 CEFR B2 construct
│   ├── exam-osd-zb2.md       Work Package 2 ÖSD ZB2 profile
│   ├── exam-goethe-b2.md     Work Package 2 Goethe-Zertifikat B2 profile
│   ├── exam-telc-b2.md       Work Package 2 telc Deutsch B2 profile
│   ├── language-system-map.md Work Package 3 prerequisite and B2 expansion map
│   ├── lexical-entry-contract.md Sense-specific noun, verb, valency, and collocation rules
│   ├── error-taxonomy.md      Observable error diagnosis and control-state testing
│   ├── reading-strategy-cards.md Work Package 4 task-specific reading procedures
│   ├── listening-strategy-cards.md Work Package 4 task-specific listening procedures
│   ├── receptive-diagnostics.md Shared receptive evidence ladder and diagnostic tree
│   ├── writing-provider-cards.md Work Package 5 isolated provider tasks, rubrics, gates, and sample limits
│   ├── writing-evaluation-protocol.md Evidence, scoring, correction, modelling, and transfer sequence
│   ├── speaking-provider-cards.md WP6/WP9 tasks, roles, grids, gates, samples, and interruption boundaries
│   ├── speaking-exam-protocol.md WP6/WP9 stateful simulation, recovery, evidence, assessment, and feedback
│   ├── adaptive-learning-plan.md Work Package 7 adaptive planning, retrieval, feedback, reassessment, and recovery
│   ├── learning-design-evidence.md Bounded research cards for allocation, spacing, feedback, repetition, and adherence
│   ├── readiness-decision-protocol.md Work Package 8 evidence classes, ranges, labels, confidence, and audit trail
│   ├── assessment-calibration-evidence.md Work Package 8 research cards, public benchmark limits, and bounded telc audit
│   └── release-evidence-1.0.0.md Frozen-candidate prompts, raw results, gate outputs, limits, and Git provenance
├── scripts/
│   ├── score_b2.py           Deterministic provider pass checks
│   └── validate_release.py   Offline metadata, routed-resource, ledger/freshness, provider-isolation, and acceptance checks
└── tests/
    ├── test_score_b2.py      Scoring boundary and input-validation tests
    └── test_validate_release.py Release-validator baseline and mutation/failure-mode tests
```

Additional focused references and deterministic scripts are added only when their work package provides a concrete need for them.

## Roadmap status

| Work package | Version | Status on 2026-08-26 | Outcome |
| --- | --- | --- | --- |
| WP0 — Scope, user cases, and version control | 0.1.0 | Complete | Mode routing, input requirements, defaults, safe fallbacks, provider separation, and version tracking |
| WP1 — Define the B2 construct | 0.2.0 | Complete | CEFR-aligned reception, production, interaction, mediation, strategies, competence, permitted imperfection, and B1/B2/upper-B2/C1 boundary guidance |
| WP2 — Map each exam provider | 0.3.0 | Complete | Isolated ÖSD, Goethe, and telc task/scoring profiles, source conflict records, and tested pass algorithms |
| WP3 — Build the A1-to-B2 German language map | 0.4.0 | Complete | Curriculum-labelled prerequisite/B2 expansion maps, sense-specific lexical entries, pluricentric safeguards, and error/control diagnosis |
| WP4 — Research reading and listening performance | 0.5.0 | Complete | Provider/task strategy cards, proposition-level answer rationales, distractor taxonomy, paper/digital procedure boundaries, and evidence-graded receptive diagnosis |
| WP5 — Research writing instruction and scoring | 0.6.0 | Complete | Unchanged-response evidence contract, transparent count/prompt map, isolated rubric/gate cards, criterion justification, correction/model separation, calibration limits, and novel transfer checks |
| WP6 — Research speaking, interaction, and pronunciation | 0.7.0 | Complete | Stateful live-exam and after-feedback protocol, examiner/partner controls, interaction attribution, intelligibility-focused phonology, audio/transcript boundaries, isolated provider grids/gates, and honest public-sample limits |
| WP7 — Research learning design | 0.8.0 | Complete | P0-P8 adaptive planning, ordinal risk/capacity decisions, four-function coverage audit, performance-responsive cumulative retrieval, feedback by mode, repeated-production transfer checks, short weekly reassessment, and adherence-aware recovery without hours-to-B2 promises |
| WP8 — Calibrate assessment and readiness | 0.9.0 | Complete | Artifact/simulation/forecast separation, E0-E4 eligibility, contamination controls, range/gate propagation, scoped decision labels, confidence caps, independent-rating provenance, five calibration streams, and a bounded procedurally blinded telc writing audit |
| WP9 — Design the live interaction experience | 0.10.0 | Complete | Guarded live states and roles, content/control separation, clear stop, checkpoint recovery, append-only transcript provenance, grounded summaries, mixed-modality limits, provider administrative boundaries, readiness handoff, and adversarial checks |
| WP10 — Quality assurance and maintenance | 1.0.0 | Complete | Repeatable live-source refresh, offline release validation with mutation tests, separate scoring/package gates, independent behavioural forward tests, release-stop rules, and a 92-day maximum review interval |

See [`references/research-roadmap.md`](references/research-roadmap.md) for research questions, acceptance criteria, and the full definition of done.

The frozen-candidate configuration, raw forward-test requests and results, gate outcomes, limitations, and publication provenance for this release are retained in [`references/release-evidence-1.0.0.md`](references/release-evidence-1.0.0.md).

## Source freshness

The bundled research is a dated snapshot, not a promise that external rules or usage remain unchanged. The repository snapshot date is **2026-08-26**. The CEFR construct is anchored in Council of Europe material; German grammar and valency route through IDS grammis, lexical/corpus evidence through DWDS, spelling through the 2024 official rules, receptive diagnostics through public provider models plus peer-reviewed diagnostic/strategy research, writing feedback through current public rubrics plus rater/corrective-feedback research, speaking through current task/rubric/examiner sources plus limited interaction and pronunciation research, live-interaction evidence through rechecked provider administration rules and bounded speech-recognition research, learning design through bounded L2 syntheses and primary studies on allocation, spacing, retrieval, feedback, repetition, self-regulation, and adherence, and readiness calibration through official CEFR linking guidance, rater/task research, automated writing/speaking research, and narrowly scoped provider benchmark assets. Population, task, delay, transfer, configuration, independence, and calibration limits remain explicit. Exact provider rules remain isolated in dated profiles and must still be checked against current official documents for consequential use.

The active official controlling sets for ÖSD, Goethe, and telc were reopened on 2026-08-26. No numeric, scoring, format, or procedural claim changed. One moved ÖSD retake-guidance URL was replaced with its current official URL while preserving the unchanged rule and its traceability. Unavailable non-controlling video endpoints did not receive fabricated fresh retrieval dates. The next completed review of active provider-mutable sources is due no later than 2026-11-26, or sooner after a relevant provider change.

Before stating current task counts, timing, point scales, word limits, permitted aids, pass thresholds, or retake rules:

1. check the official provider landing page and controlling documents when current web access is available;
2. compare the result with the selected bundled provider profile and record any changed claim in `references/version-ledger.md`; and
3. if live verification is unavailable, name the profile's snapshot date and limitation, and avoid an official-result claim.

Source or scoring changes must replace superseded active claims rather than leaving conflicting versions in force.

## Versioning and release policy

This project follows Semantic Versioning. The 0.x releases were the integration series, with each completed work package advancing the minor version. Version 1.0.0 declares the documented supported scope, mode routes, provider isolation, evidence and safety boundaries, required resource paths, and release gate to be the stable public contract. It does not make mutable exam rules timeless or convert provisional coaching and assessment into an official service.

- **MAJOR** (`X.0.0`) for incompatible changes to the stable public behaviour, routing contract, supported scope, evidence boundaries, or required resource structure;
- **MINOR** (`X.Y.0`) for backward-compatible material capabilities, new provider coverage, or substantial new workflows; and
- **PATCH** (`X.Y.Z`, changing only `Z`) for backward-compatible corrections, source refreshes, calculation fixes, and instruction clarifications.

[`VERSION`](VERSION) is the single source of truth and contains exactly one SemVer value. Every material enhancement must bump that value. In the same release change, maintainers must also update:

- the current-version line, roadmap status, and version history in this README;
- `references/version-ledger.md`, including the source snapshot and changed claims; and
- any release notes or Git tag that a maintainer chooses to publish.

The three required records—`VERSION`, README, and version ledger—must agree before a release is considered complete. If a Git tag is published, it must use `vX.Y.Z`, match the same version, and be created only after the acceptance checks pass.

## Version history

| Version | Date | State | Summary |
| --- | --- | --- | --- |
| 1.0.0 | 2026-08-26 | Complete | First stable contract; Work Packages 0-10 complete; repeatable source-review and release-stop workflow; active provider sets rechecked with no rule change and one moved ÖSD URL; offline release validator and mutation tests; separate scoring/package gates; independent behavioural forward tests; 92-day review gate |
| 0.10.0 | 2026-08-25 | Complete | Work Package 9: interruption-safe live speaking; guarded state transitions and roles; clear stop and checkpoint recovery; provider-specific interruption boundaries; append-only source/transcript/amendment/summary provenance; grounded summaries; mixed-modality and readiness limits; adversarial behavioural checks |
| 0.9.0 | 2026-08-24 | Complete | Work Package 8: evidence-bounded readiness decisions; E0-E4 eligibility and contamination controls; criterion-range and provider-gate propagation; scoped labels and confidence caps; independent-rating provenance; five calibration streams; procedurally blinded, non-sealed nine-response telc writing case audit; adversarial behavioural checks |
| 0.8.0 | 2026-08-24 | Complete | Work Package 7: adaptive P0-P8 planning; ordinal priority and capacity tiers; four-function coverage without a fixed ratio; cumulative performance-responsive retrieval; mode-specific feedback; repetition/transfer boundaries; weekly reassessment; adherence-aware recovery; hours-to-B2 safeguards; behavioural checks |
| 0.7.0 | 2026-08-23 | Complete | Work Package 6: stateful speaking simulation and assessment; examiner/partner role controls; interaction attribution; pronunciation, intelligibility, and audio-evidence safeguards; exact isolated ÖSD, Goethe, and telc grids/gates; public-video calibration boundaries; behavioural checks |
| 0.6.0 | 2026-08-22 | Complete | Work Package 5: fixed original-evidence writing sequence; exact isolated ÖSD, Goethe, and telc rubric/gate cards; criterion-specific score justification; correction/upgrade/model separation; public-sample calibration boundaries; targeted drills and novel transfer checks |
| 0.5.0 | 2026-08-22 | Complete | Work Package 4: reading and listening strategy cards for every documented provider task; evidence/distractor proof contract; paper/digital, play, preview, note, timing, and transfer controls; shared diagnostic tree and novel-transfer checks |
| 0.4.0 | 2026-08-19 | Complete | Work Package 3: A1-to-B2 prerequisite and expansion map; lexical/valency entry contract; error taxonomy; pluricentric German and current orthography safeguards; control-state acceptance checks |
| 0.3.0 | 2026-08-19 | Complete | Work Package 2: isolated ÖSD ZB2, Goethe-Zertifikat B2, and telc Deutsch B2 profiles; current source/conflict ledgers; deterministic pass algorithms; and boundary tests |
| 0.2.0 | 2026-08-19 | Complete | Work Package 1: source-located CEFR B2 construct, permitted imperfection, explicit B1/B2/upper-B2/C1 boundaries, and honest fallbacks for planned provider profiles |
| 0.1.0 | 2026-08-19 | Complete | Work Package 0: scope, request routing, input/default rules, safe fallbacks, provider separation, and version ledger |

## Disclaimer

This independent project is not affiliated with, endorsed by, or authorised by the Council of Europe, ÖSD, Goethe-Institut, or telc. Provider names are used only to identify public exam profiles. Always rely on the relevant provider's current official regulations for registration, permitted aids, scoring, results, and certification decisions.
