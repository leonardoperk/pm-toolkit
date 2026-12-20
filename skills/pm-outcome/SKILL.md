---
name: pm-outcome
description: Close the post-launch product loop for a shipped Epic. Compares actual post-launch metrics, support signals, and regressions against the original PRD Success Metrics, logs a factual verdict and learnings to the Epic, and surfaces follow-up opportunities for Discovery.
---

# PM Outcome Review

Closes the Discovery-to-Production loop. Shipping code is output; `pm-outcome` checks whether the shipped Epic actually achieved the outcome defined in its PRD.

## Before You Start

1. Identify the target **Epic** (key or PRD path `projects/<epic>/prd.md` in the PM Workspace).
2. Read [outcome-review.md](../../references/templates/outcome-review.md) and [product-analyst.md](../../references/reviewers/product-analyst.md).
3. Read the original PRD (`projects/<epic>/prd.md`) and pull its **Success Metrics** (Primary, Supporting/Leading, Guardrail) and **Problem Statement**.

## Workflow

### 1. Reconstruct What Actually Shipped
Collect the delivered scope linked to the Epic:
- Done Stories under the Epic (`parent = EPIC-KEY`) from the tracker (or `stories.md`)
- Archived OpenSpec Changes referencing `x-epic: <EPIC-KEY>` across configured repos in `workspace.yaml`
- Note any originally planned Must-have Stories that were cut or still open (so the outcome is evaluated against what actually shipped).

### 2. Gather Post-Launch Evidence
Ask the PM for observed post-launch data (or read provided analytics exports, recent `reports/signals/`, `reports/doc-reviews/`, and post-launch bug tickets):
- Observed values for the PRD's Primary, Leading, and Guardrail metrics (plus evaluation window and source)
- Support / customer feedback since launch
- Regressions, docs gaps, or unexpected behavior

If a metric was never instrumented or cannot be measured yet, record it honestly as `Unmeasured` or `Too Early` rather than estimating.

### 3. Evaluate & Decide Next Loop
Draft the outcome review using [outcome-review.md](../../references/templates/outcome-review.md):
1. **Verdict:** `Achieved` | `Partially Achieved` | `Missed` | `Too Early to Call`, with a one-line factual rationale.
2. **Metrics Table:** Baseline vs. Target vs. Observed vs. Status (`Met` / `Missed` / `Unmeasured`) + source per metric.
3. **Qualitative Signals:** CS feedback, bugs, docs gaps, surprises.
4. **Next Loop Actions:**
   - What to keep as-is
   - Concrete **follow-up Opportunities** (user problems, not solutions) ready to feed back into `pm-prototype` or `pm-prd`
   - Anything to iterate, simplify, or roll back
   - Process learnings (what Discovery, Spec, or Delivery missed)

### 4. Persist & Close
- Save to `projects/[initiative-slug]/outcome-review.md` in the PM Workspace.
- On PM approval, post a concise summary comment to the Epic in the tracker and append durable product learnings to `knowledge/customer-insights.md` or `knowledge/prd-learnings.md` in the PM Workspace.

## Rules

- **Honest measurement:** Never invent numbers or claim success from shipping alone. `Unmeasured` is a valid, valuable finding.
- **Close the loop back to Discovery:** Every missed target or recurring post-launch friction becomes a clean input for the next Discovery cycle.
- **Workspace only:** Never write outcome reviews or learnings into `pm-toolkit`.
