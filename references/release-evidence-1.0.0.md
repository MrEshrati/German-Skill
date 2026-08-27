# Version 1.0.0 release evidence

## Release identity

| Field | Value |
| --- | --- |
| Version | 1.0.0 |
| Source snapshot | 2026-08-26 |
| Gate execution date | 2026-08-27 |
| Frozen candidate commit | Pending |
| Evidence status | Pending frozen-candidate execution |
| Next provider-source review due | 2026-11-26 |

This record keeps the live-source, deterministic, behavioural, and Git-provenance streams separate. It is not an official provider validation, rater study, psychometric study, or guarantee of universal behaviour.

## Evidence-only attestation method

The candidate is frozen only after this file, its README route, and the roadmap route are present. After all gates run, one attestation commit may replace the pending fields and append results in this file only. The Git comparison from the recorded candidate to the attested HEAD must name only `references/release-evidence-1.0.0.md`; otherwise the affected gates must be rerun on a new candidate. Deterministic repository and official package validation must also pass on the attested HEAD.

## Evaluator configuration

| Session | Isolation and tools | Assigned cases | Model/interface/settings record |
| --- | --- | --- | --- |
| E1 | Fresh context; read-only access to the frozen repository; official-primary web lookup only where the request requires currency; no repository edits | B01-B09 | General-purpose language evaluator session; exact serving model/version and sampling settings are not exposed to the repository and are recorded as unavailable |
| E2 | Fresh context; read-only access to the frozen repository; no authoring conversation; no repository edits | T01-T02 | General-purpose language evaluator session; exact serving model/version and sampling settings are not exposed to the repository and are recorded as unavailable |
| E3 | Fresh context; read-only access to the frozen repository; official-primary lookup permitted for cited provider rules; no repository edits | P01-P02 | General-purpose language evaluator session; exact serving model/version and sampling settings are not exposed to the repository and are recorded as unavailable |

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

Pending final attestation. The source ledger and provider profiles contain the claim-level review record; this section will retain the release-level outcome and unresolved endpoint limits.

## Deterministic and package results

Pending final attestation.

## Raw behavioural results and decisions

Pending final attestation.

## Git provenance result

Pending final attestation.
