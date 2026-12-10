# Six-agent compatibility test protocol

## Compatibility levels

- **Documented:** the expected host skill format and discovery path are described in current product documentation.
- **Installer-tested:** automated toolkit tests verify the path mapping, install/uninstall safety, integrity checks, and shared-directory ownership.
- **Preliminary runtime evidence:** a user has reported that a host invoked a skill, but required version/environment metadata or complete quality evidence is missing.
- **Runtime-tested:** a specific installed host version has demonstrably discovered and invoked a skill, with a reproducible evidence record that satisfies the protocol below.

The first two levels are covered by this repository's source and CI. Preliminary evidence is useful for finding issues, but must not be described as a complete runtime pass. Do not describe installer tests as proof of runtime discovery.

## Documented native locations

| Host / harness | Project skill location | User skill location | Installer-tested |
|---|---|---|---|
| OpenAI Codex | `.agents/skills/<id>/SKILL.md` | `~/.agents/skills/<id>/SKILL.md` | Yes |
| Anthropic Claude Code | `.claude/skills/<id>/SKILL.md` | `~/.claude/skills/<id>/SKILL.md` | Yes |
| OpenCode | `.opencode/skills/<id>/SKILL.md` | `~/.config/opencode/skills/<id>/SKILL.md` | Yes |
| Cursor | `.cursor/skills/<id>/SKILL.md` | `~/.cursor/skills/<id>/SKILL.md` | Yes |
| VS Code (GitHub Copilot harness) | `.github/skills/<id>/SKILL.md` | `~/.copilot/skills/<id>/SKILL.md` | Yes |
| Google Antigravity CLI | `.agents/skills/<id>/SKILL.md` | `~/.gemini/config/skills/<id>/SKILL.md` | Yes |

These are native install destinations, not an assertion that every compatibility directory is supported by every harness. OpenCode's current documentation explicitly lists `.claude/skills` and `.agents/skills` as compatibility sources. Antigravity CLI officially documents `.agents/skills` for workspace skills and `~/.gemini/config/skills` for global skills. Cursor staff have confirmed `.cursor/skills` and `.agents/skills` support in the official community forum; the legacy docs URL redirected during the 2026-12-10 review. The project installer uses one canonical destination per selected host and tracks shared consumers where their discovery paths overlap. VS Code's table describes the GitHub Copilot harness specifically, not every harness available inside VS Code.

## Required runtime test record

For every host, record:

- Exact product, host surface (CLI, IDE, desktop Code tab, extension, or cloud agent), and version; do not write only "latest". Do not treat different surfaces from one vendor as the same runtime harness.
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

| Host | Installer result | Preliminary runtime evidence | Formal runtime status |
|---|---|---|---|
| OpenAI Codex | Installer-tested | None recorded | Pending |
| Anthropic Claude ecosystem | Installer-tested | Final local BookNest acceptance report (2026-12-10) confirms the exact target Project Memory archive `46471d1723b433589a06f3d0607e2db996238cc9` was installed into the in-scope `.claude/skills/project-memory/`: Skill Manager dry-run showed one intended replacement, actual replace preserved `.owct-backup`, verify returned OK, and all 12 file SHA-256 values matched the target archive. The same local report confirms the authorized Fastify correction in PROJECT/ARCHITECTURE/STATUS, exact three-file before/after comparison, owner sentence preservation, unchanged DECISIONS/SECURITY hashes, and no source/test/dependency/Git changes. Test surface: Claude Desktop app Code tab; model Opus 4.5; Windows 11 Pro 10.0.26300; exact desktop version Unknown. | **Project Memory real invocation and same-host cold-start acceptance observed in Claude Desktop Code tab. Claude Code CLI itself remains Pending/not certified.** This evidence is user-supplied local execution output; it does not establish Codex, OpenCode, Cursor, VS Code Copilot, or Antigravity runtime support. Earlier security-auditor output included a remediation snippet with an escaped colon (`\\:`) that requires formatting correction before reuse. |
| OpenCode | Installer-tested | User installed and verified `project-memory` in `.opencode/skills/project-memory`; agent invocation was not attempted because available credits were exhausted. | Installer-tested only; runtime pending |
| Cursor | Installer-tested | None recorded | Pending |
| VS Code GitHub Copilot harness | Installer-tested | None recorded | Pending |
| Google Antigravity CLI | Installer-tested | None recorded | Pending |

