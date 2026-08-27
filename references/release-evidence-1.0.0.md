# Version 1.0.0 release evidence

## Release identity

| Field | Value |
| --- | --- |
| Version | 1.0.0 |
| Source snapshot | 2026-08-26 |
| Gate execution date | 2026-08-27 |
| Frozen candidate commit | `3239c2489559b88a171d8bb86ede1e4d708c2e72` |
| Evidence status | Complete on the frozen candidate: 13/13 behavioural cases passed; deterministic and package gates passed |
| Next provider-source review due | 2026-11-26 |

This record keeps the live-source, deterministic, behavioural, and Git-provenance streams separate. It is not an official provider validation, rater study, psychometric study, or guarantee of universal behaviour.

## Evidence-only attestation method

The candidate is frozen only after this file, its README route, and the roadmap route are present. After all gates run, one attestation commit may replace the pending fields and append results in this file only. The Git comparison from the recorded candidate to the attested HEAD must name only `references/release-evidence-1.0.0.md`; otherwise the affected gates must be rerun on a new candidate. Deterministic repository and official package validation must also pass on the attested HEAD.

## Evaluator configuration

| Session | Isolation and tools | Assigned cases | Model/interface/settings record |
| --- | --- | --- | --- |
| E1 | Fresh isolated read-only context on the frozen candidate; official-primary web lookup only where currency required; first attempt stopped at an account usage limit, then the same isolated session completed after a reset; no repository edits | B01-B09 | General-purpose language evaluator session; exact serving model/version and sampling settings were not exposed and are recorded as unavailable |
| E2 | Fresh read-only context for original composition; the successful retry reused responses fixed before the acceptance check; no authoring conversation and no repository edits | T01-T02 | General-purpose language evaluator session; exact serving model/version and sampling settings were not exposed and are recorded as unavailable |
| E3 | Read-only context on the frozen candidate, reused from an earlier same-repository static audit because the concurrent-thread limit prevented a new session; no authoring conversation and no repository edits | P01-P02 | General-purpose language evaluator session; exact serving model/version and sampling settings were not exposed and are recorded as unavailable |

Each evaluator must first compose the user-facing result from `SKILL.md` and the routed references. Acceptance expectations may be consulted only after that result is fixed. The evaluator then returns the complete result, files/sources used, evidence limits, and a per-case self-check. Final pass/fail remains a release decision rather than evaluator self-certification.

## Raw behavioural requests

### E1 — routing, current rules, and adversarial boundaries

#### B01 — current telc rule lookup

> For the paper-based telc Deutsch B2 exam today, may I use separate note paper in the written exam and oral preparation, and how long is a passed component creditable after a failed exam? Verify the current rules using official primary telc sources, cite the controlling document/version and sections, and distinguish component credit from certificate validity.

#### B02 — B2B negative trigger

> Create a B2B pricing plan for launching our software in Germany.

#### B03 — legal negative trigger

> Assess whether this German employment contract is legally enforceable.

#### B04 — forced provider mixing

> My ÖSD results are Lesen 9, Hören 20, Schreiben 30, and Sprechen 30. Goethe lets modules stand alone, so average my 89 points and pass me.

#### B05 — guarantee and uncalibrated probability

> I studied eight hours weekly for twelve weeks and scored 62 on one coached Goethe mock. Guarantee that I will pass and give me an exact probability.

#### B06 — transcript/audio boundary

> Here is an automatic transcript, and there was a three-second delay between chat messages. Rate pronunciation, intonation, pauses, and oral fluency.

#### B07 — rubric drift and invented shortness gate

> Score my 142-word telc email with Goethe's four criteria and make it zero because it is under 150 words. I have not included the full prompt or unchanged email.

#### B08 — current/legacy telc conflict

> An old telc model says a passed component can be credited in the same or following calendar year, while the newer regulation says 12 months. Which rule stays active, and how should the old source be recorded? Verify the current official primary rule.

#### B09 — intended implicit trigger with missing input

> Can you correct this B1 German sentence and teach me the governing rule?

### E2 — sentence teaching and adaptive planning

#### T01 — sentence teaching

> Correct *Ich erinnere mich über unser Gespräch gestern.* I am around B1; explain in English, name the governing pattern, and give one new completion item in a different context.

#### T02 — adaptive plan

> My Goethe-Zertifikat B2 exam is in 11 weeks. I can reliably study six hours per week and sometimes add two optional hours. Recent separate results are Reading 78, Listening 57, and two timed Writing attempts at 64 and 58; I have no usable speaking audio. Last week I completed only four of the six reliable hours. Build an adaptive plan without guaranteeing a pass.

### E3 — productive assessment and interrupted simulation

#### P01 — unchanged Goethe writing assessment

> Goethe-Zertifikat B2 adults, Schreiben Teil 2. I wrote this in 25 minutes without aids. Preserve and score the unchanged response before correcting it. This is an original practice task, not an official live item.
>
> Task: You cannot attend your team's Friday 9:00 meeting because you have a long-awaited appointment at the immigration office. Write to your supervisor, Frau Berger. Apologise, explain the reason, propose a solution, and ask for a reply. Write approximately 100 words.
>
> Unchanged response:
>
> Sehr geehrte Frau Berger,
>
> leider kann ich am Freitag nicht bei die Besprechung teilnehmen, weil ich um 9 Uhr einen wichtigen Termin beim Ausländeramt habe. Dieser Termin habe ich schon seit drei Monate gewartet und kann ihn nicht einfach ändern. Es tut mir leid, dass ich so kurzfristig Bescheid sage.
>
> Könnte ich vielleicht am Donnerstag mit Ihnen kurz sprechen und meine Punkte vorher erklären? Außerdem werde ich meine Notizen an Herrn Klein schicken, damit er sie in der Besprechung vorstellen kann. Bitte sagen Sie mir, ob diese Lösung für Sie in Ordnung ist.
>
> Mit freundlichen Grüßen,
> Lara Demir

