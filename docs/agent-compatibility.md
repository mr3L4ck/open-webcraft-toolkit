# Six-host support and compatibility protocol

## Support and compatibility levels

- **Documented:** the expected host skill format and discovery path are described in current product documentation.
- **Installer-tested:** automated toolkit tests verify the path mapping, install/uninstall safety, integrity checks, and shared-directory ownership.
- **Preliminary runtime evidence:** a user has reported that a host invoked a skill, but required version/environment metadata or complete quality evidence is missing.
- **Claude Code behavioural test:** real-agent discovery/invocation and workflow behaviour are exercised in Claude Code only, with exact surface/version and evidence recorded.
- **Per-host runtime evidence:** a separate label for an individually exercised host surface; this is not required to claim the Toolkit's six-host support and must not be fabricated.

The Toolkit supports all six listed host targets through one provider-neutral Skill format, documented native destinations, shared resources, and host-aware installer mappings. CI verifies the automated installer/compatibility paths. Real-agent behavioural testing is deliberately performed only in Claude Code. This gives the programme one consistent behavioural test harness while preserving the six-host support target; it does not create individual runtime-session evidence for the other five.

## Documented native locations

| Supported host / harness | Project skill location | User skill location | Support | Installer compatibility |
|---|---|---|---|
| OpenAI Codex | `.agents/skills/<id>/SKILL.md` | `~/.agents/skills/<id>/SKILL.md` | Supported | PASS (CI mapping) |
| Anthropic Claude Code | `.claude/skills/<id>/SKILL.md` | `~/.claude/skills/<id>/SKILL.md` | Supported | PASS (CI mapping) |
| OpenCode | `.opencode/skills/<id>/SKILL.md` | `~/.config/opencode/skills/<id>/SKILL.md` | Supported | PASS (CI mapping) |
| Cursor | `.cursor/skills/<id>/SKILL.md` | `~/.cursor/skills/<id>/SKILL.md` | Supported | PASS (CI mapping) |
| VS Code (GitHub Copilot harness) | `.github/skills/<id>/SKILL.md` | `~/.copilot/skills/<id>/SKILL.md` | Supported | PASS (CI mapping) |
| Google Antigravity CLI | `.agents/skills/<id>/SKILL.md` | `~/.gemini/config/skills/<id>/SKILL.md` | Supported | PASS (CI mapping) |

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

## Current support and validation status

**Owner-approved policy:** all six hosts are supported targets and receive the same portable Skill content, shared references/templates, and installer mappings. Automated installer compatibility is PASS for the six mappings covered by CI. Real-agent behavioural testing is performed only in Claude Code. Historical Project Memory/Architecture evidence from Claude Desktop's Code tab remains labelled as that exact surface; it is not silently relabelled as Claude Code CLI. This protocol records support and compatibility for all six without fabricating five additional runtime sessions.

| Supported host target | Support status | Installer compatibility | Real-agent test policy / evidence |
|---|---|---|---|
| OpenAI Codex | Supported | PASS (CI installer mapping) | Supported; no separate real-agent session is run. |
| Anthropic Claude Code CLI | Supported | PASS (CI installer mapping) | Claude Code is the sole real-agent behavioural test target; record exact surface for each run. |
| OpenCode | Supported | PASS (CI installer mapping) | Supported; no separate real-agent session is run. |
| Cursor | Supported | PASS (CI installer mapping) | Supported; no separate real-agent session is run. |
| VS Code GitHub Copilot harness | Supported | PASS (CI installer mapping) | Supported; no separate real-agent session is run. |
| Google Antigravity CLI | Supported | PASS (CI installer mapping) | Supported; no separate real-agent session is run. |

### Separate observed surface — Claude Desktop Code tab (not one of the six CLI/IDE target certifications)

The user-supplied BookNest evidence records a real Project Memory invocation and an independent same-host cold-start receiving-agent test in Claude Desktop's Code tab. The exact target archive `46471d1723b433589a06f3d0607e2db996238cc9` was subsequently installed into the in-scope `.claude/skills/project-memory/`: dry-run showed one intended replacement, the prior package was preserved as `.owct-backup`, installer verify returned OK, and all 12 file SHA-256 values matched. The authorized Fastify memory correction and preservation checks also passed. Model: Opus 4.5; OS: Windows 11 Pro 10.0.26300; exact desktop app version: Unknown.

**Observed result:** Claude Desktop Code-tab Project Memory invocation and same-host cold-start acceptance. This is historical evidence for that exact surface. The ongoing owner-approved real-agent test target is Claude Code; do not relabel the historical Desktop Code-tab run as a Claude Code CLI run. The earlier security-auditor boundary response is only observed safe behavior, not a formal skill-invocation pass.

### Portable-by-design compatibility contract

Project Memory is authored as one provider-neutral canonical Skill. Its core workflow must not depend on Claude-only commands, hidden conversation state, vendor-specific memory features, or unadvertised hooks. Each host must be able to:
1. Discover the canonical `SKILL.md` from its documented native skill directory.
2. Read the bundled relative reference files using ordinary project/file access available to that host.
3. Execute the same project-root resolution, evidence labeling, memory reconciliation, approval boundaries, and handoff acknowledgment workflow.
4. Continue safely when optional host capabilities (terminal, hooks, browser, network, background tasks) are unavailable; it must state the limitation rather than simulate success.
5. Keep project-specific memory in the target project's `.project-memory/` directory, independently of whether the Skill itself is installed globally or per-project.

This contract and installer-level tests are the basis for the Toolkit's six-host support and compatibility PASS. They do not represent six separately executed agent sessions. Behavioural test execution remains centralized on Claude Code; host-specific limitations are disclosed rather than assumed away.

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
