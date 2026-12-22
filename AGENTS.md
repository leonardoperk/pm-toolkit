# PM Toolkit (v2) - Holistic PM + OpenSpec SDD

Universal instructions for AI agents working with or inside `pm-toolkit`.

## Architecture

This repository is the **tool layer** only. It contains zero company data, zero project reports, and zero runtime state.

1. **Tool (`pm-toolkit/`):** Portable skills (`skills/<name>/SKILL.md`), templates, frameworks & reviewer lenses (`references/`), deterministic scripts (`scripts/`), and evals (`evals/`).
2. **PM Workspace (separate private folder):** Holds `workspace.yaml`, product/company context, PRDs, reports, and captured learnings (`knowledge/`). Skills read from and write learnings to the PM Workspace, never into `pm-toolkit/`.
3. **Product Repositories:** Each product code repo holds its own `AGENTS.md` (with Repo Profile), `openspec/config.yaml`, `openspec/specs/`, tests, and CI gate.

## Domain Model

- **Epic + PRD** (Discovery): Why, evidence, success metrics, non-goals.
- **User Story** (`parent = Epic`): Independently valuable, shippable slice of user value.
- **OpenSpec Change** (`1:1` per behavior-changing Story): Zero-ambiguity behavioral contract (`GIVEN/WHEN/THEN` scenarios + design decisions), carrying `x-epic`, `x-story`, and optional `x-prd` in `.openspec.yaml`.
  - **Path A (Agentic Development):** adds `tasks.md` -> Red-Green build (`pm-build`) -> verified sync, PR, CI gate, merge (`pm-ship`).
  - **Path B (Engineering Handover):** skips `tasks.md` -> enriches the existing Story with the signed-off Spec contract and settled decisions (`pm-handover`).

## Engineering & Safety Rules

- **Deterministic scripts first:** Use `scripts/sdd_run.py` for isolated repo commands, `scripts/sdd_check_parity.py` for 1:1 scenario-to-test verification, and `scripts/sdd_check_sync.py` before archiving OpenSpec changes.
- **LLM-agnostic skills:** Skills in `skills/` follow the open `agentskills.io` `SKILL.md` format with zero vendor-specific tool names or frontmatter extensions.
- **No unprompted push or merge:** Every git push and PR merge requires an explicit go-ahead in plain product language.
- **Keep this repo clean:** Never commit company data, real customer data, API keys, or personal notes to `pm-toolkit`.
