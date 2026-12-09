# Start here — no coding experience required

You do not need to be a developer or use a terminal to start. You do need an AI agent application that can read project files; this toolkit does not provide a hosted AI model.

## What this toolkit does

It provides reusable instructions (Skills) for planning, designing, building, reviewing, testing, documenting, and maintaining websites and web apps.

It does not automatically build an app by itself, provide free AI model access, host your website, or guarantee browser/terminal/deployment access. Those depend on your chosen agent, computer, and services.

## Start in your browser

1. Open the [Skills catalog](../skills/README.md).
2. Choose a skill and open its SKILL.md.
3. Copy the instructions, or download the repository using GitHub's **Code → Download ZIP** option.
4. Open your project in an AI agent you already use.
5. Paste the skill instructions and describe your goal.
6. Ask the agent to inspect the project and explain its plan before editing.

### Use multiple or all 18 skills without a terminal

Copy [orchestrator/START-PROMPT.md](../orchestrator/START-PROMPT.md) into your agent. Choose ONE, SELECTED, or ALL and choose sequential or combined mode. The agent will be instructed to inspect your project, respect dependencies, and report actual results.

## Automatic installation

If you are comfortable with a terminal and have Python 3.11+, use [Skill Manager](skill-manager.md). Start with \`--dry-run\`.

## Which skill should I choose?

- Product idea: Product Naming, Competitor Intelligence, Brand Identity.
- Technical structure: Architecture Diagrams, Database & Backend Architect.
- Screens and usability: AI Humanizer, UX & Accessibility Auditor.
- Bugs and security: Automated QA & Testing, Security Auditor, IP Protection.
- Speed and discoverability: Performance Optimizer, SEO & GEO Optimizer.
- Launch and operations: DevOps & Deployment, Maintenance & Monitoring.
- API references: API Documentation Engineer.
- Project decisions: Project Memory.

## Free and privacy-conscious use

- Toolkit source, skills, templates, and local scripts are MIT-licensed open source.
- Local tools use Python's standard library; no paid API or hosted service is required.
- Your agent/model may have separate pricing, account requirements, usage limits, and terms.
- Never paste passwords, API keys, private keys, payment details, or real customer secrets into prompts or public issues.
- Use synthetic data when testing.

Read [installation](installation.md), [safety](safety.md), and [contributing](../CONTRIBUTING.md). Report problems with minimal, non-sensitive examples.
