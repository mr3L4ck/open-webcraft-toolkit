# Tool Selection Record

**Project**: <project-name-or-path>
**Date**: YYYY-MM-DD
**Task**: <description of QA task>

## Discovered Project Context

- **Language/framework**: <e.g., Python/unittest, JavaScript/React>
- **Manifests**: <e.g., package.json, requirements.txt>
- **Lockfiles**: <e.g., package-lock.json, Pipfile.lock>
- **Existing runners**: <e.g., pytest, playwright, cypress>
- **Browser availability**: <Chromium/Firefox/WebKit status>
- **Dependencies**: <listed packages>

## Tool Selection

| Category | Tool | Selected | Justification |
|---|---|---|---|
| Browser E2E | Playwright | Yes | No established runner; preferred for new projects |
| Accessibility | axe-core | Yes | Integrated with Playwright |
| API regression | Schemathesis | No | No OpenAPI schema detected |
| Mutation testing | Stryker | No | Language/test runner compatibility not verified |
| Performance | Lighthouse CI | No | No config detected |
| Load testing | k6 | No | No script detected |

## Execution Results

- **Primary tool run**: <command> — exit <code>
- **Supporting tools run**: <commands> — exit codes
- **Artifacts**: <list of generated files>
- **Residual risks**: <any remaining limitations>

## Owner Authorization

- **Approved by**: <owner>
- **Date**: YYYY-MM-DD
- **Scope**: <exact scope of approved tool usage>
- **Prohibited**: <what must not be done>
---
*This record is retained for audit and release-quality purposes. Does not imply
the tools were executed unless explicitly run and inspected.*