---
name: pm-docs-review
description: Propose and apply product documentation updates behind an explicit approval gate. Supports completed sprints, archived OpenSpec Changes, PR/release lists, docs chatbot gap logs, and manual updates. Optimizes for recall and includes a mandatory Feature-Flag/GA check so dark-launched work is never published prematurely.
---

# PM Docs Review

Keeps product documentation accurate across Agentic Dev, Engineering Delivery, and unanswered user questions from a docs chatbot. Nothing changes in the docs until the PM approves by proposal number.

## Input Contract

- **Accepted channels:** Completed sprint from tracker (`workspace.yaml -> tracker.engineering_project`), archived OpenSpec Changes (`<repo>/openspec/changes/archive/`), PR/commit/release-tag list, docs chatbot gap tickets/exports, or pasted item lists / manual edit requests. Works standalone without `workspace.yaml`.
- **Hard minimum:** Shipped/candidate items (ID + title + description/diff) or gap questions, plus access to the relevant docs (remote tool, local mirror, or pasted current page text). If existing doc text is unavailable, draft proposed updates marked `[verify existing section text before applying]`.
- **Graceful degradation:** Optional `workspace.yaml` and feature-flag/rollout status metadata. If rollout/flag status is missing for a shipped item, mark it explicitly as `Flag status unknown - verify GA before publishing` rather than assuming GA.

## Modes

- **Sprint mode (default):** Last completed sprint from `tracker.engineering_project` (Stories, Bugs, Tasks in Done/Closed; exclude Epics/Subtasks).
- **Changes mode:** One or more archived OpenSpec Changes (`<repo>/openspec/changes/archive/<date>-<name>/`).
- **Release / PR mode:** Merged PRs or items between two git tags / release dates.
- **Gaps mode:** Unanswered docs-chatbot questions (tickets labeled `docs.chatbot_gap_label` or files in `docs.chatbot_gap_fallback_dir`).
- **Manual mode:** Ad-hoc targeted documentation update with a BEFORE/AFTER approval gate.

## Before You Start

1. Read `workspace.yaml` (if present) to resolve `tracker` and `docs` (`tool`, `product_docs_url`, `local_docs_dir`, `chatbot_gap_label`). Never hardcode doc IDs in this skill.
2. Read the current product documentation structure (remote tool and/or `local_docs_dir`). If unreachable, state so explicitly and mark quoted existing text `[unverified]`.

## Workflow

### 1. Classify in One Coherent Pass (Recall First)
Process all items in **one single context**. For each shipped Story, Bug, Task, PR, or archived OpenSpec Change, ask one question:

> **Could a user of the product observe this change, or must they act differently because of it?**

- **NEEDS DOCUMENTATION (Yes):** new capability, changed observable behavior, new/changed config or option, new/removed limitation, new integration, changed workflow step, or a **bug fix that changes behavior users rely on** (or contradicts current docs).
- **NO DOCUMENTATION NEEDED (No):** internal refactor, infra/CI, pure performance with no observable behavior change, dev-only tooling, bug fix restoring already-documented behavior, or pure visual token tweak with no wording/navigation impact.
- **Priority (when Yes):**
  - `HIGH`: new customer-facing capability or breaking behavior change
  - `MEDIUM`: enhancement to existing feature or changed UI labels/navigation
  - `LOW`: minor user-visible tweak, or unclear (default to flagging `LOW` with `"Review needed, unclear if user-visible"` because a miss is invisible while a false positive takes one second to reject)

In **Gaps mode**, diagnose each chatbot gap against current docs: `Missing`, `Outdated/Wrong`, `Unclear`, `Not a docs issue` (product gap or chatbot retrieval issue), or `Capability unknown` (never guess; flag for PM).

*(Regression benchmark: if you change the classification rules above, re-run the recall eval in [evals/docs-classification/](../../evals/docs-classification/README.md).)*

### 2. Mandatory Feature-Flag / GA Readiness Check
For every `NEEDS DOCUMENTATION` item, check rollout status (ticket label/field, PR description, `design.md`, or ask the PM if ambiguous):
- **`GA / Live for target users`:** proceed normally to proposal drafting.
- **`Dark-launched / Feature-flagged / Internal beta`:** do **NOT** propose publishing into public docs as generally available. Place under **Category D: Hold (Verify GA Before Publishing)** with a drafted stub ready for GA day (or explicitly note beta-only doc location if applicable).
- **`Unknown`:** include the proposal tagged `HOLD - confirm GA vs. behind flag`.

### 3. Draft Exact Proposals
Map each affected item to its exact doc section and write the actual replacement/addition text matching product-doc tone (technical reference, no marketing fluff). Number every proposal (`[1]`, `[2]`, ...):
- **Category A: New Content to Add** (Section, Insert Location, Priority, Rollout Status, Proposed Content)
- **Category B: Updates to Existing Content** (Section, Priority, Rollout Status, Existing Content, Proposed Content)
- **Category C: No Documentation Update** (Item + concise reason)
- **Category D: Hold (Dark-Launched / Behind Flag)** (Item, Flag/Beta Status, Draft Stub for GA)

### 4. Save Report & Approval Gate
- Save the report to `reports/doc-reviews/[slug]-doc-review.md` in the PM Workspace.
- If a tracker is configured, create **one review ticket** in `tracker.product_project` summarizing the numbered proposals and linking the report. (In Gaps mode, link processed gap tickets and move them out of To Do; close only after decisions are applied.)
- **STOP and wait** for explicit PM approval by number (e.g. `"Apply 1 and 3, hold 4, reject 2"`).

### 5. Apply Approved Updates Only
After approval:
1. Apply **only** the approved proposals to remote docs and/or `local_docs_dir` without altering unrelated sections.
2. Report changed sections, comment results on the review ticket, and close decided gap tickets.
3. If the docs chatbot uses uploaded copies rather than live docs, remind the PM which pages changed.
4. Ask once whether to log recurring doc patterns in `knowledge/docs-learnings.md`.

## Rules

- **Recall over precision:** When unsure whether a change is user-visible, flag it `LOW` for review.
- **Never leak dark-launched features into public GA docs.**
- **Draft exact text, never vague notes** ("update section 3" is not a proposal).
- **Strict verification gate:** Never write to product docs without explicit approval of exact proposed changes.
