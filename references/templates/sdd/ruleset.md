# Protecting the Default Branch (Owner Step)

Repository rulesets belong to the repository owner and are configured in GitHub Settings (never by an agent).

## Setup Steps (GitHub)

1. Open the repository on GitHub: **Settings -> Rules -> Rulesets -> New ruleset -> New branch ruleset**.
2. Name: `Protect main` (or your default branch). Enforcement status: **Active**.
3. Target branches: **Include default branch**.
4. Enable:
   - **Restrict deletions**
   - **Block force pushes**
   - **Require a pull request before merging** (required approvals: `0` for solo repos, `1+` for teams)
   - **Require status checks to pass** -> add required check: `check`
5. Save the ruleset.

## Counter-Test (Verify Enforcement Actually Works)

Do not assume a ruleset works until you prove both gates hold:

1. **Direct push blocked:** Attempt a direct push of a harmless commit to the default branch; GitHub must reject it.
2. **Red check blocks merge:** Open a test PR that intentionally breaks a test or spec validation; confirm the `check` status fails and the merge button is blocked. Close the test PR and delete the test branch afterwards.

If your repository plan does not support branch rulesets (for example, private repos on GitHub Free), note explicitly in `AGENTS.md` that CI is advisory rather than enforced.
