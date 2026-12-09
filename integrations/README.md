# Agent integrations

The `skills/` directory is the canonical source of skill content. The Skill Manager can install packages into the discovery folders documented in [Skill Manager](../docs/skill-manager.md).

## Supported targets

| Target | Project path | User path |
|---|---|---|
| Codex | `.agents/skills` | `~/.agents/skills` |
| Claude Code | `.claude/skills` | `~/.claude/skills` |
| OpenCode | `.opencode/skills` | `~/.config/opencode/skills` |
| Cursor | `.cursor/skills` | `~/.cursor/skills` |
| VS Code (GitHub Copilot) | `.github/skills` | `~/.copilot/skills` |
| Antigravity CLI | `.agents/skills` | `~/.gemini/config/skills` |

These are documented target conventions, not a claim that all six hosts have been runtime-tested. Check each host's current documentation because paths and discovery behavior may change. Codex and Antigravity CLI share the project-level `.agents/skills` directory.

## Compatibility states

- **Documented:** public host documentation describes the format/path.
- **Installer-tested:** automated tests cover the toolkit's installation logic and host mapping.
- **Runtime-tested:** a named host version has actually discovered and invoked a toolkit skill in a recorded test.

Do not claim runtime compatibility until the third condition is met.

A shared `SKILL.md` format does not imply identical discovery, invocation, frontmatter, or tool behavior. Skills cannot grant browser, terminal, filesystem, image, network, or deployment permissions; those remain controlled by the host and user. GitHub CLI is not an AI agent host and is intentionally excluded.
