---
name: pm-prd
description: Create a problem-first Hybrid PRD through natural conversation and optionally open the corresponding Epic in the configured issue tracker. Use when shaping a multi-story initiative or feature bet that needs clear problem framing, evidence, success metrics, and non-goals before slicing into Stories.
---

# PM PRD

Drafts an **Epic-level Hybrid PRD** focused on problem, evidence, success metrics, and high-level solution alignment. Detailed edge-case behavior belongs later in Story-level OpenSpec changes (`pm-spec`), not inside the PRD.

## Before You Start

1. Read `workspace.yaml`, `PRODUCT_CONTEXT.md`, and `knowledge/prd-learnings.md` (if present) in the PM Workspace. If core context files still have `[FILL IN:` placeholders, point to `pm-setup` first.
2. Read the canonical template at [prd-hybrid.md](../../references/templates/prd-hybrid.md).
3. If Discovery artifacts exist (`projects/prototypes/<slug>/brief.md`, `reports/signals/`, `reports/competitive/`), read them first so the user does not repeat already-gathered evidence.

## Workflow

### 1. Conversational Discovery Interview
Invite the user to explain the initiative in their own words. Actively map what they share to the Hybrid PRD structure:
- **Core Questions:** Description (1 paragraph), Problem (1 to 2 sentences), Why (evidence vs. assumptions), Success (1 primary metric + leading/guardrail metrics), Audience, What (high-level direction), Non-Goals.
- **Solution Alignment:** Key capabilities (candidate Story slices with Must/Should/Nice priority), key user flows, key business rules and constraints.
- **Execution:** Rollout/experiment plan and target milestones.

Ask targeted, conversational follow-up questions only for missing or weak sections. Mark genuine unknowns as `TBD` rather than forcing fake precision.

### 2. Completeness Check
Summarize captured sections vs. gaps in one compact status view and ask whether to fill any remaining gaps or proceed with `TBD` markers.

### 3. Write the PRD
Save to `projects/[initiative-slug]/prd.md` in the PM Workspace using [prd-hybrid.md](../../references/templates/prd-hybrid.md). Link any Discovery inputs (`brief.md`, signal/competitive reports) in the header.

### 4. Open Tracker Epic (On Approval Only)
Ask for explicit approval before creating an Epic in the issue tracker configured in `workspace.yaml` (`tracker.tool`, `tracker.product_project`, `tracker.extra_fields`):
- **Issue type:** Epic
- **Summary:** Initiative name
- **Description:** Description, Problem, Why, Success Metrics, Non-Goals, Candidate Capabilities, and link/path to the PRD file.
- Record the created **Epic Key** back into the `**Tracker Epic:**` line of `prd.md` so `pm-slice` and `pm-spec` inherit it automatically.

### 5. Capture Learnings & Next Steps
Ask once whether to append any process learnings to `knowledge/prd-learnings.md` in the PM Workspace. Point to logical next steps: `pm-prd-review` (pressure-test before slicing) or `pm-slice` (cut into linked Stories).

## Rules

- **Keep PRD at Epic altitude:** Do not write exhaustive `GIVEN/WHEN/THEN` scenarios here; save zero-ambiguity contracts for `pm-spec` per Story.
- **Separate evidence from assumptions:** Never dress guesses as validated evidence in the `Why` section.
- **Approval gate before tracker write:** Never create the Epic until the user approves the PRD draft.
- **Workspace only:** Write PRDs and learnings strictly inside the PM Workspace, never into `pm-toolkit`.
