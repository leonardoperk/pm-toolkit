---
name: pm-handover
description: Path B delivery - hand a signed-off OpenSpec Change to an engineering team. Enriches the existing Story in the team's exact story format with concise present-tense acceptance criteria, links the signed-off Spec as the executable test contract, carries over settled product decisions, and verifies zero lost scenarios. Slices into multiple user-value Stories only when invoked on an unsliced Epic-level spec.
---

# PM Handover (Path B: Engineering Delivery)

Takes a signed-off OpenSpec Change from `pm-spec` and produces team-ready Story handover material without losing a single scenario or distorting your team's story format.

## Before You Start

1. Resolve the Product Repo root and locate the signed-off OpenSpec Change (`openspec/changes/<name>/` or archived path) plus its `.openspec.yaml` (`x-epic`, `x-story`, `x-prd`).
2. Verify explicit **Spec sign-off** exists (in the Story ticket or `design.md`). If unsigned, stop and send it back to `pm-spec`.
3. Read the team's Story format in priority order:
   - `config/story-standards.md` in the PM Workspace (highest priority)
   - [user-story.md](../../references/templates/user-story.md) (fallback)
4. Read the change's `proposal.md`, delta `specs/`, and `design.md`.

## Workflow

### 1. Determine Mode (Enrich vs. Slice)
Check `.openspec.yaml`:
- **Default (`x-story` is present, Story-level spec):** **Enrich Mode.** Do **NOT** shatter an existing Story into micro-stories. You are updating/enriching that single Story with the signed-off behavioral contract.
- **Exception (`x-story` is empty and `x-epic` is present, unsliced Epic-level spec):** **Slice Mode.** Group capabilities/requirements into **independently shippable, user-valuable Stories** (following `pm-slice` rules: never mechanically "1 OpenSpec Requirement = 1 Story", never make minor UI variations standalone Stories). State execution order and dependencies clearly.

### 2. Draft Handover in Team Story Format
Use the exact sections from `config/story-standards.md` / `references/templates/user-story.md`:
- **Title:** `[Module/Feature Area] - [Brief Description]`
- **Parent Epic:** `x-epic` (preserved/linked)
- **User Statement:** Owner's wording (`As a ..., I want ..., in order to ...`). If slicing from an Epic, mark any derived statements explicitly as `[derived from Epic statement]`.
- **Acceptance Criteria:** Crisp, testable, **present-tense bullet points** in your team's style covering every `ADDED` and `MODIFIED` scenario (for `MODIFIED` requirements, clearly distinguish unchanged baseline behavior from what changed). Do **not** dump raw 400-line GIVEN/WHEN/THEN blocks inline as Acceptance Criteria unless `config/story-standards.md` explicitly demands Gherkin inline.
- **Spec Contract:** Exact link/path to the OpenSpec Change/Spec, requirement count, scenario count, and note: *"The linked OpenSpec scenarios are the authoritative test contract (1 test per scenario)."*
- **Prototype:** Link to Figma, Discovery Prototype `brief.md`, or repo prototype (if any).
- **Additions:**
  - Settled product decisions from `design.md` (with dates and owner rationales, so engineering does not re-ask solved questions)
  - Known trade-offs and data/API migration notes from `design.md`
  - Dependencies / order (in Slice Mode)
- **Out of Scope:** Relevant Non-goals from `proposal.md`.

### 3. Zero-Loss Coverage Check
Verify explicitly and report counts:
- Total `ADDED` + `MODIFIED` scenarios in the Spec = **N**
- Every single scenario maps cleanly to an Acceptance Criterion + linked Spec reference (**N of N covered**, 0 lost, 0 invented criteria not in the Spec).
- If drafting reveals a missing behavior not in the Spec, flag it as a **Spec gap** and send it back to `pm-spec` instead of inventing criteria here.

### 4. Review Gate & Publish
- Show a compact summary table first (Story title, Parent Epic, AC count, Spec scenarios covered, dependencies), followed by the draft (or save a draft file to `projects/handover/<change>/stories.md` in the PM Workspace if large, and show the summary in chat).
- Wait for explicit PM approval.
- After approval:
  - **Enrich Mode:** Update the existing Story ticket in the tracker (preserving `parent = x-epic`), or save to `projects/handover/<change>/stories.md` if no tracker is connected.
  - **Slice Mode:** Create approved Stories in the tracker with `parent = x-epic` (or save to `projects/handover/<change>/stories.md`).
  - Never create live tracker tickets for a change that has already shipped unless the user explicitly asks for a dry-run draft.

## Rules

- **Respect the team's story format:** Stories must look like real PM stories, not raw OpenSpec dumps.
- **The Spec stays the single source of behavioral truth:** Stories summarize behavior cleanly and link the Spec as the exact test contract.
- **Do not prescribe implementation:** Carry over settled product/data constraints from `design.md`; leave engineering architecture and task breakdown to the team.
- **No real personal data:** Strip any customer PII before writing handover stories.
