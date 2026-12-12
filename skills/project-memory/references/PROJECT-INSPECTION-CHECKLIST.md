# Project Inspection Checklist

Use this checklist to make project discovery consistent without recursively reading or copying the entire repository.

## 1. Project boundary
- [ ] Confirm requested folder and actual repository root.
- [ ] Check Git root, branch, commit, and pre-existing working-tree changes when available.
- [ ] Check for a monorepo/workspace and identify the relevant app/package boundary.
- [ ] If more than one root is plausible, stop before writing and ask.
- [ ] Identify mode: existing project, greenfield, resume, incremental maintenance, read-only audit, or handoff.

## 2. Product and owner intent
- [ ] README, product brief, acceptance criteria, roadmap, owner notes.
- [ ] Primary users, buyers, roles, jobs, and important journeys.
- [ ] Included/excluded scope and release phase.
- [ ] Budget, platform, accessibility, privacy, and tool constraints.
- [ ] Separate owner-stated goals from implemented functionality.

## 3. Technology and repository
- [ ] Root/workspace manifests and lockfiles.
- [ ] Runtime/toolchain declarations and relevant scripts.
- [ ] Frameworks, language, package manager, build/test/lint/typecheck commands.
- [ ] Application entry points and representative route/component folders.
- [ ] Environment variable names/config shape only; never read/copy secret values.
- [ ] Record commands as Not run until executed and inspected.

## 4. Application behavior and architecture
- [ ] Frontend routes, screens, shared components, state/data fetching, and forms.
- [ ] Backend services, route registration, middleware, validation, jobs, and errors.
- [ ] APIs, request/response schemas, status/error conventions, and auth requirements.
- [ ] Data entities, stores, relationships, ownership, constraints, retention, and migration path.
- [ ] External integrations and failure behavior.
- [ ] Deployment/runtime/environment boundaries when evidence exists.
- [ ] Use small diagrams only when they clarify an evidenced system question.

## 5. Security and trust boundaries
- [ ] Authentication and session/token handling.
- [ ] Server-side authorization, roles, resource ownership, and tenant isolation.
- [ ] Input validation, output encoding, uploads, and external request boundaries.
- [ ] Secret management, logs/redaction, dependency/build posture, production access.
- [ ] Distinguish controls verified in source/tests from controls described by the owner.
- [ ] Do not infer server authorization from UI filtering, URL parameters, or workspace IDs.

## 6. Quality and operations
- [ ] Test files, fixtures, runner configuration, CI, and recent results.
- [ ] Build, lint, typecheck, and local development scripts.
- [ ] Deployment manifests, health checks, logging, monitoring, backup, recovery.
- [ ] For checks actually run, capture environment, exact command, date, exit code, scope, and limits.
- [ ] Do not install dependencies, run migrations, mutate production, or contact external services without authorization.

## 7. Memory reconciliation
- [ ] Read all existing .project-memory/ files and local extensions.
- [ ] Detect owner customization, comments, custom structure, and uncommitted edits.
- [ ] Compare old memory claims with current implementation evidence.
- [ ] Label Verified, Owner-stated, Observed, Accepted, Proposed, Assumption, Unknown, and Stale/Superseded correctly.
- [ ] Preserve decision history; do not invent migration dates or decision owners.
- [ ] Identify information that must not be stored because it is sensitive or public-repository internal data.

## 8. Write and verify
- [ ] Confirm initialization/update is authorized; honor read-only mode.
- [ ] Use templates only for missing files; never overwrite existing custom files with a template.
- [ ] Update only affected memory files/sections.
- [ ] Re-read changed files and inspect the diff.
- [ ] Confirm no secrets or customer data were copied.
- [ ] Report changed/preserved/untouched files, gaps, and one next safe action.
