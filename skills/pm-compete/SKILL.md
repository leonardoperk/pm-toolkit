---
name: pm-compete
description: Research competitors in parallel across commercial and product dimensions (positioning, pricing/packaging teardown, capabilities, win/loss objections, AI moats) with strict source verification, producing a comparison matrix, DHM/Rumelt positioning angles, whitespace opportunities, and optional sales battlecard.
---

# PM Compete

Runs parallel competitor research (one independent research unit per competitor) and synthesizes verified landscape insights, pricing/packaging trade-offs, and practical win/loss positioning relative to your product.

## Input Contract

- **Accepted channels:** Live web/docs/pricing research, CRM win/loss notes, pasted competitor pages/changelogs, customer reviews, or existing `pm-signals` Mode B loss themes. Works standalone without `workspace.yaml`.
- **Hard minimum:** Target competitor names (up to 5) or competitor URLs/docs, plus at least a 2-sentence description of our own product and ICP (from `PRODUCT_CONTEXT.md` or user prompt).
- **Graceful degradation:** Optional `config/company-context.md` (pricing/segments) and CRM win/loss data. If win/loss data is missing, state at the top: `Missing context: internal win/loss data -> positioning relies on public sources only; verify objections with Sales/CS.`

## Before You Start

1. Read `PRODUCT_CONTEXT.md`, `config/company-context.md`, and `config/strategy-context.md` in the PM Workspace (if present) to anchor positioning, ICP, and differentiators.
2. Confirm competitors (up to 5), output mode (`strategic-landscape` default, or `sales-battlecard`), and priority dimensions (capabilities, **pricing/packaging & AI monetization**, positioning, target segment, integrations/ecosystem, enterprise readiness, UX/reviews, **AI moat vs. commodity wrapper**).
3. State the planned sources per dimension before launching research.

## Workflow

### 1. Parallel Research (Independent Data Sources)
Because each competitor is an independent dataset, research them in parallel (using parallel subagents where supported, or sequential isolated passes if single-agent). Every research brief must enforce strict sourcing:
- Tag every external factual claim with `[verified: <URL>]` or `[unverified]`.
- Separate literal facts from inferences (`[inference]`).
- Never invent pricing tiers, seat minimums, AI credit costs, or customer counts; write `"not verified"` when opaque or gated behind "Contact Sales".

Per competitor, capture:
- Overview (focus, ICP/segment, verified scale signals)
- **Pricing & Packaging teardown:** tier boundaries, gated enterprise features (SSO/RBAC/audit logs), usage/AI add-on pricing, switching/migration lock-in
- Capabilities & AI positioning (real data/workflow moat vs. thin LLM wrapper)
- Common praise and recurring complaints from reviews/win-loss notes
- Relative strengths and weaknesses vs. our product

### 2. Synthesize (Single Context)
Apply [gibson-biddle-dhm.md](../../references/frameworks/gibson-biddle-dhm.md) and, when shaping strategic positioning, [rumelt-strategy-kernel.md](../../references/frameworks/rumelt-strategy-kernel.md). Produce:
1. **Competitive Landscape & Packaging Matrix:** Side-by-side comparison across dimensions (honestly marking gaps `unverified`).
2. **DHM Moat Check:** Where competitors have durable advantages (`Hard to Copy`) vs. easy-to-neutralize features.
3. **Strategic Insights & Positioning Recommendations:** Concrete angles where our product can win (and segments where we should *not* chase parity).
4. **Whitespace Opportunities:** Underserved user needs ready for `pm-prototype`, `pm-prd`, or `pm-decision`.
5. **Optional Sales Battlecard *(when requested)*:** 1-page rep cheat sheet (When we win / When we lose / Landmine questions to expose competitor gaps / Honest objection handling / Verified pricing notes).

### 3. Save Report & Capture Learnings
- Save to `reports/competitive/[YYYY-MM]-[topic]-competitive-research.md` in the PM Workspace.
- Ask once whether to record durable takeaways in `knowledge/customer-insights.md` (under `## Competitive Insights`).

## Rules

- **Strict sourcing discipline:** A clean table never upgrades confidence. Mark thin or gated evidence explicitly.
- **No parity chasing:** Never recommend copying a competitor feature without tying it to ICP demand, DHM defensibility, or deal loss evidence.
- **Parallelize only for independence:** One research unit per competitor, then synthesize in one context.
- **Workspace only:** Write reports and learnings strictly to the PM Workspace, never into `pm-toolkit`.
