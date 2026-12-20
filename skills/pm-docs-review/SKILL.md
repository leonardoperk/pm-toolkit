---
name: pm-docs-review
description: Propose and apply product documentation updates with an explicit approval gate. Supports archived OpenSpec Changes (Path A), completed tracker sprints (Path B), docs chatbot gap logs, and targeted manual updates. Optimizes for recall so user-visible changes are not missed.
---

# PM Docs Review

Keeps product documentation aligned with what actually shipped across both Agentic Dev and Engineering Delivery, plus unanswered user questions from a docs chatbot. Nothing changes in the docs until the PM approves by proposal number.

## Modes

- **Sprint mode (default):** Last completed sprint from `workspace.yaml -> tracker.engineering_project` (Stories, Bugs, Tasks in Done/Closed; exclude Epics/Subtasks).
- **Changes mode:** One or more archived OpenSpec Changes (`<repo>/openspec/changes/archive/<date>-<name>/`) from Path A (`pm-ship`).
- **Gaps mode:** Unanswered questions logged by a docs chatbot (tickets labeled `docs.chatbot_gap_label` or entries in `docs.chatbot_gap_fallback_dir`).
- **Manual mode:** Ad-hoc targeted documentation update with a BEFORE/AFTER approval gate.

## Before You Start

1. Read `workspace.yaml` in the PM Workspace to resolve `tracker` and `docs` (`tool`, `product_docs_url`, `local_docs_dir`, `chatbot_gap_label`). Never hardcode doc IDs in this skill.
2. Read the current product documentation structure (remote tool and/or `local_docs_dir`). If remote docs are unreachable, state so explicitly and mark quoted existing text as `[unverified]`.

## Workflow

### 1. Classify in One Coherent Pass (Recall First)
Process all items in **one single context**. For each shipped Story, Bug, Task, or archived OpenSpec Change, ask one question:

> **Could a user of the product observe this change, or must they act differently because of it?**

- **NEEDS DOCUMENTATION (Yes):** new capability, changed observable behavior, new/changed config or option, new/removed limitation, new integration, changed workflow step, or a **bug fix that changes behavior users rely on** (or contradicts current docs).
- **NO DOCUMENTATION NEEDED (No):** internal refactor, infra/CI, pure performance with no observable behavior change, dev-only tooling, bug fix restoring already-documented behavior, or pure visual token tweak with no wording/navigation impact.
- **Priority (when Yes):**
  - `HIGH`: new customer-facing capability or breaking behavior change
  - `MEDIUM`: enhancement to existing feature or changed UI labels/navigation
  - `LOW`: minor user-visible tweak, or unclear (default to flagging `LOW` with `"Review needed, unclear if user-visible"` because a miss is invisible while a false positive takes one second to reject)

In **Gaps mode**, diagnose each chatbot gap against current docs: `Missing`, `Outdated/Wrong`, `Unclear`, `Not a docs issue` (product gap or chatbot retrieval issue), or `Capability unknown` (never guess; flag for PM).

*(Regression benchmark: if you change the classification rules above, re-run the recall eval in [evals/docs-classification/](../../evals/docs-classification/README.md).)*

### 2. Draft Exact Proposals
Map each affected item to its exact doc section and draft the actual replacement/addition text matching the existing product-doc tone (technical reference, not marketing fluff). Number every proposal (`[1]`, `[2]`, ...):
- **Category A: New Content to Add** (Section, Insert Location, Priority, Proposed Content)
- **Category B: Updates to Existing Content** (Section, Priority, Existing Content, Proposed Content)
- **Category C: No Documentation Update** (Item + concise reason)

### 3. Save Report & Approval Gate
- Save the report to `reports/doc-reviews/[slug]-doc-review.md` in the PM Workspace.
- If a tracker is configured, create **one review ticket** in `tracker.product_project` summarizing the numbered proposals and linking the report. (In Gaps mode, link processed gap tickets and move them out of To Do; close them only after decisions are applied.)
- **STOP and wait** for explicit PM approval by number (e.g. `"Apply 1 and 3, reject 2"`).

### 4. Apply Approved Updates Only
After approval:
1. Apply **only** the approved proposals to remote docs and/or `local_docs_dir` without altering unrelated sections.
2. Report changed sections, comment results on the review ticket, and close decided gap tickets.
3. If the docs chatbot uses uploaded copies rather than live docs, remind the PM which pages changed.
4. Ask once whether to log any recurring doc patterns in `knowledge/docs-learnings.md` in the PM Workspace.

## Rules

- **Recall over precision:** When unsure whether a change is user-visible, flag it as `LOW` for review.
- **Draft exact text, never vague notes** ("update section 3" is not a proposal).
- **Strict verification gate:** Never write to product docs without explicit approval of exact proposed changes.
