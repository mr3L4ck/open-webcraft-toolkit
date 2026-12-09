# Agent integrations

The `skills/` directory is the canonical source of skill content.

For each host, document:
- supported skill format and required frontmatter;
- discovery/install path;
- whether skills are automatically loaded or must be invoked;
- tool permissions needed for filesystem, terminal, browser, and image tasks;
- tested agent name/version and test date.

Initial targets: Codex/ChatGPT, Claude Code, OpenCode, Cursor, Gemini CLI, and GitHub Copilot.

**Do not mark an integration as verified until it has been tested on that host.** A shared `SKILL.md` format does not imply identical discovery or execution behavior.
