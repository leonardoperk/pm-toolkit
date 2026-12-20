---
name: pm-slice
description: Slice an Epic or PRD into independently shippable, user-valuable User Stories in one coherent pass, linked to the parent Epic and tagged with their delivery path (agentic, engineering, or no-spec). Use after PRD approval to populate the backlog before specifying individual Stories with pm-spec.
---

# PM Slice

Bridges Discovery (Epic + PRD) and Delivery (OpenSpec per Story). Cuts an Epic into sprint-sized, user-valuable Stories that stay permanently linked to their parent Epic.

## Before You Start

1. Read `workspace.yaml` and `config/story-standards.md` (if present) in the PM Workspace.
2. Read the canonical template at [user-story.md](../../references/templates/user-story.md).
3. Read the entire source PRD (and note its `Tracker Epic` key). If no Epic key exists yet, ask whether to link to an existing Epic or create Stories as a local draft first.

## Workflow

### 1. Slice in One Coherent Pass
Read the full PRD and derive **all** Stories in a single context pass (never split per feature across separate agents, which breaks role/module naming consistency and creates overlapping boundaries).

**Slicing rules:**
- Each Story delivers **independent, observable user value** and fits inside one sprint / one coherent PR.
- **Include as Stories:** new user-facing capabilities, configuration/settings flows, external integrations, distinct workflow steps, import/export, reporting, access control.
- **Do NOT make separate Stories for:** technical sub-tasks (owned by engineering or `tasks.md`), non-functional constraints (belong in `Additions` or Epic), or minor UI variations (belong inside the parent Story).

### 2. Format Every Story & Assign Delivery Path
Format each Story per `config/story-standards.md` (falling back to [user-story.md](../../references/templates/user-story.md)):
- **Title:** `[Module/Feature Area] - [Brief Description]`
- **Parent Epic:** `[EPIC-KEY]`
- **Delivery Path:** tag each Story explicitly:
  - `agentic`: goes through `pm-spec` -> `pm-build` -> `pm-ship`
  - `engineering`: goes through `pm-spec` -> `pm-handover` -> engineering team
  - `no-spec`: trivial tweak, copy edit, or internal task that skips OpenSpec
- **User Statement:** `As a [Role], I want to [action/capability], in order to [outcome/benefit].`
- **Acceptance Criteria:** concise, testable, present-tense bullet points (observable user behavior, not implementation details).
- **Prototype:** link to `projects/prototypes/<slug>/brief.md` or Figma (or `tbd`).
- **Additions:** dependencies (`Depends on Story N`), business rules, constraints.
- **Out of Scope:** explicit exclusions.
- **Priority:** HIGH / MEDIUM / LOW with one-line rationale.

### 3. Consistency Check & Review Gate
Check before presenting:
- Every Must-have capability in the PRD is covered by at least one Story.
- No two Stories overlap on the same behavior; cross-story dependencies and recommended sequence are stated.
- Present a compact overview table first (`# | Story Title | Delivery Path | Priority | Dependencies`), followed by the full Stories.
- **Stop and ask** which Stories to create (all, specific numbers, adjust splits, or save locally only).

### 4. Create Linked Stories
- **With a tracker:** Create each approved Story in `tracker.product_project` (using `workspace.yaml`) and **always set the parent Epic link** (`tracker.epic_link_field`, default `parent = EPIC-KEY`). Never leave Stories unlinked from their Epic.
- **Without a tracker (or on request):** Save to `projects/[initiative-slug]/stories.md` in the PM Workspace.

Report created keys/links, confirm parent Epic linkage, and ask once whether to capture slicing patterns in `knowledge/story-learnings.md`.

## Rules

- **Stories are user-value slices, never micro-requirements:** One Story should be meaningful to ship on its own.
- **Always link to the parent Epic:** If tracker creation cannot set the Epic link automatically, flag it explicitly as an open manual step rather than ignoring it.
- **One coherent pass:** Keep the entire PRD in one context to guarantee consistent roles, modules, and boundaries.
