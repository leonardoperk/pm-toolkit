---
name: pm-compete
description: Research competitors in parallel across chosen dimensions and synthesize a structured comparison matrix, positioning recommendations, and whitespace opportunities with strict source verification. Use when preparing roadmap strategy, PRD evidence, or market positioning.
---

# PM Compete

Runs parallel competitor research (one independent research unit per competitor) and synthesizes verified landscape insights relative to your product.

## Before You Start

1. Read `PRODUCT_CONTEXT.md` and `config/company-context.md` in the PM Workspace to anchor our positioning, ICP, and differentiators. If missing, ask for a brief product summary.
2. Confirm: which competitors to analyze (up to 5) and which dimensions matter (capabilities, pricing/packaging, positioning, target segment, UX/reviews, integrations, traction).
3. State the planned sources per dimension (official sites, docs, changelogs, pricing pages, review platforms) before launching research.

## Workflow

### 1. Parallel Research (Independent Data Sources)
Because each competitor is an independent dataset, research them in parallel (using parallel subagents where supported, or sequential passes if single-agent). Every research prompt must enforce strict sourcing:
- Tag every external factual claim with `[verified: <URL>]` or `[unverified]`.
- Separate literal facts from inferences (`[inference]`).
- Never invent pricing tiers, feature availability, or company size; state `"not verified"` when a source is thin or missing.

Per competitor, capture:
- Brief overview (product focus, target segment, rough scale if verified)
- Findings per requested dimension with source tags
- Strengths and weaknesses relative to our product

### 2. Synthesize
Combine findings into four sections:
1. **Competitive Landscape Table:** Side-by-side comparison across requested dimensions (mark gaps honestly as `unverified` rather than guessing).
2. **Strategic Insights:** Patterns, convergence, and differentiators across the field.
3. **Positioning Recommendations:** Concrete angles where our product can stand apart.
4. **Whitespace Opportunities:** Underserved user needs ready to feed into `pm-prototype` or `pm-prd`.

Optional framing: apply [rumelt-strategy-kernel.md](../../references/frameworks/rumelt-strategy-kernel.md), [gibson-biddle-dhm.md](../../references/frameworks/gibson-biddle-dhm.md), or [swot-analysis.md](../../references/frameworks/swot-analysis.md) when strategic positioning is the goal.

### 3. Save Report & Capture Learnings
- Save to `reports/competitive/[YYYY-MM]-[topic]-competitive-research.md` in the PM Workspace.
- Ask once whether to record key takeaways in `knowledge/customer-insights.md` (under `## Competitive Insights`) in the PM Workspace.

## Rules

- **Strict sourcing discipline:** Formatting a table does not upgrade confidence. Thin evidence must be labeled thin.
- **Parallelize only for independence:** One research pass per competitor, then synthesize in one context.
- **Workspace only:** Write reports and learnings strictly to the PM Workspace, never into `pm-toolkit`.
