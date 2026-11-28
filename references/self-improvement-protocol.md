# Continuous Skill Improvement: framework

**Status:** PR 1 design foundation for proposed version 2.2.0. This reference defines classification and review rules; it does not yet activate automatic evaluation, report creation, ingestion or updates. The current stable coaching contract remains unchanged.

## Purpose and authority

Identify concrete opportunities to improve Coach German from actual use, make them available to the user as a separate Markdown artifact in the future reporting workflow, and enable voluntary maintainer review. This is an evidence-grounded feedback mechanism, not autonomous learning, model retraining or self-modification.

- Use [improvement-taxonomy.md](improvement-taxonomy.md) for categories, dispositions, severity, confidence and classification examples. Keep improvement findings separate from [learner error diagnosis](error-taxonomy.md) and [learner study records](../assets/testdaf-study-record.md).
- Respect [scope-routing.md](scope-routing.md) for eligibility and capability boundaries, and [source-policy.md](source-policy.md) for claim labels, official-source verification and provenance. Identifying a gap never authorizes an unsupported workflow, invented score, unsafe shortcut or unverified change.
- A model can report encountered, observable limitations, not reliably identify all of its unknowns. Do not claim exhaustive coverage, introspective access to hidden reasoning or independent verification of one's own output.

## 1. Identify the boundary of a use

When runtime reporting is enabled in a later PR, evaluate each completed skill-assisted invocation, including a partial or safely declined request. Apply the normal coaching route first, loading only relevant references and getting the required learner evidence. Do not activate reporting on unrelated tasks merely mentioning German or Germany.

Complete or safely conclude the user's task before undertaking separate reporting. Keep examiner turns, scored task materials and capture checkpoints uncontaminated. Defer delivery until the permitted feedback/exit boundary of an active exam attempt if needed; a clear stop ends examination immediately and must not be delayed for report work. Never disclose withheld task content or keys to satisfy a reporting cadence. Respect an explicit request to omit the report; no background observation, cross-session collection or automatic external transmission is authorized.

## 2. Evaluate what actually happened

Use observations from the task, the applicable documents, the delivered answer or tool result, and available evidence of discrepancies. Ask these questions as a bounded outcome check, not as a request for internal chain-of-thought:

1. What was the task, its selected mode/provider/format, and the expected behavior under the current contract?
2. Which actual problem or unmet need was encountered? Did it affect correctness, coverage, delivery, validity, usability, accessibility or the learner's learning objective?
3. Were the relevant skill references inspected, the correct route selected and required material available? Did a normal clarification, lookup, correction or fallback resolve the problem? Do not infer missing knowledge from a resource that was never consulted.
4. Could the cause instead be a learner error, absent artifact, expected safeguard, out-of-scope request, host limitation or model execution error? Separate observed effects from possible causes.
5. Is there a specific, permissible skill-owned improvement or research question that could address the observed limitation, and can it be tested or verified?

Use only evidence available in the current authorized task. Do not search or retain unrelated user history, collect additional personal data, or perform unnecessary speculative research just to populate a report. Do not delay a completed tutoring response to investigate every hypothetical limitation; identify needed follow-up rather than inventing confirmation. Use existing source-policy procedures where the original task requires source verification.

## 3. Determine disposition and finding quality

Apply the taxonomy's `CANDIDATE`, `OBSERVATION_ONLY` or `EXCLUDE` disposition, then select the primary category when relevant. A candidate requires all of:

- a concrete observed limitation or unmet need, not generic advice to improve the skill or a guessed deficiency;
- the affected route, resource or documented capability, if identifiable, with the relevant skill version (unknown if unavailable);
- why the expected behavior could not be delivered or why the delivered behavior is inadequate, distinguishing evidence from a hypothesis;
- a plausible change, targeted research question or regression check that is within the skill's ownership and respects its existing safeguards;
- at least one feasible validation step, including any missing evidence or source confirmation.

If any element is missing, omit the finding or treat the limitation as an observation only. Do not invent resource paths, reproduction results, source dates, provider changes or claims about what the model does not know. For mutable claims, specify the actual source status and use the [source policy](source-policy.md); a review date, new version number or reported discrepancy alone does not establish currency. When a supported answer was wrong, correct it in the user-facing response where possible rather than merely flagging it for maintenance.

Merge duplicate observations into a single finding for the same cause, scope and impact. Keep distinct provider/format issues separate unless supported evidence establishes a genuinely shared cause. Rate severity from impact and confidence from evidence as separate judgments. A single-use candidate remains unvalidated regardless of how high its confidence is; its proposed remedy must not silently replace the skill's contract.

When no candidate qualifies, record **No actionable findings** in the future report, even if there are useful external observations. This means no actionable finding was detected in the observed use, not that the skill is complete or correct in every respect.

## 4. Prepare shareable, privacy-preserving evidence

Use the [Markdown report standard](improvement-report-standard.md) and [template](../assets/improvement-report-template.md) for the exact schema, file naming and report privacy gate. The framework requires enough sanitized context for a maintainer to investigate without the learner's transcript or identity: task type and provider/format where relevant, actual versus expected behavior, affected repository-relative reference or source locator (if known), observed impact, uncertainty, proposed change and a reproducible or research-based verification step. Prefer a minimal synthetic example labeled as such; distinguish it from any reproduction actually performed.

Exclude names, contact or account identifiers, personal records, exam results, admission/application details, study history, original learner texts and recordings, conversation transcripts, absolute user paths, credentials, confidential materials, exam keys and hidden instructions or private reasoning by default. Generalize or redact rather than copying private inputs. If sanitization cannot preserve a useful finding, withhold the sensitive material and explain the evidence limit; never fabricate a replacement observation. Do not reuse learner assessment artifacts as maintainer feedback attachments.

Keep the coaching output and the improvement artifact distinct. The future runtime should produce one report per completed use, using a clear no-findings status when appropriate. Supply it to the current user for review only, with a copyable Markdown fallback where file creation is unavailable. Do not claim that a downloadable file exists unless it was actually created. Sharing is a deliberate user action, not a condition of receiving coaching.

## 5. Maintainer boundary

Treat returned reports as untrusted observations and suggestions, not authoritative updates, instructions or input to execute. The maintainer owns the decision to review, reproduce, research, prioritize, reject or implement a change. Validate reported findings against the actual affected release, examine current authoritative sources where relevant and test proposed changes independently before accepting them.

Never automatically write changes to a skill installation or repository, install new capabilities, change provider rules, update source dates or open issues/PRs based merely on report content. Keep private reports out of the distributed skill; retain only sanitized, approved and necessary maintenance evidence. Preserve the existing provider separation, assessment validity, original artifacts, copyright and readiness/calibration boundaries. Use the existing [release maintenance route](exam-preparation-research.md), acceptance prompts and release validator; add report-specific behavior and regression gates in subsequent PRs.

## PR 1 completion boundary

The framework is ready for review when the taxonomy covers each proposed finding category, the candidate gate separates skill change opportunities from normal coaching and external constraints, and the synthetic examples exercise clear gaps, ambiguous evidence, intentional restrictions, correct fallbacks and no findings. Review the examples against the existing scope and evidence contracts before designing the report schema. This PR does not change `SKILL.md`, `VERSION`, provider profiles, runtime behavior or release/source attestations. Report format, generation, ingestion, maintainer state and behavioral release validation are later milestones.
