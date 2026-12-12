# Agent integrations

The canonical source for each capability is `skills/<skill-id>/SKILL.md`. The Skill Manager copies these packages into agent discovery directories without maintaining divergent copies of skill instructions.

## Primary installation targets

| Agent target / harness | Project path | User path | Notes |
|---|---|---|---|
| OpenAI Codex | `.agents/skills` | `~/.agents/skills` | Project and user skill locations. |
| Anthropic Claude Code | `.claude/skills` | `~/.claude/skills` | Native Claude Code skill locations. |
| OpenCode | `.opencode/skills` | `~/.config/opencode/skills` | Native locations, plus compatibility directories. |
| Cursor | `.cursor/skills` | `~/.cursor/skills` | Dedicated Cursor skill directories. |
| VS Code (GitHub Copilot harness) | `.github/skills` | `~/.copilot/skills` | This row specifically means the Copilot harness, not every VS Code agent harness. |
| Google Antigravity CLI | `.agents/skills` | `~/.gemini/config/skills` | Shares the project-level directory with Codex. |

## Shared discovery directories

Some hosts also read compatibility paths:

| Directory | Project consumers tracked | User consumers tracked |
|---|---|---|
| `.agents/skills` | Codex, OpenCode, Cursor, Antigravity CLI | Codex, OpenCode, Cursor |
| `.claude/skills` | Claude Code, Cursor, OpenCode | Claude Code, Cursor, OpenCode |
| `.github/skills` | VS Code Copilot harness | VS Code Copilot harness |

The Skill Manager records every known consumer for the directory selected by an install command. Uninstall retains a shared package until all of its recorded consumers are selected together. This avoids removing a skill from a directory that another supported host still discovers.

## Compatibility states

We distinguish three states and do not conflate them:

- **Documented:** a current public host document describes the relevant skill format or discovery path.
- **Installer-tested:** automated tests exercise this toolkit's path mapping, installation, integrity checks, shared ownership, and removal behavior.
- **Runtime-tested:** a named host version has actually discovered and invoked a toolkit skill in a recorded test.

This repository currently claims documented and installer-level compatibility only. Runtime compatibility must name the agent version, operating system, test scenario, date, and observed result.

## Official references

- [OpenAI Codex skills](https://developers.openai.com/codex/skills)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [OpenCode skills](https://opencode.ai/docs/skills/)
- [Cursor Agent Skills](https://cursor.com/docs/skills)
- [VS Code Agent Skills](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)
- [Google Antigravity documentation](https://antigravity.google/docs)

Paths, discovery behavior, and harness support can change. References reviewed 2026-12-10. Current direct documentation confirms the Codex, Claude Code, OpenCode, VS Code Copilot, and Antigravity CLI locations above. During this review, the former Cursor documentation URL redirected away from Cursor documentation; its `.cursor/skills` and `.agents/skills` support is cross-checked against Cursor staff responses in the official community forum ([multi-root discovery discussion](https://forum.cursor.com/t/cursor-folders-in-multi-root-workspaces/158433), [skill directory discussion](https://forum.cursor.com/t/why-agents-can-not-see-my-skills-in-cursor-skills-folder/158131)). Keep Cursor documented/installer-tested, not runtime-certified, until a local invocation record exists. Add or update a regression test whenever a mapping changes.

## Permission boundaries

A shared `SKILL.md` format does not imply identical frontmatter support, invocation, or tool permissions. Skills cannot grant browser, terminal, filesystem, image, network, or deployment access. Those capabilities remain controlled by the host application, user configuration, and active session. GitHub CLI is not an AI agent host and is intentionally excluded.
