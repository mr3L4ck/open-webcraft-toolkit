# Open WebCraft Toolkit

**A free, open-source, provider-neutral toolkit of reusable AI skills and local automation for the complete website and web-app lifecycle.**

[![Validate toolkit](https://github.com/mr3L4ck/open-webcraft-toolkit/actions/workflows/validate.yml/badge.svg)](https://github.com/mr3L4ck/open-webcraft-toolkit/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Skills: 18](https://img.shields.io/badge/Skills-18-0ea5a4.svg)](skills/README.md)
[![Python: 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776ab.svg)](https://www.python.org/)

> **Project status:** v0.3.0 preview. Skills are structured instruction packages; local scripts provide narrowly scoped automation. Agent compatibility is tracked separately from installer tests and actual runtime evaluation.

## New here? Start without coding

You do not need programming experience or a terminal to try a skill. Open the [Beginner Start Guide](docs/START-HERE.md), choose a skill from the [catalog](skills/README.md), and copy its `SKILL.md` instructions into an AI agent you already use. The guide explains what the toolkit does, what it does not do, and how to start safely.

## Build better websites and web apps

The toolkit brings together modular AI Skills and local tools for the full product lifecycle—from discovery and architecture through implementation, launch, growth, and maintenance.

### 18 independent skills

| Lifecycle area | Skills |
|---|---|
| Product strategy | Product Naming, Competitor Intelligence, Brand Identity |
| Design and experience | AI Humanizer, UX and Accessibility Auditor |
| Architecture and engineering | Architecture Diagrams, Database and Backend Architect, API Documentation Engineer |
| Quality and security | Automated QA and Testing, Security Auditor, IP Protection Advisor |
| Growth and monetization | SEO and GEO Optimizer, Performance Optimizer, Analytics and Conversion Optimizer, SaaS Monetization Architect |
| Delivery and operations | DevOps and Deployment Engineer, Maintenance and Monitoring Engineer, Project Memory |

Each skill has its own `SKILL.md` and remains independently usable. Browse the [complete Skill Catalog](skills/README.md).

## Supported agent targets

- OpenAI Codex
- Anthropic Claude Code
- OpenCode
- Cursor
- Visual Studio Code (GitHub Copilot agent harness)
- Google Antigravity CLI

The canonical skill source remains `skills/<skill-id>/`. See [Agent Integrations](integrations/README.md). Target support does not imply every host version has been runtime-tested.

## Quick start

**Beginner:** use the [GitHub browser method](docs/START-HERE.md#option-a--use-github-in-your-browser-no-terminal).

**Automatic installation:** Python 3.11 or newer. The Skill Manager and validators use only the Python standard library. No third-party package, API key, paid model, network request, or hosted service is required by these local tools.

```bash
python scripts/skill_manager.py list
python scripts/skill_manager.py hosts
python scripts/skill_manager.py install --host codex antigravity-cli --skills project-memory --dry-run
```

Install all skills to chosen discovery directories:

```bash
python scripts/skill_manager.py install --host codex claude-code opencode --skills all
python scripts/skill_manager.py verify
```

Use `--scope user` for a user-level installation or `--project /path/to/project` for an existing project. Read the [Skill Manager guide](docs/skill-manager.md) before using `--overwrite` or uninstalling shared directories.

## Quality and evaluation

```bash
python scripts/validate_skills.py
python scripts/validate_skill_evals.py
python -m unittest discover -s tests -v
```

The validator checks portable metadata, package structure, and the toolkit authoring contract. Evaluation fixtures define positive and boundary scenarios for all 18 skills. Static validation does not execute an AI model or prove runtime behavior; see [Evaluation Scenarios](evals/README.md).

## Design principles

- **Free and provider-neutral:** no mandatory paid API, subscription, hosted service, or vendor lock-in.
- **Open source and community-driven:** anyone can inspect, use, suggest, and contribute improvements under the MIT license.
- **Beginner-friendly:** manual browser-based use is documented; terminal automation is optional.
- **Modular:** every skill can be used independently.
- **Composable:** combine only the skills relevant to a task.
- **Evidence-first:** separate verified facts, assumptions, and recommendations.
- **Safe by default:** preview changes, preserve user modifications, and gate destructive/production actions.
- **Portable:** keep canonical skills in one place and install through host-specific paths.
- **Honest compatibility:** distinguish documented, installer-tested, and runtime-tested behavior.

## Repository structure

```text
skills/                  18 canonical Agent Skill packages
orchestrator/            Multi-skill workflow contract
scripts/                 Skill Manager, validators, read-only preflight
tests/                   Standard-library regression tests
evals/                   Positive and boundary behavior scenarios
templates/               Portable project-memory templates
integrations/             Agent-specific paths and compatibility notes
docs/                     Beginner guide, architecture, installation, safety, authoring
.github/                  CI and community contribution templates
```

## Current capabilities and boundaries

- Skill Manager: list, preview, install, verify, and safely uninstall packages.
- Validator: check supported frontmatter, structure, and the authoring contract.
- Evaluation fixtures: positive and safety-boundary scenarios for every skill; model execution remains host-dependent.
- GitHub Actions: validate skills, fixtures, tests, and CLI behavior across Python versions and operating systems.
- The orchestrator is currently documented routing guidance, not an autonomous multi-agent runtime.
- Skills are instructions, not guaranteed capabilities. Browsing, editing, terminal, image, network, and deployment access depend on the host and its permissions.
- The toolkit itself is free; an AI agent, model, hosting provider, domain, or external service you independently choose may have its own price or limits.
- Security reviews do not prove an application bug-free or certify regulatory compliance.
- Domain availability is not trademark clearance.
- Browser-delivered frontend code is inspectable; secrets and privileged logic belong server-side.
- Installing skills does not install agents, select models, configure credentials, or grant permissions.

## Contributing

Contributions are welcome from non-developers too. Suggest skills, report confusing instructions, improve docs, or contribute code. Start with [CONTRIBUTING.md](CONTRIBUTING.md) and the [skill template](docs/skill-template.md). For security reporting, see [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).
