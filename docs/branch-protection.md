# Protecting the default branch

Branch protection is a repository-owner setting and must be enabled in GitHub.

1. Open **Settings → Rules → Rulesets** (or **Branches → Add branch protection rule**).
2. Target branch name: \`main\`.
3. Require a pull request before merging. For a solo-maintained project, one approval may be impractical; retain the PR requirement and use your own review checklist.
4. Require status checks to pass before merging. Select the check name **Validate toolkit / Python 3.13 · ubuntu-latest** only after it has appeared in a completed run on the current workflow. Prefer requiring the full matrix only if acceptable for contributor wait time.
5. Require branches to be up to date before merging when using required checks.
6. Block force pushes and branch deletion.
7. Restrict direct pushes to trusted maintainers if your plan/settings support it.
8. Save the ruleset and verify GitHub displays it as active.

The GitHub connector used by this maintenance session cannot read or change branch-protection settings (API returns 403). The repository was previously observed with protection disabled. Do not claim this setting is active until the owner verifies it in GitHub Settings.

For a public open-source project, keep issue and pull-request contribution access open while protecting only the default branch. Contributors should use feature branches and PRs.
