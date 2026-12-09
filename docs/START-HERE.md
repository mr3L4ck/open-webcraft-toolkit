# Start here — no coding experience required

Welcome to Open WebCraft Toolkit. You do not need to be a developer to use the skills. You do need an AI agent application that can read project files; the toolkit does not replace that application or provide a hosted AI model.

## What this toolkit does

It gives you reusable, task-focused instructions (Skills) that help an AI agent plan, design, build, review, test, document, and maintain websites and web apps. You choose the task and the agent uses the relevant skill as guidance.

**It does not** automatically build an app by itself, provide free AI model access, host your website, buy a domain, or guarantee that an agent has browser/terminal/deployment tools. Those depend on the agent, your computer, and the services you choose.

## Choose the easiest way to start

### Option A — use GitHub in your browser (no terminal)

1. Open the [Skills catalog](../skills/README.md) and choose one skill for the task you want to do.
2. Open that skill's folder, then open `SKILL.md`.
3. Copy its instructions, or download the repository using GitHub's **Code → Download ZIP** option and extract it.
4. Open your project in an AI agent you already use.
5. Paste the skill instructions into the agent and describe your goal, constraints, and what you want it to deliver.
6. Ask the agent to inspect the existing project first and propose a plan before editing.

This manual method is useful when you only want one skill. You do not need Python or the Skill Manager.

### Option B — install skills automatically

If you are comfortable with a terminal and have Python 3.11+, use the [Skill Manager guide](skill-manager.md). It can preview, install, verify, and safely uninstall skills in supported agent discovery folders. Start with `--dry-run`; do not use overwrite or uninstall until you understand the target folder.

## A safe first prompt

Copy this into your AI agent and replace the brackets:

> Read the Open WebCraft Toolkit skill instructions I provide. My goal is [goal]. My experience level is [beginner/intermediate/advanced]. My budget is [budget]. First inspect my existing project and explain what you found in plain language. Do not change files yet. Give me a short plan, list anything you need me to decide, and explain any risks. Do not invent features, test results, or credentials.

## Which skill should I choose?

- Starting a new product idea: Product Naming, Competitor Intelligence, Brand Identity.
- Planning the technical structure: Architecture Diagrams, Database & Backend Architect.
- Improving screens and usability: AI Humanizer, UX & Accessibility Auditor.
- Finding bugs and improving safety: Automated QA & Testing, Security Auditor.
- Making a site faster or easier to discover: Performance Optimizer, SEO & GEO Optimizer.
- Preparing launch and maintenance: DevOps & Deployment Engineer, Maintenance & Monitoring Engineer.
- Understanding an API: API Documentation Engineer.
- Remembering project decisions: Project Memory.

Browse the [complete catalog](../skills/README.md). Start with one skill; you do not need to run all eighteen.

## Free and privacy-conscious use

- The toolkit source, skills, templates, and local scripts are open source under the repository's MIT license.
- The Skill Manager and validators use Python's standard library; they do not require a paid API or hosted service.
- An AI agent or model may have its own pricing, account, usage limits, and terms. The toolkit cannot make a paid host free.
- Never paste passwords, API keys, private keys, payment data, or real customer secrets into a skill prompt or public issue.
- Use synthetic data when testing.

## Need help?

Read [installation](installation.md), [safety](safety.md), and [contributing](../CONTRIBUTING.md). If something is unclear, open a GitHub Discussion or issue with a minimal, non-sensitive example.
