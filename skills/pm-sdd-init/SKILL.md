---
name: pm-sdd-init
description: Initialize any product repository (web, API, CLI, library, or fullstack) for Spec-Driven Development with OpenSpec, a repo-specific AGENTS.md profile, automated tests, CI validation gate, and branch protection guide. Use once per product repository before running pm-spec, pm-build, or pm-ship.
---

# PM SDD Init

Prepares a product code repository for Spec-Driven Development using [OpenSpec](https://github.com/Fission-AI/OpenSpec). Works for any tech stack by recording stack-specific mechanics in the repo's **Repo Profile** (`AGENTS.md` + `openspec/config.yaml`).

## What It Costs (Tell the Owner First)

Once the default branch is protected, every change (including a one-line README fix) goes through a branch, pull request, and the CI `check` gate.

## Before You Start

1. Identify the target **Product Repo** root (current directory if inside a git repo, from arguments, or from `workspace.yaml -> repos`).
2. Read the SDD templates:
   - [openspec-config.yaml](../../references/templates/sdd/openspec-config.yaml)
   - [AGENTS.md.tmpl](../../references/templates/sdd/AGENTS.md.tmpl)
   - [check.yml.tmpl](../../references/templates/sdd/check.yml.tmpl)
   - [ruleset.md](../../references/templates/sdd/ruleset.md)
3. Verify required tools via [sdd_run.py](../../scripts/sdd_run.py): `git --version`, `gh --version` (if GitHub), `openspec --version` (if missing, owner installs `@fission-ai/openspec` globally).
4. Check repo state: clean working tree, up-to-date default branch. Stop if `openspec/config.yaml` already exists.
5. Read any existing PM Workspace context (`PRODUCT_CONTEXT.md`, `config/tech-stack.md`) so the interview only asks what is still unknown.

## Workflow

### 1. Repo Profile Interview (One Bundled Round of Open Questions)
Ask only what cannot be inferred from existing repo files or PM Workspace context:
- What is the product and who uses it?
- Stack type (`web`, `api`, `cli`, `library`, `fullstack`), install/build commands, and automated test command + test file pattern?
- UI language vs. spec/code language? (Default: English for specs, tests, commits, PRs.)
- Non-obvious product principles and data/API compatibility rules?
- UI reference policy (`Figma link in Story`, an in-repo prototype path, or `none`) and visual verification requirement (e.g. screenshot viewport or `none`)?
- Merge strategy (`squash`, `merge`, or `rebase`) and deploy model (auto-deploy on default branch, staging-then-prod, release tag)?
- Live verification step after deploy, follow-up docs that must stay in sync (e.g. README, changelog), and any optional owner gates (e.g. manual device check, pre-merge backup, or `none`)?
- Issue tracker rule (which tracker holds Epics/Stories)?

### 2. Create Branch & Initialize OpenSpec (Owner Step)
- Create branch `sdd-init` in the product repo via `sdd_run.py`.
- Because `openspec init` can be interactive or write outside the repo, instruct the owner to run `openspec init` in their own terminal inside the product repo (on Windows PowerShell with Restricted policy, use `openspec.cmd init`). Note: because `pm-toolkit` v2 calls the OpenSpec CLI directly, installing repo-local OpenSpec chat skills is optional.
- Verify `openspec/config.yaml` exists and run `python ../../scripts/sdd_run.py --root "<repo>" --check-root`.

### 3. Configure `openspec/config.yaml` and Prove Rules Deliver
- Populate `context`, `rules`, and `operations` from `references/templates/sdd/openspec-config.yaml` using the interview answers, keeping any keys `openspec init` created and dropping inapplicable optional lines.
- **Quote every rule string** so YAML never turns `: ` into a mapping.
- Prove rules arrive: create a throwaway change (`openspec new change init-probe`), run `openspec instructions <artifact> --change init-probe --json` for `proposal`, `specs`, `design`, `tasks`, verify rule counts match `openspec/config.yaml`, then delete `openspec/changes/init-probe/`.

### 4. Write `AGENTS.md` and CI Check
- Write or merge `AGENTS.md` from `AGENTS.md.tmpl` (never overwrite existing project rules silently; merge with owner approval). If the team also uses Claude Code directly in this repo, optionally add a one-line `CLAUDE.md` containing `@AGENTS.md`.
- Ensure at least one passing smoke test exists for `{{TEST_COMMAND}}` and run it via `sdd_run.py`.
- Write `.github/workflows/check.yml` from `check.yml.tmpl` (or adapt to the repo's CI platform), running both `openspec validate --all --strict` and `{{TEST_COMMAND}}`.

### 5. Setup PR & Branch Protection
- Commit on `sdd-init`. Ask for push go-ahead in plain language (no git jargon, note nothing goes live yet), push, open PR, wait for CI `check` to turn green, and merge on explicit go-ahead.
- Hand the owner the steps from `references/templates/sdd/ruleset.md` to configure branch protection in GitHub Settings and run the two counter-tests (direct push blocked; red check blocks merge).

### 6. Register Repo in PM Workspace
If a `workspace.yaml` exists in the PM Workspace, offer to add this repo under `repos:` so Discovery skills know its path and default delivery mode.

## Rules

- **Stack-agnostic:** Never assume Playwright, browsers, or static hosting unless the repo actually uses them.
- **Accounts and repo settings stay with the owner:** Never modify GitHub settings or run `openspec init` / `config` behind the owner's back.
- **No retroactive spec writing:** Existing behavior is not documented up front; specs grow through future changes.
