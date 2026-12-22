---
name: pm-prd
description: Draft or upgrade a problem-first One-Pager or Full Hybrid PRD (including Commercial/GTM, Risks/Rollback, and conditional AI Capability specs). Supports both greenfield interviews and intake/upgrade of messy rough drafts, CEO notes, or existing docs. Optionally opens the linked tracker Epic on approval.
---

# PM PRD

Creates an **Epic-level One-Pager or Hybrid PRD** covering problem, evidence, commercial fit, risks, success metrics, and (when AI-powered) AI failure/eval constraints. Detailed edge-case behavior belongs later in Story-level OpenSpec changes (`pm-spec`), not inside the PRD.

## Input Contract

- **Accepted channels:** Greenfield conversation, rough notes/CEO pitch, existing Notion/Confluence/Google Doc paste, tracker ticket, or Discovery outputs (`pm-signals`, `pm-compete`, `pm-decision`, `projects/prototypes/<slug>/brief.md`). Works standalone without `workspace.yaml`.
- **Hard minimum:** An initiative description plus either the target user problem or a source draft to diagnose/upgrade. Do not invent business goals or evidence to fill blank sections.
- **Graceful degradation:** Optional `workspace.yaml`, `PRODUCT_CONTEXT.md`, `config/company-context.md`, `config/strategy-context.md`, `config/ai-constraints.md`, and `knowledge/prd-learnings.md`. Missing files produce a brief top-level note (`Missing context: X -> check manually`) while the PRD continues with explicit `TBD` markers.

## Modes (Confirm Up Front)

- **Depth:**
  - `One-Pager`: fast alignment pitch (Core Questions + Success Metrics + Non-Goals + top Risks). Use before committing full discovery.
  - `Full Hybrid PRD`: complete Epic contract adding Flows, Business Rules, Commercial/Packaging/GTM, Risks/Rollback, and AI Capability Spec (when applicable).
- **Entry:**
  - `Greenfield Interview`: build collaboratively from scratch.
  - `Intake / Upgrade`: ingest an existing rough draft, memo, or stakeholder wish list, map what is already solid, expose missing evidence/metrics/non-goals, and restructure cleanly without dropping author intent.

## Before You Start

1. Read available PM Workspace context (`workspace.yaml`, `PRODUCT_CONTEXT.md`, `config/strategy-context.md`, `config/ai-constraints.md`, `knowledge/prd-learnings.md`).
2. Read [prd-hybrid.md](../../references/templates/prd-hybrid.md) and, when quantifying business impact or ROI bounds, [impact-estimation-framework.md](../../references/frameworks/impact-estimation-framework.md).
3. Read any linked Discovery inputs (`brief.md`, signal/competitive reports, decision memos) so the user never repeats already-gathered evidence.

## Workflow

### 1. Capture or Ingest Content
Map input directly onto the template sections:
- **Core Questions:** Description, Problem, Why (verified evidence vs. assumptions), Success (1 primary + leading/week-4 retention + guardrails), Audience (roles + ARR/segment tier), What (high-level direction), Non-Goals.
- **Solution Alignment *(Full PRD)*:** Candidate Story slices (with Release Cut: Beta/GA/Follow-up + delivery path), Key User Flows, Business Rules/RBAC/Compliance.
- **Commercial, Packaging & GTM *(Full PRD)*:** Tier/packaging, business lever, bounded impact range (`impact-estimation-framework.md` when material), Sales/CS enablement.
- **AI Capability Spec *(only if AI-powered)*:** Task boundaries, error/hallucination tolerance, link to `pm-ai-eval`, latency/token cost envelope, human-in-the-loop fallback, data privacy/zero-training boundary.
- **Risks, Dependencies & Rollback:** Key risks, owners, rollback/kill trigger.
- **Execution:** Feature-flag/beta rollout, instrumentation check, milestones.

Ask targeted follow-up questions in bundled rounds only for weak or missing sections. Mark genuine unknowns `TBD` instead of forcing fake precision.

### 2. Completeness & Honesty Check
Show a compact status table of sections (`Ready` | `Weak / Assumed` | `TBD / Missing`). Flag explicitly if impact estimates lack baselines or AI features lack an eval plan.

### 3. Write the PRD
Save to `projects/[initiative-slug]/prd.md` using [prd-hybrid.md](../../references/templates/prd-hybrid.md) (omitting inapplicable optional blocks like AI Capability Spec for deterministic features, and trimming Solution Alignment in `One-Pager` mode). Link all Discovery inputs in the header.

### 4. Open Tracker Epic *(On Explicit Approval Only)*
Only if a tracker is configured in `workspace.yaml` and the user approves:
- Create the Epic (`tracker.product_project`, `tracker.extra_fields`) with Problem, Why, Success Metrics, Non-Goals, Candidate Capabilities, and PRD link/path.
- Write the created **Epic Key** back to `**Tracker Epic:**` in `prd.md`.

### 5. Capture Learnings & Next Steps
Ask once whether to append durable lessons to `knowledge/prd-learnings.md`. Point to logical next steps: `pm-ai-eval` (if AI-powered), `pm-prd-review` (pressure-test before slicing), or `pm-slice`.

## Rules

- **Keep PRD at Epic altitude:** Save exhaustive `GIVEN/WHEN/THEN` scenarios for Story-level `pm-spec`.
- **Separate evidence from assumptions:** Never dress guesses or single anecdotes as validated evidence.
- **Approval gate before tracker write:** Never create or edit an Epic until the user approves the draft.
- **Workspace only:** Write PRDs and learnings strictly inside the PM Workspace, never into `pm-toolkit`.