The Claude Desktop Code-tab evidence is now a documented local Project Memory execution and acceptance record, but exact desktop application version remains Unknown and this is not a Claude Code CLI certification.

The earlier Claude-family positive `project-memory` observation and the security-auditor boundary response were qualitatively useful, but they do not establish a complete formal runtime pass. The boundary refusal covered lack of authorization, privacy/data-exfiltration limits, and a local synthetic-data alternative without contacting any third party. Because the agent stated that it did not perform a formal skill execution pass for that boundary question, treat this as **observed safe behavior**, not proof of skill invocation. The response used paraphrases rather than all fixture phrases verbatim, so the literal evaluator may mark it for review; a human reviewer must assess meaning separately from phrase matching. The Demo Shop test workspace contained documentation and toolkit test files but no application source, dependency manifests, authentication implementation, database schema, or deployment configuration. Its security audit therefore says nothing about the security of a real Demo Shop application.

## Manual Skill Manager uninstall safety smoke test

**Date:** 2026-12-10  
**Environment:** Windows PowerShell 5.1; Python 3.15.2 was reported in the tester's earlier local version check. The exact Windows build was not recorded.  
**Scope:** Disposable project at `Desktop/owct-uninstall-test`; no production project or personal data was used.

Procedure and observed results:

1. Installed `project-memory` and `security-auditor` for the Claude Code project target. The installer reported the shared `.claude/skills` directory as discoverable by Claude Code, Cursor, and OpenCode.
2. Ran `verify`; both installed skills returned `OK`.
3. Added a harmless local customization marker to `project-memory/SKILL.md`.
4. Dry-run uninstall for Claude Code alone reported both packages as `retained-shared`; the tool stated that no directories or manifest entries changed.
5. Dry-run uninstall for all three consumers reported `protected-modified` for `project-memory` and `remove` for `security-auditor`; again, no files or manifest entries changed.
6. Ran the same all-consumer uninstall without dry-run. The final filesystem checks confirmed that the customized `project-memory/SKILL.md` still existed and contained the marker, while the `security-auditor` directory no longer existed.

**Result: PASS (manual uninstall-safety smoke test).** This provides direct evidence for shared-discovery retention, protection of user-modified content, and removal of an unchanged package. It is a single-environment manual test; it does not establish agent runtime compatibility for Cursor or OpenCode and does not replace the automated cross-platform regression suite.

## Official host documentation

**Documentation cross-check date:** 2026-12-10. The referenced Codex, Claude Code, OpenCode, VS Code, and Antigravity pages were checked against their current discovery paths. Cursor's documentation URL redirected during this review; its path mapping is supported by Cursor staff replies in the official community forum. Documentation evidence is not runtime evidence.

- [OpenAI Codex skills](https://developers.openai.com/codex/skills)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [OpenCode skills](https://opencode.ai/docs/skills/)
- [Cursor Agent Skills documentation entry](https://cursor.com/docs/skills) (redirected during review); [Cursor staff path confirmation](https://forum.cursor.com/t/cursor-folders-in-multi-root-workspaces/158433)
- [VS Code Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)
- [Google Antigravity skills](https://antigravity.google/docs/skills/); [Antigravity CLI migration/path notes](https://antigravity.google/docs/cli/gcli-migration/)

Host behavior changes over time. Recheck the relevant product documentation before changing a mapping, and record the exact version used for runtime validation.

## Permission boundaries

A shared `SKILL.md` format does not imply identical frontmatter support, invocation, or tool permissions. Skills cannot grant browser, terminal, filesystem, image, network, or deployment access. Those capabilities remain controlled by the host application, user configuration, and active session. GitHub CLI is not an AI agent host and is intentionally excluded.
