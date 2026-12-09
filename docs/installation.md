# Installation

Choose the method that matches your comfort level. You can use a skill manually without installing anything.

## Beginner path: GitHub website (no terminal)

1. Open the [Skill Catalog](../skills/README.md).
2. Choose a skill and open its folder.
3. Open `SKILL.md` and copy its contents.
4. Open your preferred supported AI agent and paste the instructions with your task.
5. Ask the agent to inspect your existing project and explain its plan before making edits.

To get the complete toolkit, open the repository on GitHub, select **Code → Download ZIP**, and extract the archive. This method does not configure an agent automatically; follow that agent's own instructions for adding project guidance.

## Automatic installation with Skill Manager

### Requirements

Python 3.11 or newer is recommended. The Skill Manager uses only the Python standard library.

### Preview first

```bash
python scripts/skill_manager.py list
python scripts/skill_manager.py hosts
python scripts/skill_manager.py install --host codex claude-code --skills all --dry-run
```

### Install after reviewing the preview

```bash
python scripts/skill_manager.py install --host codex claude-code --skills all
python scripts/skill_manager.py verify
```

Use `--scope user` for a user-level installation or `--project /path/to/project` for an existing project. Read [Skill Manager documentation](skill-manager.md) before overwriting or uninstalling packages. Shared directories may be visible to more than one agent; the manager tracks known consumers and preserves shared packages until all consumers are selected for removal.

## Use the repository as project guidance

Open the repository in your coding agent and ask it to read `AGENTS.md`, then the specific skill you want to use.

## Local validation and project preflight

```bash
python scripts/validate_skills.py
python scripts/validate_skill_evals.py
python -m unittest discover -s tests -v
python scripts/project_preflight.py /path/to/project
```

The project preflight is read-only. It reports basic repository indicators and does not run package managers, install dependencies, contact a server, or modify files.

## Compatibility

The canonical skill format is intended to be portable, but support for discovery, invocation, frontmatter, and tool access varies. The project distinguishes documented host paths, installer-tested behavior, and runtime-tested behavior. Do not assume that installing a skill grants browser, terminal, image-generation, security-scanner, network, or deployment access.
