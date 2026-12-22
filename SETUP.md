# Setup Guide

Three one-time steps separate the reusable toolkit from your private company data and your product codebases.

## Prerequisites

- **Python 3.10+** (standard library is enough for all SDD scripts; install `numpy` and `matplotlib` if you use `pm-forecast` charts)
- **Git**
- **Node.js 22+ & OpenSpec CLI** (`npm install -g @fission-ai/openspec`) if you use the SDD skills (`pm-sdd-init`, `pm-spec`, `pm-build`, `pm-ship`)
- **GitHub CLI (`gh`)** if you open PRs and watch CI checks from `pm-ship`
- Optional MCP/CLI integrations for your issue tracker (Jira, Linear, GitHub Issues), docs tool (Confluence, Notion, ClickUp), support tool, or Figma

## Step 1: Link the Skills Into Your Agent Runtime (Once Per Machine)

Clone `pm-toolkit` once, then run `scripts/link_skills.py` to wire `skills/` into whichever AI agent runtime(s) you use. No files are copied, so pulling updates immediately updates every runtime.

```bash
# Preview what will be linked
python scripts/link_skills.py --target antigravity --target claude --dry-run

# Register for Antigravity (~/.gemini/config/skills.json)
python scripts/link_skills.py --target antigravity

# Register for Claude Code (~/.claude/skills/pm-*)
python scripts/link_skills.py --target claude

# Register for Codex / Cursor / generic .agents/skills/
python scripts/link_skills.py --target agents
```

Open a fresh session in your agent runtime and verify that the 18 `pm-*` skills appear. To undo at any time, pass `--unlink`.

## Step 2: Initialize Your Private PM Workspace (Once Per Company)

Create or open a **private** folder for your company/product data (completely separate from `pm-toolkit`, never committed here) and run:

```text
pm-setup
```

`pm-setup` walks through a short interview and creates:

- `workspace.yaml`: tracker keys, docs tool config, and paths to your product repositories
- `PRODUCT_CONTEXT.md`: product overview, ICP, user roles, core features, strategic priorities
- `config/company-context.md`: business model, ARR tiers/segments, competitors, team context
- `config/strategy-context.md` (optional): current OKRs, active bets, explicit non-bets
- `config/tech-stack.md`: architecture and deployment overview
- `config/ai-constraints.md` (optional): approved models, privacy/residency rules, latency/cost ceilings, eval standards
- `config/story-standards.md`: your team's story format, roles, and module prefixes
- `config/design-system.md` (optional): tokens, component library, Figma links
- `knowledge/`, `projects/`, `reports/`: local directories for learnings, PRDs, prototypes, and reports

You can pause and re-run `pm-setup` anytime; it skips sections that are already filled in.

## Step 3: Initialize Any Product Repository for SDD (Once Per Repo)

For any codebase where you want Spec-Driven Development (`pm-spec` -> `pm-build` / `pm-handover` -> `pm-ship`), open that repository (or pass its path from your PM workspace) and run:

```text
pm-sdd-init
```

It interviews you once for the repo's **Repo Profile** (stack, test runner, merge strategy, deploy model, optional UI reference, optional owner gates), guides you through `openspec init`, writes `AGENTS.md`, `openspec/config.yaml`, and `.github/workflows/check.yml`, and walks you through GitHub branch protection with a counter-test.

## Verify the Toolkit Locally

Run the built-in script and skill integrity tests from the `pm-toolkit` directory:

```bash
python -m unittest discover -s scripts/tests -v
```
