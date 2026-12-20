---
name: pm-ship
description: Path A delivery - take a built and verified OpenSpec Change live through the repo's CI gate. Syncs delta specs into main specs with deterministic completeness verification, archives the change, asks for push and merge go-aheads in plain language without git jargon, respects the repo's merge and deploy profile, verifies live, and closes the Story in the tracker.
---

# PM Ship (Path A: Archive, Gate, Go Live)

Takes a change built and verified by `pm-build` all the way to production and closes the traceability loop.

## Before You Start

1. Resolve the Product Repo root and verify OpenSpec resolves cleanly:
   ```bash
   python ../../scripts/sdd_run.py --root "<repo>" --check-root
   ```
   Run every repo command through `sdd_run.py --root "<repo>" -- ...`. Never `cd` into the product repo.
2. Read the Product Repo's **`AGENTS.md`** (Repo Profile: `MERGE_STRATEGY`, `DEPLOY_MODEL`, `LIVE_VERIFICATION`, `OWNER_GATES`, `TEST_COMMAND`).
3. Verify readiness:
   - All automated tasks in `tasks.md` are checked off (plain non-checkbox lines under `## Owner Gates` do not block archiving; Steps 4 and 5 handle them)
   - Full test suite passes and `sdd_check_parity.py` passes
   - Independent verification from `pm-build` has run and all CRITICAL items are resolved
   - If any task or CRITICAL item is open, stop and point back to `pm-build`.

## Workflow

### 1. Sync Main Specs, Verify Deterministically, and Archive
Do not ask the product owner technical OpenSpec sync questions ("Should I sync main specs?"); updating main specs to reflect the shipped change is mandatory. Report the result in one line.
1. Apply every `ADDED`, `MODIFIED`, and `REMOVED` requirement from `<repo>/openspec/changes/<name>/specs/` into `<repo>/openspec/specs/<capability>/spec.md`.
2. **Run the deterministic sync verification script BEFORE moving the change to archive:**
   ```bash
   python ../../scripts/sdd_check_sync.py --change "<repo>/openspec/changes/<name>" --specs "<repo>/openspec/specs" --json
   ```
   **Hard stop if exit code != 0.** A truncated or altered main spec fails here even if schema validation would pass. Fix any mismatch until `ok: true`.
3. Move `<repo>/openspec/changes/<name>` into `<repo>/openspec/changes/archive/[YYYY-MM-DD]-<name>/`.
4. Run both gates via `sdd_run.py`:
   - `openspec validate --all --strict`
   - `{{TEST_COMMAND}}`
5. Commit locally: `Archive: <summary> (<STORY-KEY>)`.

### 2. Push & Open Pull Request (Explicit Plain-Language Go-Ahead #1)
Ask the owner in chat for go-ahead using **plain product language (zero git jargon)**. State what happens (the finished change will be uploaded for automated CI verification), what they will see (a review link with the test check), and that **nothing goes live yet**. Do not ask about technical step ordering.
After explicit yes:
- Push the feature branch and open the PR via `sdd_run.py`:
  - **Title:** `<summary> (<STORY-KEY>)`
  - **Body:** Why (Story key + parent Epic key; include tracker URL only if PR readers have access), user-visible changes, requirement & scenario counts, test + parity + sync verification summary, and what was not verified.

### 3. Wait for CI Gate (Blocking)
Wait for the required CI check (`check`) with a single blocking command (e.g. `gh run watch <id> --exit-status` via `sdd_run.py`); do not poll in a loop.
- If CI fails: diagnose and fix on the branch with a `Code:` commit and re-run. If fixing requires changing specified behavior, **stop** and take it back through `pm-spec`. Never bypass a red check.

### 4. Pre-Merge Owner Gates & Merge (Explicit Plain-Language Go-Ahead #2)
1. Check `AGENTS.md -> Owner Gates` and `tasks.md -> ## Owner Gates` for any **pre-merge** owner action (for example, a manual data backup). State each one clearly and wait until the owner confirms it is done.
2. Ask for **separate explicit go-ahead to merge** in plain language. State clearly whether merging puts the change **live immediately** (per `DEPLOY_MODEL`) or into staging/release queue. An earlier push approval or general comment never counts as merge approval.
3. Merge using the repo's configured `MERGE_STRATEGY` from `AGENTS.md` (`--squash`, `--merge`, or `--rebase`) and delete the merged branch.

### 5. Live Verification & Post-Merge Owner Choice
1. Verify deployment per `AGENTS.md -> Live verification` (wait for deploy completion, bypass caches, confirm live behavior, check console/logs).
2. If `tasks.md -> ## Owner Gates` or `AGENTS.md` lists a **post-merge** owner check (e.g. testing on a real device), ask whether the owner wants to run it now or close without it. Record either the test outcome or that it was skipped, plus what remains unverified.

### 6. Close the Loop
- Update the Story ticket in the tracker (status Done, PR link, archived change path, verification summary).
- Note that `openspec/changes/archive/[YYYY-MM-DD]-<name>/` is now ready as input for `pm-docs-review`, `pm-release-notes`, and `pm-outcome`.

## Rules

- **Two separate go-aheads:** One explicit yes for upload/PR, one explicit yes for merge, both in plain non-technical language.
- **No silent truncation:** Never archive without `sdd_check_sync.py` returning `ok: true`.
- **No force push, no merge on red CI.**
- **Respect the Repo Profile:** Never force a merge strategy, deploy assumption, or manual ritual not configured in `AGENTS.md`.
- **Report only observed command results:** Never guess or report on UI permission prompts only the user sees.
