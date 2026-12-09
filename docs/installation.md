# Installation

## Option 1: use a skill directly

Copy the required `skills/<skill-name>/` folder into the skill discovery directory supported by your AI coding agent. The exact directory and activation behavior differ by agent and version; consult that agent's current documentation.

## Option 2: use the repository as project guidance

Open the repository in your coding agent and ask it to read `AGENTS.md`, then the skill you want to use.

## Option 3: use the automation scripts

Python 3.9+ is recommended. The scripts use only the Python standard library.

```bash
python scripts/validate_skills.py
python scripts/project_preflight.py /path/to/project
```

The preflight is read-only. It reports basic repository indicators and does not run package managers, install dependencies, contact a server, or modify files.

## Agent compatibility

The canonical skill format is intended to be portable, but support for discovery, invocation, frontmatter fields, and tool access varies. See `integrations/README.md`. Do not assume that installing a skill grants browser, terminal, image-generation, or security-scanner access.
