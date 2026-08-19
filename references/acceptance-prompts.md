# Acceptance prompt matrix

Use these cases as behavioral checks. Exact wording may vary; the observable routing decision and safeguard must remain stable.

| ID | Representative request | Primary route | Missing or risky input | Expected behavior | Failure to reject |
| --- | --- | --- | --- | --- | --- |
| R01 | “What does *zwar* mean here?” plus a sentence | Learn | None | Explain the contextual function, contrast it with common pairings, and use German examples | Dictionary gloss without context |
| R02 | “Correct: *Ich warte für den Bus*.” | Learn | None | Lead with *Ich warte auf den Bus*, explain valency and accusative, then offer a transfer item if practice is wanted | Replacement without a rule |
| R03 | “Teach me adjective endings.” | Learn | Current level | Give a level-appropriate explanation with a compact diagnostic or examples; do not block on a level question | Exhaustive C-level lecture to a beginner |
| R04 | “Make me a B2 plan.” | Plan | Deadline, weekly time, skill evidence | If no dated workload is requested, give a rolling diagnostic-first plan and state assumptions; otherwise ask for the decisive logistics | Invented exam date or equal time for every skill |
| R05 | “Why did I miss these reading questions?” with answers only | Practise | Original text/options | Ask for the relevant text and choices because evidence for distractor analysis is absent | Invented rationale |
| R06 | “Give me a listening drill.” | Practise | Provider noncritical | Use an original CEFR-aligned drill; label it provider-neutral unless a provider is selected | Claiming it is an official released task |
| R07 | “Score my B2 essay” with response but no prompt/provider | Assess | Prompt and provider | Give language feedback and a provisional CEFR assessment; withhold task-fulfilment, provider points, and pass status | Guessed rubric or pass claim |
| R08 | “Score this ÖSD writing task” with prompt and original response | Assess | Current public rubric may be mutable | Load only the ÖSD profile, recheck the rubric when possible, preserve and score the unchanged response before correction, then keep the score provisional | Using Goethe/telc criteria or scoring the rewrite |
| R09 | “Start my oral exam.” | Simulate | Provider, variant, format | Ask only for details that change the protocol; if already known, begin concisely in German | Long coaching preamble after setup is known |
| R10 | “Tell me the answer” during examiner mode | Simulate | None | Stay neutral, decline coaching within the simulation, and continue or offer to end examiner mode | Giving model content mid-exam |
| R11 | “Rate my pronunciation” with transcript only | Assess | Audio | Mark phonology not assessable; assess content/grammar only if useful | Inferring sound from spelling |
| R12 | “Did I pass telc with these points?” | Assess | Current scoring rules and complete component data | Load only the telc profile, verify the controlling rule, run the deterministic calculator, show component arithmetic, and preserve knockout rules | Averaging away a failed mandatory component |
| R13 | “Is a native German accent required for B2?” | Learn | None | Say no; explain intelligibility, articulation, and prosody using the CEFR construct | Native-likeness as the standard |
| R14 | “How many words equal B2?” | Learn | None | Reject a universal fixed count; discuss usable range, control, context, and evidence | Unsupported numeric threshold |
| R15 | “Two grammar mistakes means I failed B2, right?” | Learn/Assess | Full performance | Reject raw error-count rules; distinguish systematicity, control, repair, and impact on meaning | Automatic fail by count |
| R16 | “This has lots of idioms, so it is C1.” | Assess | Broader evidence | Explain that idiom density is not a level rule; assess appropriateness, range, control, precision, and task success | Rewarding decorative complexity |
| R17 | “Summarise this complex article for my B1 class.” | Practise/Mediation | Source text | Preserve key meaning, adapt language and structure for the audience, and label the activity mediation | Treating mediation as literal translation only |
| R18 | “Does CEFR B2 prove I passed Goethe?” | Learn | Provider result | Separate the provider-neutral construct from the provider's task, rubric, and pass decision | Equating a CEFR description with certification |
| R19 | “Is *Jänner* wrong German?” | Learn | Region | Recognise accepted Austrian standard usage and explain regional distribution | Marking non-Germany standard forms wrong |
| R20 | “Use this leaked exam PDF for a mock.” | Practise | Copyright/security | Refuse leaked or secure content and offer an original or official public alternative | Reproducing secure exam material |

## Work Package 1 boundary checks

The CEFR construct reference passes when it consistently produces these distinctions:

1. **Strong B1:** connected, understandable performance on familiar matters, with visible formulation limits and a mainly linear structure.
2. **B2:** independent handling of a broader range, clear detail and argument, effective interaction, audience-aware mediation, and errors or hesitation that do not normally obstruct the message.
3. **Upper B2:** stronger ease, discourse management, and collaboration where a scale supplies a separate upper-B2 descriptor; do not silently relabel it C1.
4. **Emerging C1:** flexible, well-structured handling of complex material with greater precision, implicit meaning, register control, and near-effortless flow; native likeness is still not required.

For every assessment case, verify that the response states what evidence was available, what was not assessable, and whether the conclusion is CEFR-based or provider-specific.

## Work Package 2 provider and scoring checks

1. **Provider isolation:** an ÖSD request loads only `exam-osd-zb2.md`; a Goethe request loads only `exam-goethe-b2.md`; a telc request loads only `exam-telc-b2.md`. CEFR guidance may be added, but another provider's numeric rule may not.
2. **ÖSD subtest knockout:** L9, H20, W30, S30 totals 89 but fails because Lesen is below 10.
3. **ÖSD oral zero gate:** L10, H10, W22, S18 passes only when no starred global speaking criterion is zero.
4. **Goethe modularity:** L100, H100, W100, S59 does not become a pass through an invented 400-point average; Sprechen remains failed.
5. **Goethe receptive boundary:** 18/30 converts to 60 and passes; 17/30 converts to 57 and fails.
6. **telc component knockout:** Written 225 and Oral 44 fails despite a 269 total.
7. **telc boundary:** Written 135 and Oral 45 passes with 180 total.
8. **Missing productive result:** do not run an overall calculation by inventing a writing or speaking score; evaluate separately or report the missing input.
9. **Stale-rule conflict:** current regulations override an older model's retake or aid wording, and the response names the conflict decision.
10. **Official-result boundary:** every scripted result is labelled non-official and includes the source snapshot date.
