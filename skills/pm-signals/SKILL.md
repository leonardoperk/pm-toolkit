---
name: pm-signals
description: Synthesize customer signals (support tickets, CS reviews, user feedback logs, or interview notes) in one coherent pass into ranked bug patterns, feature requests, pain points, product gaps, and candidate discovery opportunities. Use for periodic CS reviews or whenever raw customer feedback needs structured synthesis.
---

# PM Signals

Synthesizes customer support tickets or qualitative feedback into evidence-backed themes and candidate opportunities for `pm-prototype` or `pm-prd`.

## Before You Start

1. Read `workspace.yaml` in the PM Workspace to identify the support/feedback source (`tracker.support_project`) and `knowledge/customer-insights.md` (if present) to avoid repeating already-logged themes.
2. Confirm the input scope: time window (default: last 30 days) and source (connected support/tracker integration, local export/notes folder, or pasted text).

## Workflow

### 1. Gather Signals
Fetch tickets or read the provided feedback files. Extract per item: ID/key, summary, description, type, status, reporter/customer segment, and date. Exclude obvious spam or duplicates (note how many were excluded).

### 2. Analyze in One Coherent Pass
Process the full dataset in **one single context** (do not split by dimension across parallel agents; cross-cutting themes like a bug driving a feature request are lost when split). Sort findings into four dimensions:

1. **Recurring Bug Patterns** (2+ reports on the same area): frequency, ticket IDs, affected area, customer impact, priority.
2. **Feature Requests** (explicit asks and implicit workarounds): frequency, unique customers, segment, business case, current workaround.
3. **Pain Points** ("how do I..." confusion, workflow friction, UI friction): frequency, ticket IDs, root cause (UX vs. missing docs), potential remedy.
4. **Product Gaps** (missing capabilities, integration asks, competitor mentions): frequency, unique customers, business risk.

### 3. Cross-Cutting Synthesis & Candidate Opportunities
- Connect patterns across dimensions (for example, a recurring UX pain point that also shows up as a feature request).
- Rank top themes by **ticket volume** and by **unique customer count**.
- Distill the top 1 to 3 **Candidate Opportunities** phrased as user problems (no embedded solution), ready to feed into `pm-prototype` or `pm-prd`.

### 4. Save Report & Capture Learnings
- Save the full report to `reports/signals/[YYYY-MM]-signals-review.md` in the PM Workspace.
- Ask once whether to append durable takeaways to `knowledge/customer-insights.md` in the PM Workspace (never inside `pm-toolkit`).

## Rules

- **Evidence over opinion:** Ground every theme in ticket IDs and counts; distinguish raw observations from interpretation.
- **One coherent pass:** Never fan out separate agents over the same ticket set.
- **No silent ticket creation:** Suggest follow-up bug tickets or opportunities; create tracker items only on explicit approval.
- **No fabricated metrics:** If customer segment or unique customer count is unavailable, say so explicitly.
