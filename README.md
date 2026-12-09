# Open WebCraft Toolkit

**A modular, open-source AI skills + automation toolkit for improving, auditing, and documenting websites and web applications.**

> Status: early scaffold (`0.2.0`). Skills provide guidance and workflows; automation scripts perform limited, local checks. No tool can guarantee that a website is bug-free, secure, or impossible to copy.

## Core capabilities (18 skills)

1. **AI Humanizer** — review UI quality, remove generic patterns, and improve usability without blindly rewriting the product.
2. **Security Auditor** — run safe, local checks and guide a permission-based security review.
3. **Brand Identity** — develop distinctive visual identity concepts and implementation guidance.
4. **Product Naming** — generate and screen names; domain and trademark checks require current external sources.
5. **Competitor Intelligence** — analyze public product information and authentic customer feedback with source tracking.
6. **IP Protection Advisor** — identify exposed secrets and recommend server-side protection; browser-delivered code cannot be made fully secret.
7. **Architecture Diagrams** — create Mermaid diagrams from verified project structure and requirements.
8. **Project Memory** — maintain portable, human-readable project context and decision records.
9. **UX & Accessibility Auditor** — usability, keyboard, semantic, and WCAG-oriented review.
10. **Automated QA & Testing** — risk-based unit, integration, end-to-end, and regression testing.
11. **SEO & GEO Optimizer** — technical SEO, structured data, indexing, and discoverability.
12. **Performance Optimizer** — Core Web Vitals, bundle, rendering, and asset optimization.
13. **Database & Backend Architect** — schemas, APIs, migrations, indexing, and data access.
14. **DevOps & Deployment Engineer** — CI/CD, environments, releases, and rollback planning.
15. **Analytics & Conversion Optimizer** — event design, funnels, and experiment planning.
16. **SaaS & Monetization Architect** — pricing, entitlements, subscription lifecycle, and billing design.
17. **API & Documentation Engineer** — OpenAPI specifications and developer documentation.
18. **Maintenance & Monitoring Engineer** — uptime, errors, backups, dependency updates, and incident response.

## Design principles

- **Modular:** each skill can be invoked independently.
- **Composable:** the orchestrator can coordinate several skills in a controlled sequence.
- **Portable:** skills use the Agent Skills `SKILL.md` convention; adapters may be added for agent-specific discovery paths.
- **Evidence-first:** distinguish observed facts, assumptions, and recommendations.
- **Safe by default:** inspect before editing; request approval before destructive, production, network, or externally visible actions.
- **No fake certainty:** report test coverage and limitations honestly.

## Quick start

1. Open this repository in a supported coding agent.
2. Ask it to read `AGENTS.md` and the relevant `skills/<skill-name>/SKILL.md`.
3. Run the local validator:

   ```bash
   python scripts/validate_skills.py
   ```

4. Run the read-only project preflight:

   ```bash
   python scripts/project_preflight.py /path/to/your/project
   ```

5. Copy `templates/project-memory/` into your project as `.project-memory/` if you want portable project memory.

See [Installation](docs/installation.md), [Architecture](docs/architecture.md), and [Safety](docs/safety.md).

## Repository map

```text
skills/             18 independent agent skills
orchestrator/       Multi-skill workflow and routing rules
scripts/            Local validation and read-only automation
templates/          Portable project-memory and report templates
integrations/       Agent-specific installation notes
docs/               Architecture, setup, safety, contribution guides
.github/workflows/  CI validation
```

## Full product lifecycle

The toolkit is designed to support discovery, naming, brand direction, architecture, UX, implementation review, testing, security, SEO, performance, deployment planning, monetization, analytics, documentation, and ongoing maintenance. It does not replace hosting providers, payment processors, legal review, human QA, or incident responders.

## Important limitations

- A skill is an instruction package, not a magical capability. Its ability to browse, run tests, edit files, or inspect a repository depends on the host agent and its enabled tools.
- Security checks are not a penetration test and do not certify compliance.
- Public review research must cite URLs, dates, and exact source context; never invent reviews.
- Domain availability is not trademark clearance.
- Frontend source delivered to a browser can be inspected. Keep secrets and sensitive business logic server-side.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please report security issues privately as described in [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).
