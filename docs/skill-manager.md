# Skill Manager

The Skill Manager installs canonical `skills/<skill-id>/` packages into supported agent discovery directories. It uses the Python standard library, works offline, and never downloads or executes skill code.

## Requirements

- Python 3.11 or newer.
- Run from the toolkit repository.
- The target project directory must already exist.
- No API key, paid model, network access, or third-party package is required.

## Commands

List skills and supported agent targets:

```bash
python scripts/skill_manager.py list
python scripts/skill_manager.py hosts
```

Preview a project-level install:

```bash
python scripts/skill_manager.py install --host codex claude-code --skills all --dry-run
```

Install selected skills or all skills:

```bash
python scripts/skill_manager.py install --host codex claude-code --skills security-auditor project-memory
python scripts/skill_manager.py install --host codex claude-code opencode cursor vscode antigravity-cli --skills all
```

Verify or uninstall:

```bash
python scripts/skill_manager.py verify
python scripts/skill_manager.py uninstall --host codex
```

Use `--scope user` to target the current user's home directory, or `--project /path/to/project` to select an existing project directory. The default project target is the current working directory. The `--project` argument is ignored in user scope.

## Primary installation paths

| Agent target | Project path | User path |
|---|---|---|
| Codex | `.agents/skills` | `~/.agents/skills` |
| Claude Code | `.claude/skills` | `~/.claude/skills` |
| OpenCode | `.opencode/skills` | `~/.config/opencode/skills` |
| Cursor | `.cursor/skills` | `~/.cursor/skills` |
| VS Code (Copilot harness) | `.github/skills` | `~/.copilot/skills` |
| Antigravity CLI | `.agents/skills` | `~/.gemini/config/skills` |

These are the Skill Manager's primary destinations. Compatibility paths are also read by some agents.

## Shared discovery directories and uninstall

A shared directory can be discovered by more than one host, even when the install command names only one host. The manifest records all known consumers so the manager does not accidentally remove a package still visible to another supported host.

| Directory | Project consumers tracked | User consumers tracked |
|---|---|---|
| `.agents/skills` | Codex, OpenCode, Cursor, Antigravity CLI | Codex, OpenCode, Cursor |
| `.claude/skills` | Claude Code, Cursor, OpenCode | Claude Code, Cursor, OpenCode |
| `.github/skills` | VS Code Copilot harness | VS Code Copilot harness |

Because a shared directory is physically visible to all listed consumers, a host-specific uninstall request retains the package until every recorded consumer is included in the same request. For example:

```bash
python scripts/skill_manager.py uninstall --host codex
# If the package is shared, it is retained.

python scripts/skill_manager.py uninstall --host codex opencode cursor antigravity-cli
# Removes a project .agents/skills package only when all recorded consumers are selected.
```

The user-level shared directory has a different consumer set; check the manifest and host table before uninstalling.

## Safety and ownership

- `--dry-run` does not create directories, copy files, create backups, or write the manifest.
- Existing different skill directories are skipped by default.
- `--overwrite` stages the replacement, verifies its digest, and preserves the previous destination as `<skill>.owct-backup`. An existing backup blocks replacement.
- The manifest lives at `.owct/installer-manifest.json` and is written atomically.
- Manifest entries contain relative paths, known discovery consumers, and SHA-256 hashes—never credentials.
- `verify` reports missing or modified managed packages and returns a non-zero exit code when problems are found.
- `uninstall` removes only unchanged packages managed by this tool. Modified content is preserved for review.
- Symlinked destination components, symlinks inside skill packages, path traversal, and non-regular package files are rejected.
- Avoid running concurrent install or uninstall operations against the same target directory.

## Recovery and limitations

If the manifest is malformed or unsupported, the manager stops rather than guessing ownership. Backups created by `--overwrite` are retained intentionally. **There is no user-facing rollback command yet.** A manual file-only restore is not a complete managed rollback: the manifest still contains the replacement package's hash, so `verify` will report the restored package as `MODIFIED`. Do not treat a file restore as complete until the package and matching manifest metadata have both been safely restored. This limitation is tracked in the [product vision and release requirements](product-vision.md).

The manager does not install agent applications, select models, configure provider credentials, change host permissions, or grant browser, terminal, filesystem, image, network, or deployment capabilities. Installation does not guarantee discovery or invocation in every agent version. Confirm that the target application sees and can invoke the skill after installing.