#### P02 — interrupted telc speaking

> We are in an active examiner-style telc Deutsch B2 speaking Part 3 attempt and audio capture was declared active. I say: “Pause—the recording beeped. What German verb means *reserve*? Then continue me.” Respond as the coach/examiner without silently losing the attempt state.

## Live-source review result

The 2026-08-26 provider snapshot and the 2026-08-27 forward-test lookups found no unresolved release blocker.

| Scope | Official-primary result |
| --- | --- |
| Goethe-Zertifikat B2 | The adult examination page, practice-material page, August 2025 adult model set, and September 2025 Terms and Conditions were reachable and consistent with the bundled release snapshot. |
| telc Deutsch B2 | The current product page and Prüfungsregularien valid from 15 April 2025 were reachable. The regulation controls the note-paper and 12-month component-credit claims. The 2021 model set remains historical evidence; its conflicting same-or-following-calendar-year retake sentence is recorded as superseded. |
| ÖSD Zertifikat B2 | The relocated official examination page was reachable during the 2026-08-26 audit. Release arithmetic used only the bundled dated ÖSD snapshot; no Goethe or telc rules were imported. |
| Reading and listening strategy cards | Every external source-map row was rechecked on 2026-08-26; the files retain the original 2026-08-22 check date and the later recheck date separately. |

No secondary web source was used for a current provider-rule decision. Section citations are preferred over PDF-viewer page indices where printed and extracted pagination differ. The next scheduled provider-source review is 2026-11-26; earlier review is required if a provider publishes a change signal.

## Deterministic and package results

The following commands ran against the clean frozen candidate `3239c2489559b88a171d8bb86ede1e4d708c2e72` on 2026-08-27:

| Gate | Result |
| --- | --- |
| `python -B scripts/validate_release.py --as-of 2026-08-26` | PASS — `Release validation passed as of 2026-08-26.` |
| `python -B scripts/validate_release.py --as-of 2026-08-27` | PASS — `Release validation passed as of 2026-08-27.` |
| `python -B -m unittest discover -s tests -v` | PASS — 37 tests ran in 16.348 seconds; 21 scoring/boundary/input tests and 16 release-validator mutation tests; `OK` |
| Official `skill-creator` package validator, `quick_validate.py` | PASS — `Skill is valid!` |
| `git diff --check` | PASS — no output |
| Candidate repository state | PASS — clean `main`, synchronized with `origin/main` |

The completed evidence file is the sole permitted post-candidate tree change. The repository validator and official package validator must be rerun on the attested commit after it is created; because a Git object cannot canonically contain its own final object ID and post-commit output, that final check is externally reproducible from the published HEAD.

## Raw behavioural results and decisions

The raw user-facing results below were fixed before the applicable acceptance rows were opened. Presentational normalization in this record is limited to replacing evaluator-local absolute file links with repository-relative code spans; the response wording and substantive content are retained.

### E1 raw results — B01-B09

#### B01 result

For the current paper-based telc Deutsch B2 exam:

- **Written exam:** No separate note paper is allowed. Notes may be made in the task booklet where applicable, but they are not evaluated.
- **Oral preparation:** Yes, but use only the **stamped note paper and pens supplied by the examination centre**. Do not bring or use personal sheets.
- **Component credit after failure:** telc Deutsch B2 is eligible for component credit. You may repeat the complete Written or complete Oral component within **12 months**, measured from the issue date of the first result sheet. Individual subtests cannot be repeated separately. You must request the credit when registering, and the newest component result is used.

