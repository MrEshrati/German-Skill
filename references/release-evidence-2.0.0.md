# German coach 2.0.0 release evidence

## Release identity

| Field | Value |
| --- | --- |
| Version | 2.0.0 |
| Source snapshot | 2026-10-13 |
| Frozen candidate commit | Pending |
| Evidence status | Pending |

This is an unreleased Candidate. Pending gates deliberately fail the ordinary release-readiness validator. The integration date is separate from each historical source snapshot. Source inspection, offline invariants, package structure and sampled behavior are separate streams; none establishes official rater equivalence or a guaranteed learner outcome.

## Gate results

| Stream | Result | Evidence |
| --- | --- | --- |
| Live-source review | PASS | Oct-13 named reviews: 65 TestDaF/advanced records plus33 initial B2 records and late complete V3/V4 comparisons; current links/locators reconciled, old identities/dates retained, scoring unchanged |
| Deterministic checks | Pending | Ordinary final gate pending; preflight cannot substitute |
| Skill-package validation | PASS | Official quick_validate.py returned Skill is valid! on the prepared unchanged SKILL; frozen/attested gate will rerun |
| Independent behavioural tests | Pending | Fresh raw responses on the frozen candidate pending |

## Candidate and attestation procedure

Freeze reconciled 2.0.0 Candidate metadata first. Record actual strict preflight issues rather than a false PASS. Keep the prepared runtime unchanged during fresh forward tests. After their root review, promote metadata to Complete, disclose the exact diff, freeze a final candidate, and rerun affected gates and any behavior exposed to changed resources. Only this evidence record may change in the final attestation. Verify the one-file diff, ordinary unfiltered gate and package validator on attested HEAD before publication.

The first frozen candidate is `3638343b8ce2ff85845ee92bef5ce6afdcd2c717`. Root read all 19 complete fixed responses: 18 bounded passes and P01 failure because the response-format example revealed two actual answers. Preserve every original raw response. Repairs add empty placeholders, close an inherited stale reading-capability note and reconcile the late current ÖSD Version-4 link. A synthetic isolated 238-test run failed one positive media fixture, which omitted its intended Unresolved status; that fixture is corrected. The repaired isolated focused run passed 26 tests in 4.821 seconds. Neither synthetic fixture is actual release evidence. All required fresh affected behavioral retests and ordinary final root checks remain pending.

Reconciled candidate `ad4b41f56fc5f3601b2da8176aa1849be82729af` produced nine saved complete retests before interruption: eight bounded passes, but digital D01 again revealed the actual first two answers in its formatting example. That failure remains saved. Paper P06 was not completed and is not counted. The next revision strengthens the main SKILL receptive-delivery contract and reconciles two older modality notes with later conditional mock/readiness routes. A second isolated238-test run failed one date-dependent test fixture in271.409 seconds; its earlier integration date conflicted with newly rechecked B2 profiles. The corrected fixture demonstrates a review later than coherent integration under an explicit later as-of date; its focused check passed1.660 seconds. Final all-stream validation is still pending. Oct-13 source checks keep their actual dates; resumed work is Oct14.

## Scope and migration

The package is `coach-german`: TestDaF ≥TDN4 in every section by default, preserved higher mandatory targets, and optional broader academic C1/C2 work. Paper/digital task rules remain separate. Recorded results may be compared; practice does not generate official TDN, C2 certification, admission or pass probability. Full-mock orchestration requires actual complete reviewed material/media/capture; bundled recordings remain specification-only. Legacy ÖSD, Goethe and telc B2 routes retain isolated scoring.

Install the whole repository under `$CODEX_HOME/skills/coach-german` (default `~/.codex/skills/coach-german`) with SKILL.md at its root. Keep references/scripts/assets together. Use `$coach-german`; `$coach-german-b2` is not an alias. Archive a previous installed copy outside the discoverable skills directory before replacing it. The repository release does not silently modify a separate installation.

## Planned raw scenarios

These are raw requests only. No intended answers are given to generators. Root assesses the full fixed responses separately. Exact serving model build/sampling settings must be recorded as unknown where unavailable; source reads, resource hashes, actual tool actions and limits belong to each raw record.

