---
name: pm-slice
description: Slice an Epic, PRD, Figma flow, or RFC into independently shippable, user-valuable Stories in one coherent pass. Assigns Release Cuts (Beta/GA/Follow-up), sequences risk-first, enforces analytics/instrumentation coverage so pm-outcome is measurable, tags delivery path (agentic/engineering/no-spec), and links every Story to its parent Epic.
---

# PM Slice

Bridges Discovery (Epic + PRD) and Delivery (OpenSpec per Story). Cuts an initiative into sprint-sized, user-valuable Stories organized by release cut and risk, permanently linked to their parent Epic.

## Input Contract

- **Accepted channels:** Approved PRD (`projects/.../prd.md`), existing Epic description, Figma flow/prototype brief, RFC/spec paste, or structured capability list. Works standalone without `workspace.yaml`.
- **Hard minimum:** Defined user problem, target roles, and scope boundaries (what is in vs. out). Refuse to slice a vague one-sentence feature request; point to `pm-prd` (One-Pager) or ask for scope boundaries first.
- **Graceful degradation:** Optional `workspace.yaml`, `config/story-standards.md`, and tracker Epic key. If no tracker or Epic key exists, save a numbered local draft (`projects/[initiative-slug]/stories.md`) and flag `Missing context: Epic key -> link manually before sprint planning.`

## Before You Start

1. Read `workspace.yaml` and `config/story-standards.md` (if present) in the PM Workspace.
2. Read [user-story.md](../../references/templates/user-story.md).
3. Read the entire source PRD/Epic (note `Tracker Epic` key, PRD `Success Metrics`, and any AI Eval threshold).

## Workflow

### 1. Slice in One Coherent Pass
Read the full source in **one single context** (never fan out across separate agents per feature; role/module naming and Story boundaries drift when split).

**Vertical user-value slicing rules:**
- Each Story delivers **independent, observable user value** and fits within one sprint / one coherent PR.
- **Include as Stories:** user-facing capabilities, config/settings flows, external integrations, distinct workflow steps, import/export, reporting, access control/RBAC, and (if too large for inline AC) dedicated analytics/eval harness setup.
- **Do NOT make standalone Stories for:** internal engineering subtasks (`tasks.md` territory), non-functional rules (`Additions` or Epic), or minor UI variations (stay inside the parent Story).

### 2. Assign Release Cuts & Risk-First Sequence
Do not emit a flat priority list. Group every Story into:
- **Release Cut:**
  - `Cut 1 - Walking Skeleton / Beta` (smallest end-to-end slice proving the core job or design-partner value)
  - `Cut 2 - GA` (full scope needed for broad launch, billing/entitlements, docs, guardrails)
  - `Cut 3 - Fast-Follow` (polish, secondary segments, scale optimizations)
- **Risk-First Ordering:** Sequence Stories carrying the highest **technical, behavioral, compliance, or AI output-quality risk** earliest inside Cut 1 (behind a feature flag if needed), not polished settings screens first.

### 3. Mandatory Analytics / Instrumentation Check
Verify every primary, leading, and guardrail metric from the PRD (`Success Metrics` + AI telemetry if AI-powered) has explicit tracking coverage:
- Add concrete event/property expectations inside the relevant Stories' `Acceptance Criteria` or `Additions`, **or** add one explicit paired Instrumentation Story in Cut 1/Cut 2.
- Flag explicitly if a PRD metric cannot be measured with proposed Stories (prevents `Unmeasured` surprises in `pm-outcome`).

### 4. Format Every Story & Assign Delivery Path
Follow `config/story-standards.md` (fallback: [user-story.md](../../references/templates/user-story.md)):
- **Title:** `[Module/Feature Area] - [Brief Description]`
- **Parent Epic:** `[EPIC-KEY]`
- **Release Cut:** `Cut 1 (Beta)` | `Cut 2 (GA)` | `Cut 3 (Fast-Follow)`
- **Delivery Path:** `agentic` (`pm-spec` -> `pm-build` -> `pm-ship`) | `engineering` (`pm-spec` -> `pm-handover` -> eng team) | `no-spec` (copy/token/internal tweak skipping OpenSpec)
- **User Statement:** `As a [Role], I want to [action/capability], in order to [outcome/benefit].`
- **Acceptance Criteria:** concise, testable, present-tense bullets (observable behavior, including key edge cases & tracking events).
- **Prototype:** link to Figma or `projects/prototypes/<slug>/brief.md` (or `tbd`).
- **Additions:** dependencies (`Depends on Story N`), business rules, AI/compliance constraints, feature-flag requirement.
- **Out of Scope:** explicit exclusions.
- **Priority:** `HIGH` | `MEDIUM` | `LOW` with one-line rationale.

### 5. Consistency Check & Review Gate
Verify before presenting:
- Every Must-have PRD capability maps to >= 1 Story.
- Every PRD Primary/Guardrail metric maps to tracking coverage (or is explicitly flagged).
- Zero overlapping boundaries; dependencies and risk-first sequence are clear.
- Present overview table first (`# | Story Title | Release Cut | Path | Priority | Risk | Dependencies`), followed by full Stories.
- **Stop and ask** which Stories to create (all, subset, adjust splits, or local draft only).

### 6. Create Linked Stories
- **With tracker:** Create approved Stories in `tracker.product_project` and **always set `tracker.epic_link_field`** (default `parent = EPIC-KEY`). If automatic linking fails, flag it explicitly as an open manual step.
- **Without tracker (or on request):** Save to `projects/[initiative-slug]/stories.md`.
- Ask once whether to log slicing lessons in `knowledge/story-learnings.md`.

## Rules

- **User-value slices, never micro-requirements.**
- **Always link to the parent Epic.**
- **No blind measurement gaps:** Check PRD instrumentation coverage before closing slicing.
- **One coherent pass:** Keep the entire source in one context.
