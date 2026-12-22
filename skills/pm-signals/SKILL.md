---
name: pm-signals
description: Synthesize customer signals in two modes: (A) quantitative feedback/support triage with ARR/segment weighting and chunked batching for large datasets, or (B) qualitative discovery/win-loss synthesis from interviews and sales calls (quotes, mental models, stated-vs-observed contradictions). Feeds pm-prototype, pm-prd, and pm-decision.
---

# PM Signals

Turns raw customer feedback, support queues, or qualitative interviews/win-loss notes into evidence-backed themes and candidate opportunities.

## Input Contract

- **Accepted channels:** Connected support/tracker integration (Jira, Linear, Zendesk, Intercom), CSV/JSON/Markdown exports, Slack/email thread dumps, interview or sales-call transcripts (e.g. Gong notes), or pasted raw text. Works standalone without `workspace.yaml`.
- **Hard minimum:** Raw individual items (tickets, quotes, transcripts, or loss records) with identifiable source IDs or labels. Refuse to synthesize pre-summarized internal opinions as "customer signals"; ask for the underlying records first.
- **Graceful degradation:** Optional `workspace.yaml`, `config/company-context.md` (ARR tiers/segments), and `knowledge/customer-insights.md`. If ARR/account-tier or unique-account metadata is missing, run anyway and state at the top: `Missing context: ARR/segment metadata -> ranked by raw volume only; high-value account risk may be underweighted.`

## Mode Selection

Choose the mode matching the input type (if mixed, run Mode A and Mode B separately so ticket counts never blur qualitative behavioral insights):

- **Mode A: Quantitative Feedback & Support Triage** (support tickets, bug reports, Slack escalations, NPS verbatims, CSV exports).
- **Mode B: Qualitative Discovery & Win-Loss Synthesis** (user interviews, Gong/sales call transcripts, churn exit calls, lost-deal notes).

## Before You Start

1. Read `workspace.yaml`, `config/company-context.md` (for segment/ARR tiers), and `knowledge/customer-insights.md` (if present) to avoid repeating already-logged themes.
2. Confirm scope: mode (A or B), time window (default: last 30 days), and source.

## Workflow: Mode A (Quantitative Feedback & Support Triage)

### 1. Gather & Deduplicate
Extract per item: ID/key, summary, description, type, status, account/customer ID, segment/ARR tier (if available), churn/renewal risk flag, and date. Exclude spam and exact duplicates (report exact count excluded).

### 2. Analyze (Single Context, or Two-Stage Batching Over 100 Items)
- **Up to 100 items:** Analyze the full dataset in **one single context** (do not fan out separate agents by dimension; cross-cutting links like a bug driving a feature request vanish when split).
- **Over 100 items:** Run **two-stage batching**:
  1. Split chronologically or by source chunk (max ~75 items per chunk) to extract structured per-item tags (dimension, theme slug, account ID, segment/ARR, severity, 1-line summary) with zero loss of IDs.
  2. Synthesize **all** tagged rows together in **one single context** so cross-cutting patterns and unique-account counts remain exact.

Sort into four dimensions:
1. **Recurring Bug Patterns** (2+ reports): frequency, unique accounts, ARR/segment exposure, ticket IDs, customer impact, priority.
2. **Feature Requests** (explicit asks and implicit workarounds): frequency, unique accounts, ARR/segment exposure, current workaround, business case.
3. **Pain Points** ("how do I..." confusion, workflow/UI friction): frequency, ticket IDs, root cause (UX vs. missing docs vs. product limit), remedy.
4. **Product Gaps** (missing capabilities, integration asks, competitor mentions): frequency, unique accounts, business/churn risk.

### 3. Weight & Synthesize Candidate Opportunities
- Rank top themes by **three lenses side by side** when data allows: (1) ticket volume, (2) **unique customer count**, and (3) **ARR / segment / churn-risk weight** (flagging where 2 enterprise escalations outweigh 15 low-tier requests).
- Connect cross-cutting themes across dimensions.
- Distill 1 to 3 **Candidate Opportunities** phrased strictly as user problems (no embedded solution), ready for `pm-prototype`, `pm-prd`, or `pm-decision`.

## Workflow: Mode B (Qualitative Discovery & Win-Loss Synthesis)

Do **not** reduce interviews or lost deals to keyword counts; a single clear behavioral contradiction outweighs ten polite compliments.

### 1. Ground Each Source
Tag each transcript/note with: participant/deal ID, role, segment/ARR tier (or deal size), outcome (`won` / `lost` / `churned` / `discovery`), date, and recency.

### 2. Extract Behavioral Evidence (Per Source, Then Cross-Source)
1. **Verbatim Quotes:** Exact high-signal lines tied to source ID (never paraphrase inside quote marks).
2. **Jobs & Current Workarounds:** What the user actually did last time (past behavior, not hypothetical wishes).
3. **Mental Models & Friction Moments:** Where terminology, trust, or workflow handoffs broke down (include AI trust/override friction if relevant).
4. **Stated vs. Observed Contradictions:** Flag explicitly where someone *said* X matters ("we love simple tools") while *behaving* like Y (asked for 8 custom approval rules / churned over missing RBAC).
5. **Win/Loss Objections *(sales/churn deals)*:** Separate product gaps from pricing/packaging mismatch, missing enterprise requirements, or sales-process friction.

### 3. Synthesize Patterns & Open Bets
- Rank **repeated behavioral patterns** vs. **single-source anomalies** (label `n=1` honestly).
- Surface **Candidate Opportunities** (user problems) and **riskiest assumptions** to test next in `pm-prototype` or `pm-decision`.

## Save Report & Capture Learnings

- Save to `reports/signals/[YYYY-MM]-[mode]-signals-review.md` in the PM Workspace.
- Ask once whether to append durable takeaways to `knowledge/customer-insights.md` (never inside `pm-toolkit`).

## Rules

- **Evidence over opinion:** Every theme cites source IDs; separate observed fact from `[inference]`.
- **Single-context synthesis:** Always run the final synthesis pass in one context.
- **No fabricated metrics:** Never invent ARR, segment, or win-rate figures; mark missing fields explicitly.
- **No silent ticket creation:** Suggest follow-up bugs/opportunities; write to tracker only on explicit approval.
