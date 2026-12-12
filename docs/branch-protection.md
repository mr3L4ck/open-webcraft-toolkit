# Protecting the default branch

Use a repository ruleset to protect `main` while keeping the repository public and welcoming contributions.

1. Open **Settings → Rules → Rulesets**.
2. Click **New ruleset → New branch ruleset**.
3. Name it `Protect main`.
4. Set **Enforcement status** to **Active** (not Evaluate or Disabled).
5. Under **Target branches**, click **Add target** and choose **Include default branch**. Confirm the target shown is `main`.
6. Under **Rules**, enable:
   - **Require a pull request before merging**.
   - **Block force pushes**.
   - **Restrict deletions**.
   - **Require status checks to pass**. After the updated workflow has completed once, add the required check named **Validate toolkit / Required CI gate**. This single gate fails unless Ubuntu and Windows jobs on Python 3.11–3.14 and the macOS job on Python 3.13 all pass.
7. For the approval count, choose **0** if you are the sole maintainer and will review your own PRs; choose **1** only when another maintainer can approve them. Keep the pull-request requirement enabled either way.
8. Leave **Restrict updates** off unless you deliberately want to restrict who can push branches. Do not add public contributors to a bypass list.
9. Save the ruleset and confirm it appears in the Rulesets list with **Active** status and target `main`.

This ruleset protects only the default branch. Contributors can still fork the repository, open issues, and submit pull requests.

The connected GitHub app currently cannot read or write repository administration settings (the API returns 403 for branch-protection endpoints). You can create this ruleset as the repository owner. No access token or secret should be shared in chat.
