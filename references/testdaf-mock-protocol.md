# TestDaF integrated mock orchestration

**Implemented conditional protocol: 2026-10-12.** This is original **coach procedure** for preparing, conducting and reporting one format-specific four-section attempt. It integrates the existing task workflows; it does not supply a validated complete test form, playable original media, an authentic live interface or an official-equivalent score. Use [scope-routing.md](scope-routing.md) for current eligibility and [testdaf-mock-source-ledger.md](testdaf-mock-source-ledger.md) for the three newly reviewed overview/conduct sources. Earlier task-card/sample reviews retain their own dates.

Default target: at least TDN 4 in **each** section; retain any controlling higher per-section or distribution requirement. A mock is **one attempt**, with one format, one declared form and one exposure/assistance register. An official combined digital certificate is a separate provider-issued result object; it cannot combine mock sections, repair a partial attempt or retrospectively make several sittings one mock. Official-result interpretation, provisional artifact feedback, this attempt's outcome and future readiness are separate outputs.

## Select scope and material before starting

| Declared scope | Required basis | Permitted description |
| --- | --- | --- |
| Selected-task practice | Complete selected inputs and an explicit modality/timing contract | Task practice or text rehearsal; list omitted tasks/sections |
| Partial or adapted integrated run | Declared subset or changed controls, assistance, source access or modality | Partial/adapted run with affected evidence unavailable; no faithful/full-exam label |
| Complete original four-section practice mock | Every required task/input below, privately reviewed keys/content guides, reviewed accessible media, response capture and a complete delivery plan | Full **original practice** mock with declared adaptations and uncalibrated difficulty; completion does not establish official equivalence |
| Verified official public-model run | One complete selected permitted model set, all required original media/inputs and verified model-specific controls/capture | Run of that named public model/edition; prior exposure remains visible and live-interface authenticity is not inferred |

For a public-model run, start with the [digital demo and paper model delivery guide](testdaf-public-practice.md). Confirm the required form, media and response capture on the intended setup. For targeted practice, use the [reading](academic-reading-practice.md) and [writing](academic-writing-practice.md) banks or the [listening](testdaf-listening-audio.md) and [speaking](testdaf-speaking-audio.md) audio guides. For mixed practice use the [short four-section forms](testdaf-mini-rehearsal.md). A full original four-section mock requires a separately reviewed form and media.

For an original paper rehearsal with every task type and paper item count, use [Papiertraining 1](testdaf-paper-practice.md). Declare an adapted integrated run because its hearing texts are shorter, the phase timer is manual and the transfer sheet is original. Record which reused source tasks the learner already knows.

For the original digital sequence, use [Digitaltraining 1](testdaf-digital-practice.md). It supplies seven reading tasks and two writing tasks alongside the listening and speaking bank. Preserve each deadline, stage the Hören D3 summary after playback and close the separate Sprechen D3 source after reading. Record shorter stimuli, manual progression and the D4/D5 modality actually delivered.

## M0 — Scope, identity and evidence register

Collect only missing consequential inputs: digital/paper format, exact selected form/version, target, actual complete materials and delivery/capture capability. Assign one attempt ID and start date, then stable task IDs prefixed by section, such as `Lesen-D1` and `Hören-D1`; bare D1/P1 is ambiguous across banks. Keep the same identity through permissible continuation. A terminally ended attempt cannot reopen; a later run receives a new ID linked to its predecessor.

Maintain the following append-only register; an unknown field stays unknown:

