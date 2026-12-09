# Open WebCraft Toolkit

**A free, open-source, provider-neutral toolkit of reusable AI skills and local automation for the complete website and web-app lifecycle.**

[![Validate toolkit](https://github.com/mr3L4ck/open-webcraft-toolkit/actions/workflows/validate.yml/badge.svg)](https://github.com/mr3L4ck/open-webcraft-toolkit/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Skills: 18](https://img.shields.io/badge/Skills-18-0ea5a4.svg)](skills/README.md)
[![Python: 3.11+](https://img.shields.io/badge/Python-3.9%2B-3776ab.svg)](https://www.python.org/)

> **Project status:** v0.3.0 preview. The toolkit is actively evolving. Skill packages provide structured agent instructions; local scripts provide narrowly scoped automation. Agent compatibility is tracked separately from installer tests and actual runtime tests.

## Build better websites and web apps

Open WebCraft Toolkit brings together a modular set of AI Skills and local tools for the full product lifecycle—from early product discovery through engineering, launch, growth, and maintenance.

### 18 independent skills

| Lifecycle area | Skills |
|---|---|
| Product strategy | Product Naming, Competitor Intelligence, Brand Identity |
| Design and experience | AI Humanizer, UX & Accessibility Auditor |
| Architecture and engineering | Architecture Diagrams, Database & Backend Architect, API & Documentation Engineer |
| Quality and security | Automated QA & Testing, Security Auditor, IP Protection Advisor |
| Growth and monetization | SEO & GEO Optimizer, Performance Optimizer, Analytics & Conversion Optimizer, SaaS & Monetization Architect |
| Delivery and operations | DevOps & Deployment Engineer, Maintenance & Monitoring Engineer, Project Memory |

Every skill has its own `SKILL.md` and can be used independently. Relevant skills can also be combined through the documented orchestration workflow.

Browse the [complete Skill Catalog](skills/README.md).

## Supported agent targets

The Skill Manager provides installation targets for:

- OpenAI Codex
- Anthropic Claude Code
- OpenCode
- Cursor
- Visual Studio Code (GitHub Copilot agent harness)
- Google Antigravity CLI

The canonical skill source remains `skills/<skill-id>/SKILL.md`. Host-specific discovery paths and compatibility directories are documented in [Agent Integrations](integrations/README.md). These targets do not imply that every host version has been runtime-tested.

## Quick start

**Requirements:** Python 3.11 or newer. No third-party Python package, API key, paid model, network request, or hosted service is required by the local Skill Manager.

List the available skills and supported host targets:

```bash
python scripts/skill_manager.py list
python scripts/skill_manager.py hosts
```

Preview a project-level installation before making any changes:

```bash
python scripts/skill_manager.py install --host codex antigravity-cli --skills project-memory --dry-run
```

Install all skills into selected agent discovery directories:

```bash
python scripts/skill_manager.py install --host codex claude-code opencode --skills all
```

Verify installed packages or safely remove toolkit-managed packages:

```bash
python scripts/skill_manager.py verify
python scripts/skill_manager.py uninstall --host codex
```

Use `--scope user` for a user-level installation, or `--project /path/to/project` to select an existing project directory. Review the [Skill Manager guide](docs/skill-manager.md) before using `--overwrite` or uninstalling shared directories.

## Design principles

- **Free and provider-neutral:** no mandatory paid API, subscription, hosted service, or vendor lock-in.
- **Modular:** every skill can be invoked independently.
- **Composable:** combine only the skills relevant to a task.
- **Evidence-first:** separate verified observations, assumptions, and recommendations.
- **Safe by default:** preview changes, preserve user modifications, and gate destructive or production actions.
- **Portable:** keep canonical skill content in one place and install through documented host-specific paths.
- **Honest compatibility:** distinguish documented paths, installer-tested behavior, and runtime-tested behavior.

## Repository structure

```text
skills/                  18 canonical Agent Skill packages
orchestrator/            Multi-skill routing and workflow contract
scripts/                 Skill Manager, skill validator, read-only preflight
tests/                   Standard-library regression tests
templates/               Portable project-memory templates
integrations/             Agent-specific paths and compatibility notes
docs/                     Architecture, installation, safety, and usage
.github/workflows/        Continuous integration
```

## Current capabilities and boundaries

- The Skill Manager supports listing, previewing, installing, verifying, and safely uninstalling skill packages.
- The validator checks skill identifiers, frontmatter, description limits, and package structure.
- GitHub Actions runs the validation and test suite across supported Python versions and Linux, Windows, and macOS.
- The orchestrator is currently a documented workflow contract, not a background daemon or autonomous runtime.
- A skill is an instruction package, not a guaranteed capability. Browsing, editing, terminal, image, network, and deployment abilities depend on the host and its permissions.
- Security reviews do not prove an application is bug-free or certify regulatory compliance.
- Domain availability is not trademark clearance.
- Browser-delivered frontend code can be inspected; secrets and sensitive business logic belong server-side.
- Installing a skill does not install an agent application, select a model, configure credentials, or grant permissions.

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and the skill authoring guidance before submitting changes. Report security vulnerabilities privately as described in [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).