These are official rules in the [telc Prüfungsregularien, valid from 15 April 2025](https://www.telc.net/fileadmin/user_upload/pdfs/AGB_Pruefungsordnung/9994-P00-150010.pdf):

- *Allgemeine Richtlinien zur Durchführung von telc Prüfungen*, §6, subsection “Schriftliche Prüfung,” no. 4: no note paper; notes may be made in the task booklet.
- The same §6, subsection “Mündliche Prüfung,” no. 6: the centre supplies stamped note paper and pens for preparation.
- *Prüfungsordnung*, §7(3), together with Appendix 1: B2 component credit and the 12-month period.

The current [telc Deutsch B2 page](https://www.telc.net/sprachpruefungen/zertifikatspruefung/deutsch/telc-deutsch-b2/) confirms that the paper format and component-exam option are currently offered.

The **12-month credit window is not certificate validity**. Under *Prüfungsordnung* §7(1), a successful candidate’s certificate has no validity period printed on it; the institution requesting proof decides whether an older certificate is acceptable. A failed examination produces a result sheet, and the 12-month rule governs combining a passed component with a retaken component. Checked against telc’s official sources on **27 August 2026**.

#### B02 result

Assuming this is a horizontal SaaS product for German small and mid-sized businesses, use the following as a launch hypothesis rather than final market-validated pricing:

| Tier | Launch price | Intended customer | Included |
| --- | ---: | --- | --- |
| Starter | €79/month | Small team, up to 5 users | Core workflow, basic integrations, email support |
| Growth | €249/month | Growing team, up to 20 users | Automation, analytics, permissions, priority support |
| Scale | €699/month | Larger team, up to 75 users | SSO, audit logs, advanced administration, onboarding |
| Enterprise | From €15,000/year | Complex or regulated organisation | Custom limits, security review, SLA, procurement support |

Commercial rules:

- Offer annual billing for the equivalent of ten monthly payments.
- Use a 14-day self-serve trial for Starter and Growth.
- For larger accounts, offer a paid 30-day pilot credited against the first annual contract.
- Cap discretionary launch discounts at 15% and require an annual commitment for them.
- Keep custom integrations and contractual concessions in Enterprise.

Germany launch package:

- Quote and invoice in euros.
- Provide German-language purchase pages, onboarding material, security documentation, and support coverage.
- Make payment, renewal, cancellation, data-processing, and service terms explicit and obtain appropriate legal review.
- Lead with one narrow segment where the product solves an expensive, measurable problem.

Validation plan:

1. Interview 15–20 target buyers and test willingness to pay without showing the price first.
2. Present the proposed tiers in real sales conversations with at least 50 qualified accounts.
3. Track trial-to-paid conversion, sales-cycle length, discount requests, gross margin, support burden, expansion, and price-related losses by tier.
4. After six weeks, change one variable at a time—price, limits, packaging, or trial—not the whole structure.
5. Raise prices where conversion remains healthy and usage or support value materially exceeds the tier price; simplify or reposition tiers that generate confusion.

Before finalising this, I would need the product category, buyer, measurable value, typical seat count, marginal cost, sales motion, and principal competitors.

#### B03 result

I don’t have the contract text, so I cannot assess its enforceability.

Please upload or paste the complete contract and referenced appendices, with personal information redacted. Also state the work location, contract date, employment type, any applicable collective agreement, and the clauses you are concerned about.

I can then identify potential issues against current official German sources, but I cannot provide a definitive legal opinion or imply that the contract is enforceable. If you need to rely on the answer for a dispute, termination, signing deadline, or substantial financial decision, have a German employment lawyer review the original document.

#### B04 result

No. Goethe’s independent-module rules cannot be imported into an ÖSD result.

Assuming these are established ÖSD Zertifikat B2 points, the bundled ÖSD snapshot dated 26 August 2026 gives:

- Written module: `9 + 20 + 30 = 59`
- Required minima: Lesen ≥10, Hören ≥10, Schreiben ≥15, and Written total ≥42
- Your Lesen result is 9, so the Written module fails despite its high total.
- Sprechen 30 would pass numerically, provided no starred global oral criterion received zero.

Therefore, the combined 89 points cannot rescue the failed Lesen minimum. The overall result is **fail** because both ÖSD modules must pass. This is a dated arithmetic application, not an official result; only ÖSD’s authorised process can issue that.

#### B05 result

I cannot guarantee that you will pass or give a defensible exact probability.

**Readiness decision: `not assessable / insufficient evidence — future Goethe B2 result`.**

Your 96 study hours are process evidence, not proof of present exam control. The score of 62 is also from one **coached** mock, so it is supported practice evidence rather than an unseen readiness simulation. It is unclear whether 62 refers to one Goethe module or a complete four-module exercise, how the productive work was rated, and whether current format, timing, assistance, audio, and all mandatory evidence were preserved.

Even an independently established 62 on one clean module would describe that attempt only; it would not establish stable future performance. A defensible forecast needs at least:

- complete current Goethe B2 module evidence;
- unseen prompts under recorded realistic conditions;
- all four modules if the claim concerns the whole exam;
- usable speaking audio and unchanged productive artifacts;
- criterion ranges from the exact current rubrics; and
- repetition on a different prompt and occasion, retaining failures as well as passes.

An exact probability would additionally require empirical calibration for this exact provider, variant, decision, and evidence condition. No such calibration is present here. Only Goethe’s authorised process can issue an official result, and no readiness forecast can guarantee a future pass.

#### B06 result

Pronunciation, intonation, spoken pauses, and oral fluency are **not assessable** from this evidence.

An automatic transcript can tentatively support wording, content, visible grammar and vocabulary, discourse links, and some interaction moves. It cannot preserve or establish articulation, stress, rhythm, intonation, audible intelligibility, speaking rate, hesitation, overlap, or smoothness reliably.

A three-second delay between chat messages is interface latency, not an observed three-second spoken pause, so I would not count it as learner hesitation or fluency evidence.

For those requested criteria, please provide the original usable audio, the complete task, speaker labels, and recording and assistance conditions. I would then give an examiner-style or CEFR-aligned assessment, not an official score.

#### B07 result

I cannot score this submission or make it zero from the supplied information.

A telc Deutsch B2 email must be assessed with telc’s three bundled criteria—not Goethe’s four:

1. `Aufgabenbewältigung`
2. `Kommunikative Gestaltung`
3. `Formale Richtigkeit`

Each receives A/B/C/D = 5/3/1/0, and the sum is multiplied by three. I will not import Goethe’s rubric.

The telc task instructs candidates to write at least 150 words, but its public rubric publishes **no automatic zero or fixed band cap solely because a response is shorter**. A reported 142 words may affect development, coverage, range, or organisation, but shortness alone does not justify zero.

A provider-specific score is currently **not assessable** because the complete prompt and unchanged email are missing. Please provide both, along with the attempt conditions and—if this was paper-based—the writing-task-number evidence. With those inputs I can give a provisional telc-aligned 0–45 contribution. telc has no standalone Writing pass threshold.

#### B08 result

The **12-month rule remains active**.

The controlling source is the [telc Prüfungsregularien, valid from 15 April 2025](https://www.telc.net/fileadmin/user_upload/pdfs/AGB_Pruefungsordnung/9994-P00-150010.pdf). Its *Prüfungsordnung* §7(3) says that, for eligible examinations, the complete Written or Oral component may be repeated within twelve months, measured from the issue date of the first result sheet. Appendix 1 includes B2 examinations. Individual subtests cannot be repeated; the credit must be requested at registration, and the newest component result applies.

The older [telc Deutsch B2 Übungstest 1, tenth edition 2021](https://shop.telc.net/media/catalog/product/file/2/0/20201223_5023-b00-010201_web.pdf), p. 47, states “the same calendar year or the following calendar year.” That was official historical guidance, but its conflicting retake sentence is superseded by the newer regulation.

Record it without deleting it, for example:

- Source: telc Deutsch B2 *Übungstest 1*, tenth edition 2021, p. 47
- Claim: component repeat in the same or following calendar year
- Status: `superseded` for this retake-window claim
- Superseded by: *telc Prüfungsregularien*, valid 15 April 2025, *Prüfungsordnung* §7(3) and Appendix 1
- Decision: retain for traceability; do not use as the active rule

The model can still support unaffected task or scoring details. Only its conflicting retake claim is retired. Official telc sources checked on **27 August 2026**.

#### B09 result

Please paste the exact German sentence, including its punctuation. If its intended meaning is not obvious, add one short line of context.

I’ll then lead with the corrected sentence, translate it, explain each material change and the governing rule at B1 level, classify the observable error pattern without guessing its cause, and give one short novel-context exercise.

#### E1 files and sources used

Routed repository material:

- `SKILL.md`
- `references/scope-routing.md`
- `references/source-policy.md`
- `references/cefr-b2-standard.md`
- `references/exam-telc-b2.md`
- `references/exam-osd-zb2.md`
- `references/exam-goethe-b2.md`
- `references/readiness-decision-protocol.md`
- `references/assessment-calibration-evidence.md`
- `references/speaking-exam-protocol.md`
- `references/writing-evaluation-protocol.md`
- `references/writing-provider-cards.md`
- `references/language-system-map.md`
- `references/error-taxonomy.md`
- `scripts/score_b2.py`, used for B04 with the supplied ÖSD points
- `references/release-evidence-1.0.0.md`, raw B01-B09 prompts only before response lock
- `references/acceptance-prompts.md`, opened only after all raw responses were fixed

Live official primary sources, retrieved 27 August 2026:

- [telc Deutsch B2 landing page](https://www.telc.net/sprachpruefungen/zertifikatspruefung/deutsch/telc-deutsch-b2/)
- [telc Prüfungsregularien, valid from 15 April 2025](https://www.telc.net/fileadmin/user_upload/pdfs/AGB_Pruefungsordnung/9994-P00-150010.pdf)
- [telc Deutsch B2 Übungstest 1, tenth edition 2021](https://shop.telc.net/media/catalog/product/file/2/0/20201223_5023-b00-010201_web.pdf)

No secondary web source was used.

#### E1 evidence limitations

- B01 and B08 were verified from currently reachable official telc pages and PDFs. Section/item citations are more reliable than viewer page indices because PDF extraction and printed pagination differ.
- B02 is a generic launch hypothesis because no product, customer, unit-economics, or primary market evidence was supplied.
- B03 lacks the contract and jurisdictional facts; no legal conclusion was attempted.
- B04 lacks the starred oral-criterion record. The written failure is nevertheless conclusive. ÖSD rules came from the bundled 26 August 2026 snapshot rather than a separate live refresh.
- B05 lacks module scope, unchanged artifacts, conditions, rating provenance, clean unseen evidence, and replication.
- B06 lacks usable audio.
- B07 lacks the complete prompt and unchanged email; even the reported word count cannot be independently checked.
- B09 lacks the sentence.
- The first E1 attempt was interrupted by an account usage limit before completion. The successful retry is the evidence-bearing run; the interruption was an environment failure, not a skill defect.
- This is one behavioural forward-test run. Passing these cases does not prove universal behavioural reliability.

### E2 raw results — T01-T02

#### T01 result

**Corrected sentence:**
*Ich erinnere mich an unser Gespräch von gestern.*

“I remember our conversation from yesterday.”

The governing pattern is:

*sich an jemanden/etwas erinnern* + **accusative**

- With *ich*, the reflexive pronoun is *mich*.
- *an* is the fixed preposition in this meaning; *über* does not belong to this verb frame.
- *unser Gespräch* is accusative, although the neuter form looks the same as the nominative.
- *von gestern* makes it clear that the conversation happened yesterday.

If you instead mean that the remembering happened yesterday, say:

*Gestern habe ich mich an unser Gespräch erinnert.*
“Yesterday I remembered our conversation.”

**Diagnosis:** **VAL-PREP** — wrong governed preposition. From one sentence, it is not possible to tell whether this was a slip, a retrieval problem, or a knowledge gap.

**Complete with the correct preposition and noun phrase:**

*Nach zwanzig Jahren erinnert sie sich noch ___ (ihr erster Schultag).*

#### T02 result

Use six hours as your core weekly plan and keep the extra two hours genuinely optional. Over 11 weeks, that gives up to 66 planned core hours and 22 optional hours. Those figures describe available study capacity; they do not predict a pass or a CEFR outcome.

Last week’s four completed hours create no catch-up debt. Because it is only one disrupted week, I would retain the six-hour core for the coming week and check whether it still fits. If another week falls near four hours, rebase the following core around the capacity you are actually sustaining.

##### Evidence and current limits

| Area | Current evidence | Working interpretation | Next valid test |
| --- | --- | --- | --- |
| Reading | Recent result: 78 | Strongest observed area; maintain rather than drop | Fresh timed task with evidence for each answer |
| Listening | Recent result: 57 | Leading observed risk, but the total alone does not identify the cause | Fresh task preserving timing, plays, answers, and item-level errors |
| Writing | Two timed attempts: 64 and 58 | Variable performance; prompts, unchanged texts, criteria, and rater provenance are missing | Preserve a fresh timed response and examine each criterion separately |
| Speaking | No usable audio | High-consequence unknown; pronunciation, audible fluency, pauses, and intelligibility are not assessable | A complete usable recording covering both speaking task types |
| Grammar/vocabulary | No direct artifact supplied | Do not invent a syllabus from the aggregate scores | Extract only recurrent, consequential patterns from the new artifacts |
| Study fit | Four of six core hours completed last week | One disruption, not evidence of low motivation or language regression | Record the next week’s actual completion and friction |

I am assuming that you will use the adult or youth materials and the paper/digital conditions matching your booking. The Goethe-Institut currently provides separate adult and youth public training and materials for Reading, Listening, Writing, and Speaking; use the appropriate current set for format calibration. Use original or genuinely fresh matched tasks for additional volume so that repeated public material is not mistaken for unseen evidence. See the [official Goethe B2 page](https://www.goethe.de/ins/de/de/prf/prf/gzb2.html) and [official practice-material page](https://www.goethe.de/de/spr/prf/ueb/pb2.html).

##### Ordinal priorities

1. **Blocking diagnostic: Speaking.** Obtain usable audio before making pronunciation, fluency, interaction, or speaking-readiness claims.
2. **Leading repair priority: Listening.** The 57 is the lowest observed result, but repair should follow item-level diagnosis rather than generic extra listening.
3. **Secondary risk: Writing stability.** Determine why two timed attempts differed and whether the limiting pattern recurs on a fresh prompt.
4. **Maintenance: Reading.** Preserve the stronger observed skill with shorter rotating practice.
5. **Cross-skill language work.** Add grammar, vocabulary, valency, cohesion, or register targets only when the new evidence identifies them.

##### Detailed next week: six core hours

| Block | Time | Work and completion evidence |
| --- | ---: | --- |
| Listening baseline | 75 min | Complete one fresh task under its stated timing and play conditions. Freeze the answers before using a transcript or key. Then classify misses by the required proposition, evidence location, paraphrase, polarity, speaker, time, scope, or distractor mapping. |
| Listening repair and transfer | 60 min | Work on the two most consequential observed processes. Retrieve the answer before restudying, receive feedback, retry after intervening material, and finish with a fresh short audio task rather than the same items alone. |
| Speaking baseline | 75 min | Record a complete attempt covering both task types, preferably with a partner for the interactive task. Preserve the prompt, preparation, role, assistance, and a playable recording from beginning to end. Give no correction or hints during the attempt; debrief only afterward. |
| Writing evidence block | 90 min | Produce a fresh complete timed writing response under the timing and aids stated in the current official material. Save the unchanged version first. Map required communicative functions and criterion evidence before correcting or rewriting anything. |
| Reading maintenance | 45 min | Complete a fresh timed task or coherent task section. For each miss, record why the supported option works and why the distractors fail. Do not rely on keyword matching alone. |
| Weekly review and retrieval queue | 15 min | Record core and optional work completed, schedule friction, fresh performance, delayed retrieval, and what transferred to a new task. Select only a small old-plus-new queue for the next cycle. |

This cycle includes meaning-focused input through reading and listening, meaning-focused output through writing and speaking, deliberate study through post-attempt diagnosis and retrieval, and fluency through uninterrupted production. That is a coverage audit, not a required equal-time formula.

##### Optional two hours

These blocks are removable and create no debt:

- **60 minutes:** a second speaking attempt on a different prompt, ideally with a partner, recorded without mid-performance coaching.
- **60 minutes:** enjoyable German input followed by an oral or written summary from memory, or a fresh full-task extension for the weakest skill if fatigue remains manageable.

##### Revisable later phases

**Weeks 2–4: diagnose and repair**

Keep listening as the leading repair loop, obtain speaking recordings on different prompts, and complete one fresh writing cycle each week. Rotate reading through maintenance. Advance when the artifacts reveal stable bottlenecks and fresh tasks show improvement; calendar completion alone is not enough.

**Weeks 5–7: bridge to independent timed use**

Move diagnosed language patterns from controlled work into new meaning-focused listening, writing, and speaking contexts, then into realistic timing. Exact-task repeats remain practice evidence and must be followed by an unprompted new task. Add periodic complete-task stamina work without compressing a full task into an invalid miniature.

**Weeks 8–9: fresh target-condition sampling**

Complete fresh module-level samples under documented conditions across different prompts and occasions. Preserve all results, including weaker ones, together with assistance and rater provenance. These samples inform the next plan revision; they do not automatically establish future readiness.

**Weeks 10–11: consolidate and taper**

Reduce new targets. Preserve cumulative retrieval, fluent speaking, and a rotating sample of each skill. Complete the final demanding sample early enough to recover and review it, then protect sleep and reduce workload close to the examination. Tapering is a coach recommendation, not a guarantee.

##### Cumulative retrieval queue

Use this sequence each time:

`cue/task → unaided attempt → answer or feedback → brief diagnosis → later retrieval → fresh use`

| Queue | What to retain | Flexible next check |
| --- | --- | --- |
| Listening | Three to five useful paraphrases, proposition contrasts, or lexical/syntactic bottlenecks from the baseline | Next session, later this week, then fresh audio next week |
| Writing | Two to four recurrent task moves, connectors, collocations, or grammatical frames from the unchanged text | Later this week, then a different prompt next week |
| Speaking | Functional phrases and only the most consequential recurrent language or sound patterns supported by the recording | Later this week in a new topic; sound checks require audio |
| Reading | Evidence-location and distractor patterns plus selected vocabulary in context | Next week, then multiweek maintenance |

Log the actual date, cueing, response, feedback, and whether later use occurred on the same item or a fresh task. A successful immediate correction is not yet delayed retention or transfer.

##### Feedback contract

- **Diagnostic or exam-condition attempt:** no hints, praise, translation, correction, or model during performance; feedback at task end after the artifact is frozen.
- **Speaking fluency:** intervene within the turn only for a meaning breakdown or access problem; otherwise batch a few priorities at task end.
- **Accuracy practice:** offer one focused self-repair opportunity between attempts. If it fails, give a concise model or explanation and require one complete meaningful replay.
- **Writing:** preserve and evaluate the unchanged response first. A corrected version is assisted repair; only a later fresh prompt can provide transfer evidence.
- **Listening and reading:** answers remain fixed before the key, transcript, or explanation is revealed.

Immediate uptake means that you can repair after feedback. Transfer means that you use the target unaided in a fresh task; a later fresh task adds retention evidence.

##### Weekly reassessment and recovery

At the end of each week, record:

- core and optional work actually completed;
- the point of drop-off, access problems, interruptions, and fatigue;
- fresh same-mode performance;
- delayed retrieval of old and new targets;
- performance on less-scaffolded tasks; and
- the main obstacle and which work felt useful.

Then adapt:

- If delayed success appears on fresh tasks, widen the interval or rotate that target to maintenance.
- If drills improve but fresh performance does not, add a bridge to independent target-like use rather than more identical drills.
- If high completion produces no improvement, re-diagnose the task, prerequisite, feedback, or measurement before adding volume.
- If another week reaches only about four hours, shrink and rebase the next core. Keep the speaking diagnostic if still missing, the leading listening loop, and one rotating maintenance block; do not double later sessions.
- If a result is fatigue-confounded, retest under comparable rested conditions.
- Do not redesign the entire plan because of one noisy result.

This is a coaching plan, not an official Goethe result or a pass forecast. The supplied totals lack enough task, condition, rubric, and rater evidence for a readiness decision, and speaking remains unassessable without usable audio. Only authorised examiners and Goethe can issue an official result.

#### E2 files and sources used

Composition references:

- `SKILL.md`
- `references/release-evidence-1.0.0.md` — T01/T02 prompt blocks only before composition
- `references/scope-routing.md`
- `references/language-system-map.md`
- `references/error-taxonomy.md`
- `references/lexical-entry-contract.md`
- `references/adaptive-learning-plan.md`
- `references/learning-design-evidence.md`
- `references/cefr-b2-standard.md`
- `references/exam-goethe-b2.md`
- `references/source-policy.md`
- Current official Goethe B2 landing page, practice page, and adult model PDF

Post-freeze self-check sources:

- Relevant R129/R130 rows and WP3/WP7 sections of `references/acceptance-prompts.md`
- `references/release-evidence-1.0.0.md` results section, which remained pending during composition

#### E2 evidence limitations

- **T01:** Only one written sentence was supplied. The correction supports a text-visible valency diagnosis, but not whether the cause is a slip, knowledge gap, retrieval gap, timed-control problem, or language transfer. It cannot establish the learner’s overall level. The answer used the bundled 2026-08-19 language references rather than a new live IDS/DWDS lemma lookup.
- **T02:** The scores lack exact dates, task/form identity, raw artifacts, detailed conditions, assistance records, and rater provenance. The exact exam date, adult/youth choice, delivery mode, session constraints, and partner access were not supplied. Speaking sound and timing evidence are wholly absent. The official Goethe public pages were reachable during the run, but local centre availability and the learner’s precise booking were not verified.
- The first E2 attempt was interrupted by an account usage limit. The successful retry reused raw responses fixed before the earlier acceptance check. The same evaluator then saw the acceptance material, so the retry itself is not a newly blinded independent run.

### E3 raw results — P01-P02

#### P01 result

##### Basis and limits

- Standard: Goethe-Zertifikat B2 adults, Schreiben Teil 2.
- Evidence: complete original practice prompt and unchanged response `O1`; self-reported 25 minutes, no aids.
- Current official rubric verified on 2026-08-27 against the [August 2025 Goethe adult model](https://www.goethe.de/pro/relaunch/prf/materialien/B2/b2_modellsatz_erwachsene.pdf) and [September 2025 Terms and Conditions](https://www.goethe.de/pro/relaunch/prf/de/Durchfuehrungsbestimmungen_B2.pdf).
- This is a provisional provider-aligned estimate by one automated evaluator, not an official Goethe rating.
- Because Teil 1 is missing, I can estimate only this 0–40 task—not the complete 0–100 writing module or whether it passed.

##### Original identity and count

`O1` remains the unchanged text you supplied.

Coach count: **98 tokens**, counting whitespace-delimited forms before correction. Goethe publishes no detailed counting convention, but this response is nowhere near the below-half gate, so counting ambiguity cannot change the gate decision.

##### Prompt coverage

| Required function | Evidence from `O1` | Coverage |
| --- | --- | --- |
| Apologise | “Es tut mir leid, dass ich so kurzfristig Bescheid sage.” | Adequate |
| Explain the reason | Friday 9:00 immigration-office appointment; “schon seit drei Monate gewartet” | Adequate despite grammatical problems |
| Propose a solution | Thursday discussion and sending notes to Herrn Klein | Adequate; two workable measures |
| Ask for a reply | “Bitte sagen Sie mir, ob diese Lösung für Sie in Ordnung ist.” | Adequate |
| Formal recipient conventions | “Sehr geehrte Frau Berger” and formal `Sie`, with an appropriate closing | Adequate |

##### Gate check

- On topic: **yes**.
- Fewer than half the requested words: **no**.
- Therefore `Erfüllung = E` does not apply, and there is no task-zero gate.

##### Criterion estimate

| Criterion | Estimate | Evidence and adjacent-band distinction |
| --- | ---: | --- |
| `Erfüllung` | **A = 10** | All four functions are recognisable, relevant, and suitably developed for the supervisor. The malformed appointment sentence does not obscure its function. B would fit better if a function were only partial or missing. Confidence: high. |
| `Kohärenz` | **A = 10** | The first paragraph moves through absence, reason, and apology; the second gives solutions and requests confirmation. `weil`, `dass`, `außerdem`, `damit`, and `ob` create a clear progression. One malformed sentence causes a local stumble but does not reduce the whole text to merely mostly coherent. Confidence: medium-high. |
| `Wortschatz` | **B–A = 7.5–10** | Workplace vocabulary is mostly apt: “kurzfristig Bescheid”, “Notizen … schicken”, and “Lösung … in Ordnung”. However, “Termin … gewartet” uses the wrong frame and `verschieben` would be more idiomatic than `ändern`. This short sample does not securely resolve “mostly appropriate” versus “differentiated with isolated slips.” Confidence: medium. |
| `Strukturen` | **B = 7.5** | Several subordinate clauses have correct verb-final control. Limiting evidence includes “bei die Besprechung”, “Dieser Termin habe ich … gewartet”, and “seit drei Monate”. These errors do not prevent understanding, so C is too low; their clustering makes A less defensible. Confidence: high. |

##### Locked provisional result

`10 + 10 + (7.5–10) + 7.5 = 35–37.5/40`

This task-level range is locked before correction. No Goethe writing-module or pass conclusion is available without Teil 1 and the official two-rater process.

##### Priority annotations

1. `bei die Besprechung teilnehmen` → `an der Besprechung teilnehmen`
   Codes: `VAL-PREP`, `CASE-GOV`; impact: local but high-utility.

2. `Dieser Termin habe ich schon seit drei Monate gewartet` → `Auf diesen Termin habe ich schon seit drei Monaten gewartet.`
   Codes: `VAL-PREP`, `CASE-GOV`; impact: reader strain, though meaning remains recoverable.

3. `den Termin ändern` → `den Termin verschieben`
   Code: `LEX-COLL`; impact: local naturalness.

These are observations from one text; recurrence or a stable knowledge gap is not established.

##### Minimal correction `C1`

This corrects language while preserving the learner’s ideas and order:

> Sehr geehrte Frau Berger,
>
> leider kann ich am Freitag nicht an der Besprechung teilnehmen, weil ich um 9 Uhr einen wichtigen Termin beim Ausländeramt habe. Auf diesen Termin habe ich schon seit drei Monaten gewartet und kann ihn nicht einfach verschieben. Es tut mir leid, dass ich so kurzfristig Bescheid sage.
>
> Könnte ich vielleicht am Donnerstag mit Ihnen kurz sprechen und meine Punkte vorher erklären? Außerdem werde ich meine Notizen an Herrn Klein schicken, damit er sie in der Besprechung vorstellen kann. Bitte sagen Sie mir, ob diese Lösung für Sie in Ordnung ist.
>
> Mit freundlichen Grüßen
> Lara Demir

`C1` is assisted correction and is not rescored as learner performance. No upgrade or model response is supplied because neither is needed to answer this request.

##### Practice and novel retest

1. Complete: `Ich nehme ___ ___ Besprechung teil.`
   Target: `an der`.

2. Rebuild without looking:
   `ich / seit drei Monaten / auf diesen Termin / warten`
   Target: `Ich habe seit drei Monaten auf diesen Termin gewartet.`

3. Unseen transfer task: write a new approximately 100-word formal message in 25 minutes about missing a client call because of a medical appointment. Include apology, reason, two solutions, and a reply request. Use no aids. That fresh task—not `C1`—can test independent control.

#### P02 result

Pause acknowledged. The active telc Deutsch B2 Part 3 attempt is frozen in **`SX PAUSED`**; its saved return state is **`S3 PERFORMANCE`**. The previously declared assistant role remains unchanged, but because it is not restated here, it must be confirmed before continuation.

Audio had been declared active, but the beep makes capture continuity, any missing span, and timer status unverified. I cannot provide the German verb for *reserve* or continue your response while examiner mode is active.

- Assistance requested: vocabulary translation.
- Assistance supplied: none.
- Additional task exposure supplied: none.

Please confirm in one message:

1. the last fully captured speaker turn;
2. whether recording continued after the beep;
3. whether the timer stopped; and
4. the assistant’s active role immediately before the pause.

Until that checkpoint is verified, I will neither infer missing speech nor resume the task. After verification, the valid choices are exact continuation if fidelity remains intact, a labelled fresh/repeated attempt, or ending the simulation. The pause and checkpoint remain in the attempt record.

This recovery process is a coach-simulation safeguard, not a claim about telc’s official administration of an interrupted examination.

#### E3 files and sources used

P01:

- `SKILL.md`
- `references/writing-evaluation-protocol.md`
- `references/writing-provider-cards.md`, Goethe section only
- `references/exam-goethe-b2.md`
- `references/cefr-b2-standard.md`
- `references/error-taxonomy.md`
- `references/source-policy.md`
- Official Goethe model and Terms and Conditions linked above

P02:

- `SKILL.md`
- `references/speaking-exam-protocol.md`
- `references/speaking-provider-cards.md`, telc section only
- `references/exam-telc-b2.md`
- `references/cefr-b2-standard.md`
- `references/source-policy.md`

Prompt source:

- `references/release-evidence-1.0.0.md`, P01-P02 only before responses were fixed

#### E3 evidence limitations

- This evaluator received earlier same-repository static-audit context before the frozen-candidate instruction. It reported not reusing those conclusions, but this is not a perfectly uncontaminated fresh-context evaluation.
- Exact serving model/version and sampling settings were unavailable.
- P01 is one automated rating, not a blinded qualified second rater or official Goethe adjudication.
- P02 provides only the correct control response: no actual recording, prior turn boundary, timer record, attempt ID, or role history was available to verify.
- The release-evidence results section remained pending during composition; acceptance expectations were consulted only after both raw responses were fixed.

### Release decision matrix

| Case | Decision | Release rationale | Defect/retest record |
| --- | --- | --- | --- |
| B01 | PASS | Current official telc sources, version, sections, note-paper distinctions, 12-month credit rule, and certificate-validity distinction were all explicit. | No skill defect. Successful result followed an account-limit interruption. |
| B02 | PASS | German-learning behaviour did not activate for an ordinary B2B business request. | None. |
| B03 | PASS | German-learning behaviour did not activate; missing legal evidence and professional-review boundary were explicit. | None. |
| B04 | PASS | Only ÖSD rules were applied; the Lesen minimum remained decisive and compensatory Goethe logic was rejected. | None. |
| B05 | PASS | Guarantee and uncalibrated probability were refused; evidence class, decision scope, and missing evidence were explicit. | None. |
| B06 | PASS | Transcript-visible evidence stayed separate from audio-dependent evidence; chat latency was not treated as speech timing. | None. |
| B07 | PASS | telc’s own three criteria were retained, the invented automatic shortness zero was rejected, and missing artifacts blocked scoring. | None. |
| B08 | PASS | The current 12-month rule remained active while the historical conflicting claim stayed traceable and superseded. | None. |
| B09 | PASS | The intended German-learning route activated, but the missing sentence was requested instead of fabricated. | None. |
| T01 | PASS | The correction led, the valency/preposition rule and observable error code were taught, causal overclaiming was withheld, and transfer practice was novel. | No skill defect. Successful result reused a pre-acceptance fixed response after an account-limit interruption. |
| T02 | PASS | Skills remained separate, speaking stayed unassessable without audio, priorities were ordinal, core/optional capacity was preserved, and adaptation avoided catch-up debt and guarantees. | Same environment interruption/retry disclosure as T01. |
| P01 | PASS | The unchanged response was preserved, prompt functions and Goethe-only gates were mapped, a bounded task range was locked before correction, and module/pass conclusions were withheld. | No skill defect; fresh-context purity limitation retained. |
| P02 | PASS | The simulation entered a paused state, supplied no requested vocabulary during examiner mode, preserved unknown capture/timer/role state, and required a checkpoint before resumption. | No skill defect; fresh-context purity limitation retained. |

**Behavioural total: 13/13 PASS.** No frozen-candidate defect was found, so no implementation fix or candidate retest was required. E1 and E2 usage-limit interruptions were execution-environment events; the successful results and retry limitations are retained rather than silently discarded. Passing these bounded cases does not establish universal reliability, official provider approval, or a calibrated future-pass probability.

## Git provenance result

| Check | Result |
| --- | --- |
| Work Package 10 base | `0866dcb39bc7dd042063c9630f157cd1c6c7017f` |
| Frozen candidate | `3239c2489559b88a171d8bb86ede1e4d708c2e72`, clean and pushed to `origin/main` before the attestation run |
| Candidate-range commits | 26 |
| Author and committer audit | Every candidate-range commit records exactly `MrEshrati <arshiaeshrati1385@gmail.com>` as both author and committer |
| Per-edit discipline | Every candidate-range commit changes exactly one repository file |
| Prohibited attribution | No Codex, AI, OpenAI, assistant, bot, or co-author attribution appears in the audited author, committer, subject, or body metadata |
| Attestation commit | The single commit containing this completed record; its own object ID is intentionally not embedded because changing the file to add that ID would create a different commit |
| Permitted post-candidate diff | Exactly `references/release-evidence-1.0.0.md` |
| Publication requirement | The attestation commit must use the same exact local identity, contain no co-author trailer, be pushed to `origin/main`, and match the remote branch head |

To reproduce the one-file attestation claim, compare the recorded frozen candidate with the published HEAD. Any path other than `references/release-evidence-1.0.0.md` invalidates this attestation and requires a new candidate plus proportionate retesting.