| Record | Required fields |
| --- | --- |
| Attempt | ID/date/format/form version; scope; targets; section order; planned breaks; actual start/end; delivery environment; readiness comparison scope |
| Task/source | Section/task ID; complete instruction/stimulus/options/graphic version; original or official origin; permitted access; material identity/hash if available; private key/content-guide version and review status |
| Exposure | Unseen/familiar/unknown for prompt, source, options, key/model and theme; previous task use; repeated or shared source/proposition; when each reveal occurred |
| Assistance | Notes as permitted, dictionaries/translation/AI/corrections/hints/models; extra source access, play, speed change, captions or rehearsal; who supplied help and when |
| Delivery/capture | Source actually heard/viewed or text-only; timer source/reliability and observed boundaries; preview/read/preparation/cue/response/transfer phases; final answer or original audio; missing/clipped spans; transcription type and speaker attribution |
| Events | Saved state/task/phase; observed elapsed time or unknown; stop/pause/outage; contamination; continuation/repetition/new-attempt decision; preserved earlier artifact and changed conditions |
| Assessment | Criterion/item evidence; key/rater/rubric provenance; uncertainty; unobserved criteria; locked assessment and separate later repair/model |

A file, URL, source script or hash establishes identity/access information, not hearing. User-reported timing and assistant-observed timing are distinct. Chat latency, word count and a later polished transcript cannot establish actual elapsed preparation, fluency or recording success. Keep first artifacts, derivative transcripts, amendments and summaries separate.

## M1 — Preflight and complete inventories

Before neutral entry, privately check **every** required task against its manifest: complete readable source and instruction, sufficient stimulus length/complexity for the declared scope, all items/options, defensible key or productive content guide, graphics with labels/units, media-to-key correspondence and capture. Verify stage-dependent reveals, navigation, actual timer and final-response preservation. Do not expose private solutions during the check. Stop preflight at a missing/ambiguous requirement; record what is blocked and offer preparation or smaller declared practice.

For audio/video follow [listening-media-contract.md](listening-media-contract.md): inspect the complete performed input, intelligibility, wording, speaker correspondence, visual synchronization and actual duration. A text-grounded script/key review alone does not pass this gate. Digital video tasks need their actual visual evidence; an audio substitute is adapted practice. Speaking needs reviewed fixed cue/source recordings and usable original response capture; typed or ASR-only rehearsal cannot establish sound. Test equipment using unrelated material, without revealing test content. No rendered recording or auditory/live-interface validation is asserted by this protocol.

Check cross-task and cross-section reuse before calling anything unseen: shared graphs, passages, arguments or answer-bearing propositions can contaminate a later task even within one attempt. The original writing D2/P1 and speaking D4/P3/P6 share graphics; the banks also revisit campus-forum/archive themes. Mere topical familiarity differs from repeated source/answer exposure, but neither is erased by a new heading. For a fresh complete original form, replace materially shared sources where needed and independently review new keys; preserve any unavoidable exposure explicitly. Do not overwrite the historical banks to manufacture novelty.

### Digital required inventory

The current overview gives nominal **Lesen: 7 types/34 items/~55 minutes; Hören: 7 types/30 items/~40; Schreiben: 2/~60; Sprechen: 7/~35**. Execute in that section order. Additional unscored experimental tasks can repeat types and change counts/times; the reference inventory below is not a prediction of a secure live form. [MOCK-D-01]

Load the separate [reading](testdaf-reading-digital.md), [listening](testdaf-listening-digital.md), [writing](testdaf-writing-digital.md) and [speaking](testdaf-speaking-digital.md) cards. The following precise windows/control details are the cited **©2020 public-demo** parameters reviewed in those cards, not newly observed live timers. All listed required reference types must be present in a nominal full original form; a selected official model follows its own complete manifest.

