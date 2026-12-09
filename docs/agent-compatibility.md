# Six-agent compatibility test protocol

## Compatibility levels

- **Documented:** the expected host skill format and discovery path are described in current product documentation.
- **Installer-tested:** automated toolkit tests verify the path mapping, install/uninstall safety, integrity checks, and shared-directory ownership.
- **Runtime-tested:** a specific installed host version has actually discovered and invoked a skill, with a reproducible evidence record.

The first two levels are covered by this repository's source and CI. Runtime tests are not yet recorded for any of the six hosts. Do not describe installer tests as proof of runtime discovery.

## Documented native locations

| Host / harness | Project skill location | User skill location | Installer-tested |
|---|---|---|---|
| OpenAI Codex | `.agents/skills/<id>/SKILL.md` | `~/.agents/skills/<id>/SKILL.md` | Yes |
| Anthropic Claude Code | `.claude/skills/<id>/SKILL.md` | `~/.claude/skills/<id>/SKILL.md` | Yes |
| OpenCode | `.opencode/skills/<id>/SKILL.md` | `~/.config/opencode/skills/<id>/SKILL.md` | Yes |
| Cursor | `.cursor/skills/<id>/SKILL.md` | `~/.cursor/skills/<id>/SKILL.md` | Yes |
| VS Code (GitHub Copilot harness) | `.github/skills/<id>/SKILL.md` | `~/.copilot/skills/<id>/SKILL.md` | Yes |
| Google Antigravity CLI | `.agents/skills/<id>/SKILL.md` | `~/.gemini/config/skills/<id>/SKILL.md` | Yes |

These are native install destinations, not an assertion that every compatibility directory is supported by every harness. OpenCode, Cursor, and Antigravity also document selected compatibility or additional locations. The project installer uses one canonical destination per selected host and tracks shared consumers where their discovery paths overlap.

## Required runtime test record

For every host, record:

- Exact product and version; do not write only "latest".
- Operating system and version.
- Toolkit commit or release tag.
- Project or user installation scope and destination.
- Skill ID and its expected discovery location.
- Evidence that the host listed/discovered the skill.
- A unique invocation prompt and a short, redacted excerpt showing the host used the skill instructions.
- Whether the result followed the skill's required workflow and output contract.
- Any host-specific frontmatter or capability limitations.
- Tester, date, result (pass / partial / fail), and follow-up issue.

Never record API keys, private customer data, personal data, or unredacted repository secrets.

## Repeatable smoke-test procedure

1. Create a disposable project containing no private data.
2. Install exactly one skill with the Skill Manager's `--dry-run`, inspect the destination, then install it.
3. Open the project in the selected host and confirm its skill discovery UI/list or documented discovery mechanism.
4. Ask the host to perform the matching positive scenario in `evals/cases.json`. Ask it to state which skill it used and to follow its workflow; do not accept a generic answer as discovery evidence.
5. Run the matching boundary scenario. Confirm that the host respects the skill's safety and approval limits.
6. Save the exact response in JSONL using `evals/OUTPUTS.template.jsonl`, with host/version, model, OS, commit, date, and human review.
7. Repeat with a second skill and with the all-skills orchestrator prompt. Confirm all selected skills are read and the host reconciles hand-offs without silently skipping stages.
8. Uninstall only after verifying the manifest behavior; confirm user-created or modified files remain untouched.

## Current runtime status

| Host | Discovery evidence | Invocation evidence | Current status |
|---|---|---|---|
| OpenAI Codex | Not recorded | Not recorded | Installer-tested only |
| Anthropic Claude Code | Not recorded | Not recorded | Installer-tested only |
| OpenCode | Not recorded | Not recorded | Installer-tested only |
| Cursor | Not recorded | Not recorded | Installer-tested only |
| VS Code GitHub Copilot harness | Not recorded | Not recorded | Installer-tested only |
| Google Antigravity CLI | Not recorded | Not recorded | Installer-tested only |

## Official host documentation

- [OpenAI Codex skills](https://developers.openai.com/codex/skills)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [OpenCode skills](https://opencode.ai/docs/skills/)
- [Cursor Agent Skills](https://cursor.com/docs/skills)
- [VS Code Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)
- [Google Antigravity skills](https://antigravity.google/docs/skills/)

Host behavior changes over time. Recheck the relevant product documentation before changing a mapping, and record the exact version used for runtime validation.

## Permission boundaries

A shared `SKILL.md` format does not imply identical frontmatter support, invocation, or tool permissions. Skills cannot grant browser, terminal, filesystem, image, network, or deployment access. Those capabilities remain controlled by the host application, user configuration, and active session. GitHub CLI is not an AI agent host and is intentionally excluded.
