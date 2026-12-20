---
name: pm-setup
description: Initialize or update a private PM Workspace (workspace.yaml, product context, company context, tech stack, story standards, design system, and product repo paths). Use when onboarding the PM toolkit at a new company, setting up a fresh PM workspace, or filling missing workspace context placeholders.
---

# PM Setup

Initializes a **PM Workspace** completely separate from the `pm-toolkit` repository. Never write company data, tracker IDs, or learnings into `pm-toolkit`.

## Before You Start

1. Confirm the target **PM Workspace** directory (default: current working directory, provided it is not the `pm-toolkit` repo itself).
2. Read the canonical workspace template at [workspace.yaml](../../references/templates/workspace.yaml).
3. Check which workspace files already exist so you can resume without overwriting filled sections.

## Workflow

Work section by section in conversation. Write each file immediately after the user answers that section. Mark skipped items as `[FILL IN: skipped]`.

### 1. Workspace & Product Basics
Ask about: company name, product name, one-sentence description, stage, target market, and core user roles/personas (primary user, secondary user, admin, top pain points).
- Write `workspace.yaml` (base fields), `PRODUCT_CONTEXT.md`, and `config/company-context.md`.
- Keep one canonical source per fact: ICP, personas, and core features live in `PRODUCT_CONTEXT.md`; business model and competitors live in `config/company-context.md`.

### 2. Tech Stack & Product Repositories
Ask about: high-level architecture (backend, frontend, database, hosting) and the local paths to any product code repositories managed from this workspace (plus their default delivery path: `agentic` or `engineering`).
- Write `config/tech-stack.md` (canonical tech stack) and populate `repos:` in `workspace.yaml`.

### 3. Issue Tracker & Story Standards
Ask about: tracker tool (Jira, Linear, GitHub Issues, or none), project keys (`product_project`, `engineering_project`, `support_project`), how Stories link to Epics (`parent` by default), valid user roles, and module prefixes for story titles.
- Update `tracker:` in `workspace.yaml` and write `config/story-standards.md` based on [user-story.md](../../references/templates/user-story.md).

### 4. Documentation Tool & Design System (Optional)
Ask about: where product documentation lives (Confluence, Notion, ClickUp, Markdown, or none), doc URL/IDs, chatbot gap label/fallback folder, and optional design system source (Figma, component library, or `config/design-system.md`).
- Update `docs:` in `workspace.yaml` and optionally create `config/design-system.md`.

### 5. Create Workspace Folders
Ensure these directories exist in the PM Workspace:
- `knowledge/` (for captured learnings: `customer-insights.md`, `prd-learnings.md`, `story-learnings.md`, `docs-learnings.md`)
- `projects/` (for PRDs, discovery prototypes, outcome reviews)
- `reports/` (for signal reviews, competitive research, forecasts, doc reviews)

### 6. Verify Completeness
Scan the created workspace files for remaining `[FILL IN:` placeholders and report clearly what is ready vs. still open.

## Rules

- **Strict tool/data separation:** Never modify files inside `pm-toolkit`.
- **Single source per fact:** Do not duplicate tracker keys, tech stack details, or ICP across multiple files.
- **No fabricated context:** Leave unknown items explicitly marked `[FILL IN]` rather than guessing.
