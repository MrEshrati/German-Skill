# Contributing to Coach German

Contributions can include German-language explanations, original practice material, accessibility improvements, source corrections, clearer coaching instructions, and reproducible bug reports.

## Before opening an issue

Check the [README](README.md), [capability table](references/scope-routing.md), [source policy](references/source-policy.md), and existing [issues](https://github.com/MrEshrati/German-Skill/issues). Explain the expected and actual behavior and specify the affected skill version, provider, format and task if applicable. Use a minimal fictional or sanitized example rather than a learner's real submission.

For an improvement report, follow the [maintainer lifecycle](references/improvement-maintenance-workflow.md): report-based candidates require independent verification, explicit approval of a scoped implementation and separate sanitized-publication approval. Review the [public backlog](references/improvement-backlog.md) for already approved cases; don't post private report traces.

**Do not upload private materials**: learner recordings, personal identifiers, certificates, admission documents, personal study records, full AI conversation logs, credentials, or confidential/recalled exam questions. For private security and privacy concerns follow [SECURITY.md](SECURITY.md).

## Proposing changes

1. Create a feature branch from `main`; keep each pull request focused on one clear change.
2. Use relevant mode-specific references rather than duplicating the skill's entry-point instructions. Preserve format/provider separation, answer-key withholding, original-response evidence, and assessment/calibration limits.
3. For mutable exam facts, verify the exact variant and effective date against current primary sources. Record provenance, date, changed and unchanged claims, and verification limits. Do not refresh old source dates merely because a file was edited.
4. Include an original or permissible synthetic example, acceptance criteria, and regression tests where applicable. Do not submit material you lack permission to contribute; project-owned contributions use the [MIT License](LICENSE), with third-party materials and media handled under [NOTICE.md](NOTICE.md).
5. State what changed, the evidence behind it, what was tested, what remains unverified, and whether it affects capability boundaries. Do not modify `VERSION` or frozen release claims for ordinary improvements; release promotion is a separate process.

## Local checks

Use Python 3.12 or later and a recent Node.js release. The deterministic checks use standard-library facilities and the Node test runner; practice runners can be opened locally in a browser. From the repository root:

```sh
python -B scripts/validate_release.py
python -B -m unittest discover -s tests
node --test tests/*.cjs
```

On PowerShell, pass expanded paths if Node does not expand the wildcard:

```powershell
$testFiles = Get-ChildItem tests -File -Filter *.cjs | ForEach-Object { $_.FullName }
node --test @testFiles
```

The full Python suite may take several minutes; a documentation-only change can use a proportionate focused suite plus the release validator, with omitted checks disclosed. A freshness failure calls for source review, not a metadata-only date change. Deterministic tests do not verify current provider claims or real-world coaching outcomes. Follow the [release maintenance route](references/exam-preparation-research.md) for source, package and behavioral release gates.

## Community expectations

Treat learners and contributors respectfully. Provide constructive, evidence-based feedback without discrimination, harassment, personal attacks, spam or exposure of private data. Maintainers may moderate public contributions that violate these expectations. If an issue is sensitive, contact a maintainer privately instead of opening a public discussion.
