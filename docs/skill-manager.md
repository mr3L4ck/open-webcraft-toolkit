# Skill Manager

The Skill Manager installs the canonical `skills/<skill-id>/` packages into agent discovery folders. It uses Python's standard library only and does not download code or call a network service.

## Commands

```bash
python scripts/skill_manager.py list
python scripts/skill_manager.py hosts
python scripts/skill_manager.py install --host codex claude-code --skills all --dry-run
python scripts/skill_manager.py install --host codex claude-code --skills all
python scripts/skill_manager.py verify
python scripts/skill_manager.py uninstall --host codex
```

Use `--project /path/to/project` for an existing project directory. The default project target is the current directory. Use `--scope user` to install under your home directory.

## Host paths

| Host | Project path | User path |
|---|---|---|
| Codex | `.agents/skills` | `~/.agents/skills` |
| Claude Code | `.claude/skills` | `~/.claude/skills` |
| OpenCode | `.opencode/skills` | `~/.config/opencode/skills` |
| Cursor | `.cursor/skills` | `~/.cursor/skills` |
| VS Code (GitHub Copilot) | `.github/skills` | `~/.copilot/skills` |
| Antigravity CLI | `.agents/skills` | `~/.gemini/config/skills` |

These are documented target conventions, not proof of runtime compatibility. Host paths and discovery behavior can change. VS Code support here means the GitHub Copilot skill discovery convention, not every VS Code extension. Codex and Antigravity CLI share the project-level `.agents/skills` directory; the manifest tracks both host associations.

## Safety

- `--dry-run` previews without creating directories or writing the manifest.
- Existing differing skill folders are skipped by default.
- `--overwrite` backs up a differing folder to `.owct-backup` before replacing it; an existing backup blocks replacement.
- `.owct/installer-manifest.json` records managed paths, host associations, and content hashes.
- `verify` detects missing or modified managed skills.
- `uninstall` removes only unmodified managed folders. User-modified folders are preserved.
- Removing one host association preserves a shared folder while another host still uses it.
- Symlinked paths and symlinks inside skill packages are rejected.

The installer does not configure model providers, change agent permissions, install agent applications, or grant browser, terminal, filesystem, or deployment access. Installing a skill does not guarantee host discovery or invocation.
