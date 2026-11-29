# Coach German

**Your AI-assisted German tutor for TestDaF and academic German.**

Coach German is a research-grounded learning skill that helps you build German proficiency, practise exam tasks, receive feedback, and follow a personalised study plan. Its main focus is **TestDaF preparation and C1–C2 development**, with additional learning paths for other German exams.

Current version: **2.2.0** · [Release evidence](references/release-evidence-2.2.0.md) · [MIT License](LICENSE)

Source snapshot: **2026-11-29** (integration date; individual sources retain their review dates)

## What you can do

- **Learn German:** Improve grammar, vocabulary, sentence structure, pronunciation and academic language.
- **Prepare for TestDaF:** Practise reading (Lesen), listening (Hören), writing (Schreiben) and speaking (Sprechen), with a default target of **TDN 4 or higher in each section**.
- **Get actionable feedback:** Identify weaknesses, understand corrections, and test what you learned with fresh exercises.
- **Build a study plan:** Set section-specific goals, track progress, and schedule practice and follow-up checks around your available time.

### Supported learning paths

| Path | Available support |
| --- | --- |
| TestDaF — digital and paper | Four-section coaching, original practice, timed rehearsals and formative feedback |
| General German — foundations to C1–C2 | Language lessons, academic practice and adaptive study plans |
| ÖSD, Goethe and telc B2 | Dedicated exam-specific practice, simulation and documented assessment workflows |
| Goethe C1, telc C1 Hochschule and DSH | Selected guided practice using provider materials |

[See the full capability guide](references/scope-routing.md).

## Get started

### Use Coach German with your preferred AI assistant

Coach German uses the open [Agent Skills format](https://agentskills.io/specification), so it is not tied to one AI model.

1. Clone or [download the repository](https://github.com/MrEshrati/German-Skill/archive/refs/heads/main.zip).
2. Name the extracted folder `coach-german` and keep [`SKILL.md`](SKILL.md) at its root, alongside the supporting files.
3. Install it using your platform's documented skill setup.

| AI platform | Installation |
| --- | --- |
| [OpenAI Codex](https://developers.openai.com/codex/skills) | Place the folder in `~/.agents/skills/coach-german`; start a new session and invoke `$coach-german`. |
| [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | Where Skills is available, use Plugins → Skills → Add → Upload from your computer. |
| [Claude Code](https://code.claude.com/docs/en/skills) | Place the folder in `~/.claude/skills/coach-german` and invoke `/coach-german`. |
| [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Where custom skills are available, ZIP the named skill folder and upload it under Customize → Skills. |
| [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/) | Place the folder in `~/.gemini/skills/coach-german` or `~/.agents/skills/coach-german`; reload skills and ask a relevant question. |
| [Cursor](https://cursor.com/help/customization/skills) or [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) | Follow the platform's Agent Skills setup guide and use the complete skill folder. |

For ordinary chat interfaces without native skill support, including Gemini chat or other LLMs, attach `SKILL.md` and the relevant reference files when supported, then ask the model to follow the coaching instructions. This is a manual fallback, not a full installation.

These are documented platform setup routes, not claims of end-to-end compatibility testing. Tool access, audio, timing, script execution and report-file generation depend on the AI environment. Update an existing installation instead of creating competing copies; if upgrading from `coach-german-b2`, archive the old discoverable copy.

**Try asking:**

- "Create a TestDaF study plan for my next four weeks."
- "Correct this German text and explain my mistakes."
- "Give me a timed academic speaking exercise."

### Practise offline in your browser

Download the entire repository, then open the linked practice pages or follow the start guides locally. No AI session is required.

| Tool | What it offers |
| --- | --- |
| [Kurztraining](assets/testdaf-mini-run/index.html) | Short timed rounds in one or all four TestDaF sections |
| [Digitaltraining 1](assets/testdaf-digital-practice/start.md) | Longer digital-style practice with original tasks and media |
| [Papiertraining 1](assets/testdaf-paper-practice/start.md) | Longer paper-style practice, including answer transfer and recording |
| [Study planner](assets/testdaf-study-planner/index.html) | Personal goals, practice history, results and follow-up learning cycles |
| [Rehearsal review](assets/testdaf-rehearsal-review/index.html) | Combine section reports and identify priorities for your next session |

Save your first responses and recordings before reviewing answer keys or requesting feedback.

## Continuous Skill Improvement

Version 2.2.0 introduces a separate improvement report after completed coaching sessions by default. It records encountered limitations and potential improvements to the skill—not a rating of the learner. Reporting can be disabled on request and is deferred during active exam attempts.

Reports are delivered as a Markdown file when supported by the AI host, or as copyable Markdown otherwise. Sharing is voluntary and never automatic. Maintainers verify and approve improvements before implementation.

[Reporting protocol](references/self-improvement-protocol.md) · [Maintainer workflow](references/improvement-maintenance-workflow.md) · [Improvement backlog](references/improvement-backlog.md)

## Important limitations

- Coach German is an independent educational project, not an official examination or certification service. Practice results are not official TestDaF scores or guaranteed pass predictions.
- Listening and pronunciation feedback depend on access to usable audio. Text alone cannot establish auditory performance.
- Confirm current exam rules and admission requirements with the relevant official provider or institution. TestDaF TDN 5 does not certify C2.
- Keep personal learning records, recordings and certificates private. Review reports for identifying information before sharing.

[Security and privacy](SECURITY.md) · [Source policy](references/source-policy.md)

## Project documentation

| Location | Contents |
| --- | --- |
| [SKILL.md](SKILL.md) | Tutor instructions and entry point |
| [references/](references/) | Coaching methods, exam profiles, research and source records |
| [assets/](assets/) | Original exercises, media and offline tools |
| [scripts/](scripts/) and [tests/](tests/) | Validation, report analysis and regression checks |

## Version history

| Version | Date | State | Summary |
| --- | --- | --- | --- |
| 2.2.0 | 2026-11-29 | Stable | Continuous Skill Improvement; subject to final release checks |
| 2.1.0 | 2026-11-27 | Complete | Offline rehearsals, self-checks and study planning |
| 2.0.0 | 2026-10-13 | Complete | TestDaF-first coaching and C1–C2 development |
| 1.0.0 | 2026-08-26 | Complete | Initial stable B2 coaching workflows |

Releases follow Semantic Versioning. Keep [VERSION](VERSION), this README and the [version and source ledger](references/version-ledger.md) in sync. See the [release policy](references/exam-preparation-research.md) for validation gates and the full ledger for development history.

## Contributing and license

Contributions are welcome! Read the [contribution guide](CONTRIBUTING.md) before proposing changes or reporting issues.

Project-owned code, instructions and original written/visual teaching materials are licensed under the [MIT License](LICENSE). See [third-party notices](NOTICE.md) for source and media considerations.

Coach German is not affiliated with or endorsed by TestDaF, ÖSD, Goethe-Institut, telc or the Council of Europe.
