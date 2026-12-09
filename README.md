# Open WebCraft Toolkit

**A free, open-source, provider-neutral toolkit of reusable AI skills and local automation for the complete website and web-app lifecycle.**

> Development status: v0.3.0 preview. This project is actively evolving. Skills provide structured guidance; local scripts perform narrowly scoped automation. Runtime compatibility must be verified per agent and version.

## What it helps with

Open WebCraft Toolkit brings reusable workflows for product discovery, branding, architecture, implementation review, quality, security, SEO, performance, deployment, monetization, documentation, and ongoing maintenance.

### 18 independent skills

| Area | Skills |
|---|---|
| Product & discovery | Product Naming, Competitor Intelligence, Brand Identity |
| Design & experience | AI Humanizer, UX & Accessibility Auditor |
| Architecture & engineering | Architecture Diagrams, Database & Backend Architect, API & Documentation Engineer |
| Quality & protection | Automated QA & Testing, Security Auditor, IP Protection Advisor |
| Growth & business | SEO & GEO Optimizer, Performance Optimizer, Analytics & Conversion Optimizer, SaaS & Monetization Architect |
| Delivery & operations | DevOps & Deployment Engineer, Maintenance & Monitoring Engineer, Project Memory |

See the complete [Skill Catalog](skills/README.md).

## Supported agent targets

The toolkit provides installation targets for:

- Codex
- Claude Code
- OpenCode
- Cursor
- VS Code (GitHub Copilot skill discovery)
- Antigravity CLI

The canonical skill source remains `skills/<skill-id>/SKILL.md`. Host paths and discovery behavior vary by product/version. These targets are not a claim of runtime testing; see [integration compatibility notes](integrations/README.md).

## Quick start

Requirements: Python 3.9+; no third-party Python packages and no API key required for the local installer.

List skills and host paths:

```bash
python scripts/skill_manager.py list
python scripts/skill_manager.py hosts
```

Preview installing one skill for Codex and Antigravity CLI in the current project:

```bash
python scripts/skill_manager.py install --host codex antigravity-cli --skills project-memory --dry-run
```

Install all skills for selected agents:

```bash
python scripts/skill_manager.py install --host codex claude-code opencode --skills all
```

Verify or safely uninstall:

```bash
python scripts/skill_manager.py verify
python scripts/skill_manager.py uninstall --host codex
```

Use `--scope user` for user-level installation or `--project /path/to/project` to choose an existing project directory. Read [Skill Manager documentation](docs/skill-manager.md) before using `--overwrite` or uninstalling.

## Design principles

- **Free and provider-neutral:** no mandatory paid API, subscription, hosted service, or vendor lock-in.
- **Modular:** invoke each skill independently.
- **Composable:** combine relevant skills through a documented workflow.
- **Evidence-first:** distinguish verified facts, assumptions, and recommendations.
- **Safe by default:** inspect before editing; seek approval before destructive, production, externally visible, or out-of-scope actions.
- **Portable:** keep canonical skill content in one place and use documented host-specific discovery paths.
- **Honest compatibility:** distinguish documented paths, installer tests, and actual runtime tests.

## Repository map

```text
skills/                 18 canonical skill packages
orchestrator/           Multi-skill workflow and routing rules
scripts/                Skill Manager, validator, read-only preflight
tests/                  Standard-library unit tests
templates/              Portable project-memory templates
integrations/            Agent-specific installation and compatibility notes
docs/                    Architecture, safety, setup, Skill Manager
.github/workflows/       Continuous integration
```

## Important limitations

- A skill is an instruction package, not a magical capability. Browsing, editing, terminal, image, and deployment abilities depend on the host agent and its permissions.
- The orchestrator is currently a documented workflow, not a background daemon or autonomous runtime.
- Security checks are not penetration tests and do not certify compliance.
- Domain availability is not trademark clearance.
- Browser-delivered frontend code can be inspected; keep secrets and sensitive business logic server-side.
- The installer does not install agent applications, configure models, or grant permissions.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).
