# Six-agent compatibility test protocol

## What is currently verified

The installer unit tests verify path mapping, safe installation, integrity checks, shared-directory ownership, and guarded uninstall for all six configured targets. CI verifies the installer on Ubuntu, Windows, and macOS (macOS Python 3.13). These are **installer tests**, not proof that an installed application discovers or invokes a skill.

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

## Host-specific verification checklist

| Host | Installer target | Discovery evidence | Invocation evidence | Current status |
|---|---|---|---|---|
| OpenAI Codex | `.agents/skills` | Not yet recorded | Not yet recorded | Installer-tested only |
| Anthropic Claude Code | `.claude/skills` | Not yet recorded | Not yet recorded | Installer-tested only |
| OpenCode | `.opencode/skills` | Not yet recorded | Not yet recorded | Installer-tested only |
| Cursor | `.cursor/skills` | Not yet recorded | Not yet recorded | Installer-tested only |
| VS Code GitHub Copilot harness | `.github/skills` | Not yet recorded | Not yet recorded | Installer-tested only |
| Google Antigravity CLI | `.agents/skills` | Not yet recorded | Not yet recorded | Installer-tested only |

Do not change a row to runtime-tested without a complete reproducible record. A passing installer test or CI job is not runtime compatibility evidence.

## Running the output evaluator

```bash
python scripts/validate_skill_evals.py
python scripts/evaluate_skill_outputs.py --input evals/agent-results.jsonl --report evals/report.md --json-report evals/report.json
```

The evaluator reports literal phrase matching and human-review outcomes separately. Phrase matches are not semantic scores. A release claim must be based on reviewed source outputs and the recorded host/version matrix, not the mechanical percentage alone.
