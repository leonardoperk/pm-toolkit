---
name: pm-setup
description: Initialize or update a private PM Workspace (workspace.yaml, product/company/strategy context, tech stack, AI constraints, story standards, design system, and product repo paths). Use when onboarding the PM toolkit at a new company, setting up a fresh PM workspace, or filling missing workspace context placeholders.
---

# PM Setup

Initializes a **PM Workspace** completely separate from the `pm-toolkit` repository. Never write company data, tracker IDs, ARR data, or learnings into `pm-toolkit`.

## Input Contract

- **Accepted channels:** Interactive conversation, pasted company/product docs, existing `workspace.yaml` (resume mode), or local repo inspection. Works standalone without any connected issue tracker.
- **Hard minimum:** A target workspace directory (never the `pm-toolkit` repo itself) and at least basic product/company description to seed `PRODUCT_CONTEXT.md`.
- **Graceful degradation:** Every optional block (strategy/OKRs, ARR tiers, AI constraints, tracker, docs tool, design system) can be skipped and marked `[FILL IN: skipped]`. Downstream skills detect missing context and surface explicit limitations instead of guessing.

## Before You Start

1. Confirm the target **PM Workspace** directory (default: current working directory, provided it is not the `pm-toolkit` repo itself).
2. Read the canonical workspace template at [workspace.yaml](../../references/templates/workspace.yaml).
3. Check which workspace files already exist so you can resume without overwriting filled sections.

## Workflow

Work section by section in conversation. Write each file immediately after the user answers that section. Mark skipped items as `[FILL IN: skipped]`.

### 1. Workspace, Product & Commercial Segments
Ask about: company name, product name, one-sentence description, stage, target market, core user roles/personas (primary, secondary, admin, top pain points), **customer segments & ARR tiers** (e.g. SMB / Mid-Market / Enterprise, ACV ranges, key expansion levers), and business model / top competitors.
- Write `workspace.yaml` (base fields), `PRODUCT_CONTEXT.md` (ICP, personas, core features), and `config/company-context.md` (business model, ARR tiers, competitors).
- Keep one canonical source per fact; do not duplicate across files.

### 2. Strategy & Current Bets *(Optional but Recommended)*
Ask about: current quarter/half-year objectives (OKRs or top 3 priorities), active strategic bets, and **explicit non-bets** (what the team is saying no to right now).
- Write `config/strategy-context.md` so `pm-decision`, `pm-prd`, and `pm-prd-review` evaluate alignment and opportunity cost against real priorities.

### 3. Tech Stack, AI Constraints & Product Repositories
Ask about:
- High-level architecture (backend, frontend, database, hosting) and local paths to product code repositories (plus default delivery path: `agentic` or `engineering`).
- **If the product ships or plans AI capabilities:** approved model providers/tiers, data-privacy/residency rules (zero-training terms, PII restrictions), target latency/cost ceilings, and eval/human-review standards.
- Write `config/tech-stack.md`, optional `config/ai-constraints.md`, and populate `repos:` in `workspace.yaml`.

### 4. Issue Tracker & Story Standards
Ask about: tracker tool (`jira`, `linear`, `github-issues`, `csv`, or `none`), project keys (`product_project`, `engineering_project`, `support_project`), how Stories link to Epics (`parent` by default), valid user roles, and module prefixes for story titles.
- Update `tracker:` in `workspace.yaml` and write `config/story-standards.md` based on [user-story.md](../../references/templates/user-story.md).

### 5. Documentation Tool & Design System *(Optional)*
Ask about: where product documentation lives (`confluence`, `notion`, `clickup`, `markdown`, or `none`), doc URL/IDs, chatbot gap label/fallback folder, and optional design system source (Figma, component library, or `config/design-system.md`).
- Update `docs:` in `workspace.yaml` and optionally create `config/design-system.md`.

### 6. Create Workspace Folders
Ensure these directories exist in the PM Workspace:
- `knowledge/` (for captured learnings: `customer-insights.md`, `prd-learnings.md`, `story-learnings.md`, `docs-learnings.md`)
- `projects/` (for PRDs, decision memos, AI eval specs, discovery prototypes, outcome reviews)
- `reports/` (for signal reviews, competitive research, forecasts, doc reviews, launch briefs)

### 7. Verify Completeness
Scan the created workspace files for remaining `[FILL IN:` placeholders and report clearly what is ready vs. still open.

## Rules

- **Strict tool/data separation:** Never modify files inside `pm-toolkit`.
- **Single source per fact:** Do not duplicate tracker keys, tech stack details, ARR tiers, or OKRs across multiple files.
- **No fabricated context:** Leave unknown items explicitly marked `[FILL IN]` rather than guessing.