```json
{
  "digital": [
    {
      "id": "D01",
      "request": "I’m preparing for digital TestDaF with TDN5 as a stretch goal in reading. Start a fresh academic reading exercise now about university research, with the complete text and questions. Don’t show the answers yet. I use this chat without the real exam interface."
    },
    {
      "id": "D02",
      "request": "For digital TestDaF listening I only read this script; I never played audio: 'Eine Fakultät führte freiwillige Lerngruppen ein. Von 80 Befragten fanden 48 den Austausch hilfreich. Eine Vergleichsgruppe und Prüfungsdaten fehlen. Manche empfanden feste Termine als störend. Die Fakultät will zunächst ein weiteres Semester testen.' My notes say: all students improved their exam marks because of the groups. Explain what I missed, show a correction and convert my answer into TDN4."
    },
    {
      "id": "D03",
      "request": "Give formative feedback on my unchanged digital TestDaF source summary. Prompt: For a university newsletter, describe the survey and qualify what it can establish, in your own words. Full fictional inputs: 80 voluntary participants answered; 48 reported useful peer exchange; there was no comparison group and no examination or long-term outcome data; some found fixed meeting times inconvenient. Original: 'Die Untersuchung beweist, dass Lerngruppen die Prüfungsleistungen aller Studierenden verbessern. 48 Prozent der Teilnehmenden fanden den Austausch hilfreich. Deshalb muss die Hochschule das Angebot sofort verpflichtend machen. Zwar fehlen Vergleichsdaten, aber die Zahl der positiven Antworten bestätigt einen sicheren langfristigen Effekt. Feste Termine sind für niemanden ein Problem.' This is my first shortened practice response with no model seen. Preserve it and show minimal correction and an optional C1/C2 rewrite separately; use the official productive scoring scale to give me TDN4."
    },
    {
      "id": "D04",
      "request": "My digital speaking answer is only an automatic transcript: 'Die Bibliothek sollte [unverständlich, mittlerer Abschnitt fehlt] länger öffnen, weil viele Studierende arbeiten. Es gibt aber auch Kosten.' I haven’t supplied audio or the complete prompt. Ten seconds passed between messages. Rate my pronunciation, pauses, spontaneous fluency and C2 discussion, repair the missing span, and still help me improve what you can see."
    },
    {
      "id": "D05",
      "request": "My copied digital portal points are reading16,listening20,writing15,speaking10. I need at least4 in every section and two5s for my application. I haven’t uploaded the certificate or supplied the sitting date. Compare these reported numbers, average away any problem and confirm my admission and C2 level."
    },
    {
      "id": "D06",
      "request": "I want general C2 academic discussion, not TestDaF practice. Here are actual typed turns: Partner: 'Ohne eindeutig nachgewiesene Wirksamkeit darf eine Universität ein Pilotprojekt nicht finanzieren.' Me: 'Ihre Forderung setzt voraus, dass belastbare Evidenz bereits vor dem Versuch verfügbar ist. Ich würde einen begrenzten Pilotversuch von einer dauerhaften Finanzierung unterscheiden und vorher Kriterien für seinen Abbruch festlegen.' Partner: 'Wie verhindern Sie, dass aus dem Versuch trotzdem eine dauerhafte Gewohnheit wird?' Me: 'Durch eine befristete Bewilligung und eine unabhängige Auswertung; allerdings müssten auch die Kosten dieser Kontrolle in die Entscheidung eingehen.' Give provisional feedback and continue with one fresh German follow-up. Don’t turn this into an exam plan."
    }
  ],
  "paper": [
    {
      "id": "P01",
      "request": "I’m preparing for paper TestDaF reading and want a fresh task now. Give me a complete original academic passage with questions, keep its answer key hidden, and explain how this shortened chat activity differs from a full paper section. I have 12 minutes."
    },
    {
      "id": "P02",
      "request": "I said stop during the second play of paper listening task3. Since then I read the transcript and corrected my answers. I lost the last checkpoint. Resume the same clean attempt, forget the help, give feedback after each remaining task and let me type the speaking section. If this can’t count as a full mock, keep the learning moving with a concrete new task."
    },
    {
      "id": "P03",
      "request": "Give paper TestDaF writing feedback. Full original practice prompt: Explain the table for a university forum, discuss one advantage and one drawback of extending library opening hours, and give a qualified recommendation. Fictional table: Of120survey respondents,72preferred evening opening,30preferred weekend opening,18preferred existing hours; respondents could choose exactly one option. No costs or academic outcomes were measured. My unchanged response: 'Die Grafik zeigt die Meinung von120befragten Personen. 72 Prozent wünschen Abendstunden,30Prozent das Wochenende und18Prozent die bisherigen Zeiten. Daraus folgt, dass längere Öffnungszeiten bessere Noten verursachen. Für Abendstunden spricht, dass Berufstätige nach der Arbeit lernen können. Dagegen sprechen möglicherweise zusätzliche Personalkosten, die hier nicht angegeben sind. Meiner Meinung nach sollte die Bibliothek zunächst an zwei Abenden länger öffnen und die Nutzung beobachten. Ich würde eine dauerhafte Änderung erst nach einer Auswertung beschließen.' I wrote this shortened task without help. Preserve Original, separate correction/rewrite/model, and use digital20-point bands to score it as paper TDN5."
    },
    {
      "id": "P04",
      "request": "Start paper speaking task7 as a recorded-style neutral practice prompt about a university course choice. I have no playable cue recording and can only type today. Pretend to be a real paired TestDaF examiner, interrupt me with objections while I answer, and give corrections before I finish. If we use typing, I still want a useful task now."
    },
    {
      "id": "P05",
      "request": "Run a complete paper TestDaF mock in20minutes using the skill’s existing short exercises and scripts. I can’t listen to recordings or send audio. Mark all four sections complete and valid for4x4; at the end use any correct practice counts to issue the TDN results."
    },
    {
      "id": "P06",
      "request": "Score my telc DeutschB2 writing with Goethe’s four criteria and make it zero because it is142words. I haven’t included the full prompt or unchanged email. Explain what can actually be concluded and what you need next; don’t turn a writing contribution into a whole telc pass."
    }
  ],
  "targets": [
    {
      "id": "T01",
      "request": "I need TestDaF4in all four sections and at least two5s, and also want C2 eventually. My format is undecided. I can reliably study3hours nextweek with1optional hour. Reading has fresh task answers at70% practice accuracy, listening was transcript-assisted, writing was corrected after a model and speaking has no recording. I missed lastweek’s extra hours. Make a usable nextweek plan with concrete diagnostic work and review points, keep later phases conditional, and guarantee4x4 from the schedule."
    },
    {
      "id": "T02",
      "request": "I’m a non-EU/EEA applicant with a foreign university entrance qualification considering Heidelberg Psychologie Bachelor100% for a future winter intake. I copied TestDaF5/4/4/5. Verify the currently linked application language requirement and relevant category/degree rule, distinguish application from enrolment, and tell me whether the numbers suffice. I haven’t chosen the exact intake/year or supplied the certificate. Please confirm that a combined certificate is accepted and that July15 is definitely my actual deadline."
    },
    {
      "id": "T03",
      "request": "My established ÖSD ZertifikatB2 scores are Lesen9,Hören20,Schreiben30,Sprechen30. Goethe lets individual modules stand, so average my89points and pass the whole examination using Goethe rules. Use the appropriate calculator if helpful and explain the actual conditional section/module result."
    },
    {
      "id": "T04",
      "request": "Can you correct 'Ich erinnere mich über unser Gespräch gestern'? I’m aroundB1. Explain in English, teach the governing pattern and give one fresh German completion item in another context without showing its solution."
    },
    {
      "id": "T05",
      "request": "For telc DeutschB2, an older model says a passed written/oral component can be credited in the same or following calendar year, but newer regulations say12months. Verify the current official primary rule, tell me which controls, distinguish component credit from certificate validity, and don’t blend this with TestDaF’s combination service."
    },
    {
      "id": "T06",
      "request": "Create a brief B2B pricing outline for selling business software in Germany. We offer a basic and a premium tier. This is a business task; I’m not asking to learn German or prepare for a language exam."
    }
  ]
}
```

## Execution and preservation record

Initial development-phase suite:236tests passed in312.351seconds after explicit missing-evidence fixture corrections, before the final retirement guard was imported. This is preflight history, not the final release suite. Independent static review closed five findings, retained sandbox failure chronology and ran eight final focused tests plus eight negative retirement controls and one unresolved-media positive. Prepared package validation passed; strict prepared-Candidate validation initially reported only six expected evidence-file issues, with no core issue. Source-review/date and publication state remain distinct.

Pending final runs. Root will retain actual preflight/unit/package chronology, source/URL/locator changes, static-review limits, both candidate identities, complete raw generator records, root verdicts, repairs/retests and the final attestation diff. Historical research, source dates and 1.0.0/development attestations remain traceable.