| Task | Required complete input/response inventory | Cited demo timing or exposure condition |
| --- | --- | --- |
| Lesen-D1 | Coherent gap text; five gaps and four alternatives each | 4 min |
| Lesen-D2 | Five scrambled segments; complete order covering four transitions | 5 min |
| Lesen-D3 | Complete passage; seven questions, four alternatives each | 15 min; choices revisitable within this task |
| Lesen-D4 | Complete marked text; four assignments and eight function labels | 6 min; markers precede target sentence; actual exercise reuse policy explicit |
| Lesen-D5 | Complete category text; seven statements with A/B/both/neither | 9 min |
| Lesen-D6 | Complete two-concept source/table; four relevant selections from eight statements | 7 min; no invented universal per-column quota |
| Lesen-D7 | Complete text, legible graphic and summary; three erroneous sentences to select | 7 min; all sources available together |
| Hören-D1 | Reviewed conversation; five table fields | 0:15 preview; one play; 0:20 after; sample maximum two words/field |
| Hören-D2 | Reviewed discussion and attribution; four concept-pair notes | One play; no separate preview stated; 3:00 after |
| Hören-D3 | Reviewed lecture; summary with two errors | One play **before** summary reveal; 2:30 after |
| Hören-D4 | Reviewed video discussion, speaker identities; six statements | 0:45 preview; one play; 0:45 after; A/B/both/neither |
| Hören-D5 | Reviewed video lecture and visual references; four outline fields | 0:10 preview; one play; 3:00 after |
| Hören-D6 | Reviewed talk; five questions, four alternatives each | 1:30 preview; one play; 1:30 after |
| Hören-D7 | Exact reviewed spoken version and simultaneous different written version; four occurrence-specific mismatches | One play with written comparison; 0:20 after; keep correct script private |
| Schreiben-D1 | Complete argument prompt, required positions/actions where supplied; unchanged typed response | 30 min; at least 200 words |
| Schreiben-D2 | Complete text and legible graphic/question; unchanged typed synthesis in own wording | 30 min; approximately 100–150 words; sources alongside response |
| Sprechen-D1 | Situation and fixed advice cue; response recording | Prepare 0:30 → response 0:45 |
| Sprechen-D2 | Situation/options and fixed cue; response recording | Prepare 0:45 → response 1:30 |
| Sprechen-D3 | Complete written source, notes and summary cue; response recording | Read/prepare 4:00 → remove source → response 2:00 |
| Sprechen-D4 | Legible graphic, reviewed heard contribution and fixed cue; response recording | Graphic 0:30 → source 0:20 in demo → prepare 1:30 → response 1:30 |
| Sprechen-D5 | Topic/outline and fixed presentation cue; response recording | Prepare 2:00 → response 2:30 |
| Sprechen-D6 | Reviewed heard argument and fixed cue; response recording | Source 0:58 in demo → prepare 1:30 → response 2:00 |
| Sprechen-D7 | Complete proposal and fixed criticism cue; response recording | Prepare 1:30 → response 1:30 |

