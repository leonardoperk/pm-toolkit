---
name: pm-outcome
description: Close the post-launch product loop for a shipped Epic or release. Compares actual metrics, cohorts/confounders, AI telemetry (when relevant), and support signals against original PRD Success Metrics, renders a clear Keep/Iterate/Sunset decision with a 5-line executive readout, and feeds opportunities back into discovery.
---

# PM Outcome Review

Closes the Discovery-to-Production loop. Shipping code is output; `pm-outcome` checks whether the shipped initiative actually moved the intended user and business outcome, without mistaking launch spikes or vanity clicks for success.

## Input Contract

- **Accepted channels:** PRD (`projects/<epic>/prd.md`), tracker Epic/Stories (`workspace.yaml`), archived OpenSpec Changes, analytics exports (CSV/Markdown/paste), `reports/signals/`, `reports/doc-reviews/`, or manual numbers supplied in chat. Works standalone without `workspace.yaml`.
- **Hard minimum:** Original target goal/success metric (from PRD, Epic, or user statement) **plus** the actually shipped scope (so cut Must-haves are not confused with shipped failures).
- **Graceful degradation:** Optional analytics exports, cohort retention data, and AI telemetry. If any metric was uninstrumented or the evaluation window is too short, record it honestly as `Unmeasured` or `Too Early` and flag the instrumentation gap for future `pm-slice` runs rather than inventing estimates.

## Before You Start

1. Read [outcome-review.md](../../references/templates/outcome-review.md) and [product-analyst.md](../../references/reviewers/product-analyst.md).
2. Read the original PRD (`projects/<epic>/prd.md`) and pull its **Success Metrics** (Primary, Leading/Retention, Guardrails), **Problem Statement**, and any `pm-ai-eval` targets.

## Workflow

### 1. Reconstruct What Actually Shipped
Collect delivered scope linked to the initiative:
- Done Stories under the Epic (`parent = EPIC-KEY`) from tracker (or `stories.md`)
- Archived OpenSpec Changes referencing `x-epic: <EPIC-KEY>` across configured repos in `workspace.yaml`
- Flag any originally planned Must-have Stories that were cut, delayed, or remain behind a feature flag.

### 2. Gather Post-Launch Evidence
Collect observed data (analytics export, pasted metrics, `reports/signals/`, `reports/doc-reviews/`, post-launch bugs):
- Primary, Leading, and Guardrail metrics (baseline, target, observed, window, exact source)
- **Cohort & Confounder inputs:** week-1 vs. week-4/repeat usage, external events (campaigns, seasonality, pricing changes, single whale account dominating averages)
- **AI Metrics *(if AI-powered)*:** acceptance/non-edit rate, fallback/manual override rate, cost per successful task, p95 latency, drift/regression checks
- Support tickets, ARR/segment affected, docs gaps, unexpected user workarounds

Record missing metrics strictly as `Unmeasured` or `Too Early`.

### 3. Evaluate, Stress-Test Attribution & Decide
Draft the review using [outcome-review.md](../../references/templates/outcome-review.md):
1. **Verdict & Decision:**
   - **Goal status:** `Achieved` | `Partially Achieved` | `Missed` | `Too Early to Call`
   - **Decision:** **`Keep`** | **`Iterate`** | **`Sunset`**
   - **Executive One-Liner:** headline metric vs. target + action in one sentence.
2. **Metrics Table:** Baseline vs. Target vs. Observed vs. Status + exact source.
3. **Confounders & Cohort Check:** Separate launch curiosity from sustained habit; rate attribution confidence (`High` | `Medium` | `Low`).
4. **AI Telemetry Table *(if AI-powered)*:** Flag margin/latency/override regressions against `pm-ai-eval` thresholds.
5. **Qualitative Signals & Next Loop:**
   - What to keep as-is
   - Concrete **follow-up Opportunities** (user problems, not solutions) feeding `pm-signals`, `pm-prototype`, or `pm-prd`
   - What to iterate, simplify, or sunset/roll back
   - Process learnings (what Discovery, Eval, Spec, or Instrumentation missed)

### 4. Produce 5-Line Executive Readout & Persist
Provide a copy-paste-ready **5-line Executive Readout** (Goal / Shipped / Headline Metric / Decision & Confidence / Next Step) for leadership updates.
- Save to `projects/[initiative-slug]/outcome-review.md` in the PM Workspace.
- On PM approval, post the summary comment to the Epic in the tracker and append durable learnings to `knowledge/customer-insights.md` or `knowledge/prd-learnings.md`.

## Rules

- **Honest measurement:** Never invent numbers or claim success from shipping alone. `Unmeasured` is a valid, diagnostic finding.
- **Guard against false positives:** Never call a launch `Achieved` on day-1 clicks or unadjusted seasonal spikes.
- **Close the loop back to Discovery:** Every missed target or recurring friction becomes a concrete input for the next cycle.
- **Workspace only:** Never write outcome reviews or learnings into `pm-toolkit`.
