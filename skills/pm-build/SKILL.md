---
name: pm-build
description: Path A delivery - implement a signed-off OpenSpec Change autonomously using Red-Green test-first development, deterministic 1:1 scenario-to-test parity verification, optional visual check per Repo Profile, and independent adversarial verification by a separate subagent. Stops immediately on any spec gap.
---

# PM Build (Path A: Agentic Development)

Builds a signed-off OpenSpec Change against its behavioral contract so it is verified and ready for `pm-ship`.

## Before You Start

1. Resolve the Product Repo root and confirm OpenSpec resolves cleanly:
   ```bash
   python ../../scripts/sdd_run.py --root "<repo>" --check-root
   ```
   Run every repo command through `sdd_run.py --root "<repo>" -- ...`. Never `cd` into the product repo.
2. Read the Product Repo's **`AGENTS.md`** (especially the **Repo Profile**: build/test commands, test pattern, parity language, UI verification, UI reference, follow-up docs) and **`openspec/config.yaml`**.
3. Verify the change is ready:
   - Checked out on the change's feature branch with the `Spec:` commit present
   - Spec sign-off recorded in the Story ticket or `design.md`
   - Run `openspec status --change <name> --json` and `openspec instructions apply --change <name> --json` via `sdd_run.py` to confirm planning (`proposal`, `specs`, `design`, `tasks`) is complete. If not signed off, stop and point to `pm-spec`.

## Workflow

### 1. Red-Green Test-First (Eliminates False-Positive Tests)
Before writing production implementation code for a requirement group:
1. Write **one automated test per scenario** in the file pattern defined by `AGENTS.md`, matching the scenario name 1:1 (or Python snake_case / `@pytest.mark.scenario` per `sdd_check_parity.py`).
2. Run the new tests via `sdd_run.py` and confirm they **fail RED for the right behavioral reason** (missing behavior, not a syntax/import typo). A test that passes before the feature exists is a vacuous test: fix the test immediately.

### 2. Implement to Green
1. Work through the tasks from `openspec instructions apply --change <name> --json`.
2. If `AGENTS.md` defines a UI reference (Figma or in-repo prototype), port from it rather than inventing UI in production code.
3. Record non-obvious product rationales from `design.md` as concise code comments where they apply.
4. **Spec Gap Stop Rule (Hard Stop):** If implementation uncovers any ambiguity, conflict, or unspecified edge case (even if an answer looks obvious and existing scenarios would still pass), **STOP IMMEDIATELY at that point**. Do not build your own guess in and ask later. Present the single question to the owner in user-visible terms with your concrete proposal, wait for their decision, update the OpenSpec change, get re-approval, and only then resume building.
5. Run the full test suite (`{{TEST_COMMAND}}` via `sdd_run.py`) before checking off each task group in `tasks.md`.
6. Check `AGENTS.md -> Follow-up docs`: draft any owner-voiced text (such as README changes) and ask for approval before writing it; update mechanical docs (changelogs, story maps) and list them in the handover.

### 3. Deterministic Parity Check & Optional Visual Verification
1. Run the deterministic 1:1 scenario-to-test parity script:
   ```bash
   python ../../scripts/sdd_check_parity.py --change "<repo>/openspec/changes/<name>" --tests "<repo>/<tests-path>" --lang "<parity-lang>" --json
   ```
   **Must pass with 0 missing and 0 skipped tests.**
2. If `AGENTS.md -> Repo Profile -> UI verification` specifies a visual check (e.g. screenshot at a target viewport), capture and inspect screenshots of affected states. Do not rely solely on DOM text assertions for UI work.
3. Commit locally on the feature branch (no push): `Code: <summary> (<STORY-KEY>)`.

### 4. Independent Adversarial Verification (Second Head)
Do **not** grade your own code in the same context. Spawn an **independent verification subagent** (if the runtime supports subagents; if not, state explicitly that independent verification was unavailable and perform a fresh-read audit) equipped with:
- [engineer.md](../../references/reviewers/engineer.md) (the "When Verifying Implementation Against a Spec" section)
- The signed-off OpenSpec change (`proposal.md`, delta `specs/`, `design.md`, `tasks.md`)
- The exact `git diff`, test runner output, and `sdd_check_parity.py` output pasted inline in the prompt (so a read-only or sandboxed subagent can audit the full diff without needing shell access to the repo)

Handle findings by severity:
- **CRITICAL:** Fix immediately, re-run tests + parity check, commit `Code: findings from verify (<STORY-KEY>)`.
- **WARNING / SUGGESTION:** Present clearly to the owner to decide which to fix vs. log for later.

### 5. Hand Over to `pm-ship`
Put any owner questions **first**, numbered with proposals. Then report concisely:
- Change & branch, Tasks completed (`done/total`), Test results (`passed`, scenario count), `sdd_check_parity.py` result, Independent Verify findings (fixed vs. open), and **explicitly what was NOT verified** (e.g. real device, Safari, production load).
- Point cleanly to `pm-ship`.

## Rules

- **Spec never bends to code:** Stop immediately on any spec gap; never silently work around it.
- **Never weaken a test to turn green.**
- **Red-Green first:** Proving new tests fail before implementation is mandatory; do not skip straight to post-hoc tests.
- **No push and no merge here:** Shipping belongs exclusively to `pm-ship`.