Reading demo times total **53 minutes**, while the current overview gives about 55. The nominal four sections total **190 minutes**, whereas the [conduct FAQ](https://www.testdaf.de/de/teilnehmende/mein-testdaf/faq/faq-durchfuehrung/) gives 195 and separately mentions 30 extra digital experimental minutes. Preserve these differences; record actual selected-form task, instruction, source and break durations rather than silently adding or subtracting minutes. [READ-D-02; MOCK-D-01; MOCK-C-01] Listening duration includes actual media, not just the preview/post-input windows. Sample speaking source 0:20/0:58 lengths do not dictate an original recording's duration; cue/prompt lengths are not completely timed in the inspected evidence.

Digital Lesen/Hören/Schreiben use fixed order, permitted early advancement and no return to an earlier task; within-task controls follow that exact sheet. Speaking follows its selected phase queue. Do not add paper answer-sheet transfer. Original static IDs, manual phase advancement, retained D3 source or read-aloud cues are declared adaptations. Existing original digital cues use the [speaking card's](testdaf-speaking-digital.md) additional fixed cue after the last preparation/read phase and before capture: that is a coaching phase, with its actual duration/uncertainty recorded, and prevents a claim of fully faithful live-platform delivery. No unlabelled extra planning interval follows it.

### Paper required inventory

The current overview gives **Lesen: 3 tasks/30 items/60 minutes; Hören: 3/25/40; Schreiben: 1/60; Sprechen: 7/35**, in that section order. Paper receptive final sheets and final handwritten writing are the submission objects; recorded speaking uses a computer/headset with fictional cues. [MOCK-P-01]

Load separate [reading](testdaf-reading-paper.md), [listening](testdaf-listening-paper.md), [writing](testdaf-writing-paper.md) and [speaking](testdaf-speaking-paper.md) cards. Exact preview/preparation/response windows below come from the public models/tutorials preserved by those cards; follow the complete selected form rather than universalizing them.

| Task | Required complete input/response inventory | Selected public-model condition |
| --- | --- | --- |
| Lesen-P1 | Ten needs and eight short offers A–H; example reserves A; one use per available offer; I=no match may recur | Recommended ~10 min within 50-minute work period |
| Lesen-P2 | Complete journalistic text and ten A/B/C items | Recommended ~20 min within work period |
| Lesen-P3 | Complete academic text and ten Ja/Nein/Text sagt dazu nichts items | Recommended ~20 min within work period; actual sheet J/N/L legend |
| Hören-P1 | Reviewed campus dialogue; eight short-answer questions with required content counts | Preview 0:45 → one play → add 0:30 |
| Hören-P2 | Reviewed interview/discussion; ten R/F items and actual speaker identities | Preview 1:25 → one play → check 0:30 |
| Hören-P3 | Reviewed expert interview/lecture; seven short-answer questions | Preview 1:15 → play 1 → add 1:00 → play 2 → add 1:20 |
| Schreiben-P1 | Complete context, legible graph(s), positions if required and all prompt obligations; one unchanged final handwritten integrated text | 60 min writing; models add ~5 min instructions; graph/argument 20/40 recommendations are not separate locked tasks |
| Sprechen-P1 | Situation/instruction and fixed information-request cue; response recording | Prepare 0:30 → cue → response 0:30 |
| Sprechen-P2 | Situation/instruction and fixed home-country cue; response recording | Prepare 1:00 → cue → response 1:00 |
| Sprechen-P3 | Complete graph/input, instruction and fixed description cue; response recording | Prepare 1:00 → cue → response 1:30 |
| Sprechen-P4 | Formal-discussion situation/instruction and fixed position cue; response recording | Prepare 3:00 → cue → response 2:00 |
| Sprechen-P5 | Alternatives/constraints and fixed advice cue; response recording | Prepare 2:00 → cue → response 1:30 |
| Sprechen-P6 | Complete graph/input, hypotheses/consequences instruction and fixed cue; response recording | Prepare 3:00 → cue → response 2:00 |
| Sprechen-P7 | Situation/instruction and fixed recommendation cue; response recording | Prepare 1:30 → cue → response 1:30 |

Reading's **50-minute work plus 10-minute final transfer** totals 60; its 10/20/20 task allocations are recommendations. Listening's final 10-minute transfer is **inside** 40, after the three tasks; include actual selected media and instructions rather than assuming the illustrative stimulus lengths fit every recording. Preserve working and final answers separately; judge the actual final sheet while recording a transfer error separately from comprehension. A typed substitute does not test handwriting or the official marking diagram. Follow the verified supplied sheet's correction instructions rather than inventing marks. [MOCK-P-01; reading/listening paper cards]

Paper writing has no established universal mandatory minimum word count or automatic length-zero rule; do not import digital minima. Paper speaking models give 30 minutes plus 5 instructions, compatible with the overview's 35. They place a warning five seconds **within** the response window and permit early finish. Preparation is followed by the fixed cue, not a responsive partner conversation. Cue/instruction durations must be accounted for from the actual selected delivery; summed visible preparation/response windows alone are not the full module. [writing/speaking paper cards]

## M2 — Neutral entry and delivery declaration

Publish only the useful learner contract: selected form/format and scope, actual timing/control/capture arrangement, allowed notes/aids, prior exposure, declared adaptations, break plan and stop/pause controls. Confirm readiness to begin after preflight; do not seek permission again for previously authorized routine setup. Announce neutral mock/practice entry. During active delivery use German task instructions; technical clarification may use the learner's preferred language and is unscored. Fixed fictional cues never become a B2 examiner interview, candidate partner or coach supplying arguments.

Real TestDaF forbids dictionaries/learning aids. [MOCK-C-01] In original practice a learner can choose supported conditions, which permanently changes the attempt's assistance label. Retain the selected card's specific note/aids rules and any unresolved writing/reading scratch-paper or technical-control detail. Do not invent keyboard layout, spell-check/autocorrect, copy/paste, live save/recovery, replay or rerecord rights. This protocol's recovery is a coach safeguard, not a candidate entitlement.

## M3–M8 — Conduct, lock and report

| State | Action | Exit |
| --- | --- | --- |
| M3 SECTION ACTIVE | Execute the complete selected section's task/phase queue; capture unchanged final responses and actual conditions; give no content help or evaluative feedback | Next task, M4 at section completion, MX on uncertainty, or immediate M6 on clear stop |
| M4 SECTION LOCK | Freeze all section artifacts, answers, exposure, assistance, timing and missing spans; do not teach or announce solutions | M5 if another section remains; otherwise M6 |
| M5 BREAK | Record actual break boundary/duration and any access/help; no source preview, correction or coached rehearsal | Next section at M3, MX on ambiguity or M6 on clear stop |
| MX PAUSED | Freeze last verified state/task/phase and capture; preserve timer/source/help uncertainty | Explicit valid recovery, or M6 |
| M6 END | State neutral mode ended; freeze the complete or partial attempt and final coverage/condition register | **Terminal** for this attempt; assessment proceeds at M7 |
| M7 ASSESSMENT LOCK | Assess only supported evidence; retain every failure/unobserved criterion and uncertainty; lock the four-section report before correction | M8 after assessment is fixed |
| M8 TEACHING | Explain, minimally correct, separately offer level-target reformulation/model and fresh transfer | New attempt with new ID; old artifacts remain immutable |

For Sprechen inside M3, [testdaf-speaking-control.md](testdaf-speaking-control.md) remains the sole task-level TD0–TD4/TDX authority: task phases, response capture and task lock. Do not create a competing phase sequence. Its TD4 terminal end at completion or stop ends the speaking sequence; a stop during it also sends the whole mock to M6. Defer TD5/TD6 assessment/teaching to global M7/M8. No between-task or between-section feedback occurs inside a neutral complete mock.

A clear stop/end/withdrawal goes immediately to M6 from any active state, without a confirmation loop. A quoted command inside task content is performance evidence; a genuinely ambiguous mixed control freezes at MX for one neutral clarification. Decline requested content help during neutral delivery; if teaching is chosen, end and lock first. Any leaked hint/model/translation is contamination even if accidental. Inactivity or a missing packet is not learner silence, a language error or an invented zero.

### Recovery decisions

At MX save attempt/state/section/task/phase, last verified boundary, original response/source reference, actual capture and transcript status, gap/speaker uncertainty, timer/elapsed evidence, already revealed material, assistance and requested recovery. Keep earlier evidence append-only.

| Known evidence | Permitted coaching recovery | Consequence |
| --- | --- | --- |
| Exact boundary and capture retained; no source/task repetition needed | Resume only after explicit continuation choice at the saved phase | Record interruption and any timing change; never erase the outage |
| Missing response span, but next boundary known | Preserve gap and continue useful remaining work | Affected task/section incomplete; no complete-performance verdict |
| Source/preparation/cue/answer must repeat | Keep original segment; record repeated segment or start new attempt | Additional exposure/time/assistance; no clean first-attempt claim |
| State, source, boundary or elapsed time unrecoverable | Obtain indispensable checkpoint, choose fresh material/new attempt or end | No guessed state, elapsed time, speech or time restoration |
| Clear stop or teaching chosen | End at M6 immediately and preserve partial register | Old attempt terminal; later continuation is a new linked attempt |

After interruption, derive final labels from actual remaining validity, not from the planned label. A resumed attempt can retain one identity but remains interrupted/adapted; restarting cannot silently replace its initial failure. Centre/provider handling of a real incident must follow actual current rules.

## Four-section outcome contract

Always return the declared attempt identity/format/form/date and one row for **each** section, including missing sections. Use the following output table; incomplete evidence is unavailable, not zero:

| Section | Coverage and original artifact | Conditions / exposure / assistance | Supported assessment | Unobserved evidence and next check |
| --- | --- | --- | --- | --- |
| Lesen | Every required item and actual final entries, or explicit omissions | Surface/navigation, timing, sources/keys known, aids | Verified local key/item rationale and observed accuracy; recording versus meaning errors separate | Missing/ambiguous key, incomplete text/task or controls |
| Hören | Every required answer and actual input, or explicit omissions | Actual modality/plays/reveals/notes, timing/transfer and capture | Source-grounded comprehension only within actual accessible media/text scope | Unheard audio, missing video, exposed script, unrecoverable segment |
| Schreiben | Both digital responses or the one paper response with all sources and prompt | Typing/handwriting, first/final version, timing, tools/help | Qualitative fulfilment/source fidelity/organisation/language evidence per task | Missing source, omitted task, insufficient artifact, unverified capture/conditions |
| Sprechen | All seven required original recordings/inputs, or explicit omissions | Phase/cue order, source removal/hearing, timing, repeats, transcript provenance | Qualitative task/content/language and sound observations only where actually heard | Missing/clipped audio, source/cue/capture uncertainty, unobserved sound criteria |

Give a second explicit status statement: **coverage** complete/partial; **delivery** verified for the named declared conditions/adapted/interrupted/unknown; **assessment** supported qualitative/local accuracy only or unavailable by section. A complete original practice mock can still be adapted and uncalibrated. A complete public model remains familiar if exposed. Do not collapse these dimensions into “passed”.

Raw local counts are not digital transformed scores; paper form thresholds remain unavailable without the exact applicable official conversion. No public productive numeric grid or current coach calibration was established by these cards. Do not manufacture TDN, average four invented section values, use the B2 scorer, convert a rewrite, or announce official-equivalent passing from checklist labels. Interpret an established official certificate through the separate result-checking route with its provenance. A result-checker comparison is not a mock score engine or future forecast.

Report the four separate target gaps and the useful next evidence or training action. Route any future-readiness request to the separately implemented TestDaF readiness application and calibration evidence; this protocol alone supports neither a pass probability nor admission guarantee. Broader C2 interaction/mediation is a separate learning activity and cannot compensate for a missing TestDaF section.

## Retained conflicts and scope limits

- Digital demo 53-minute reading versus current ~55, nominal 190-minute total versus FAQ 195 plus experimental wording: no invented exact appointment schedule. [MOCK-D-01; MOCK-C-01; READ-D-02]
- FAQ equipment/interface introduction versus BVB §5 no further controls instruction: retain both; prepare using applicable official instructions without promising extra coaching. [MOCK-C-01; independently dated task cards]
- Paper printed-booklet versus on-screen speaking wording, and listening overview 1–3 versus tutorial 3–4 contributors: follow actual selected materials; preserve source attribution. [MOCK-P-01; paper listening/speaking cards]
- Digital D2 listening's request/argument caption, digital D4 speaking graph/note precision and older design integrated-task count, paper model 2 speaking single/plural graphic cue and paper writing billions/millions discrepancy: resolve the selected task against its actual source, not a generic example. The earlier cards retain exact locations and review/access limits.
- Older demos, linked unheard media, incomplete public rating anchors and untested portal/live controls remain dated evidence. Preparing a manifest is not executing it; this milestone does not attest a delivered complete auditory mock, qualified human rater calibration or measured learner success.
