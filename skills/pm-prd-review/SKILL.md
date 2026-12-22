---
name: pm-prd-review
description: Pressure-test a PRD, one-pager, or RFC from four independent senior perspectives in parallel (Engineer, Executive, User Researcher, Product Analyst) plus an automatic 5th Enterprise GTM/Security/Compliance lens when relevant. Surfaces conflicts, hidden risks, AI unit-economics gaps, and blockers before slicing or building.
---

# PM PRD Review

Runs an adversarial multi-perspective review of a PRD, One-Pager, or spec draft before spending engineering or SDD capacity.

## Input Contract

- **Accepted channels:** Local file (`projects/.../prd.md` or any Markdown/text path), Confluence/Notion/Linear/Google Doc URL or content, or full draft pasted into chat. Works standalone without `workspace.yaml`.
- **Hard minimum:** The actual PRD/One-Pager text (not just a title or 2-line pitch). If truncated or missing key sections, name what is missing up front before reviewing.
- **Graceful degradation:** Optional `PRODUCT_CONTEXT.md`, `config/strategy-context.md`, `config/tech-stack.md`, `config/ai-constraints.md`. If unavailable, run anyway and state at the top: `Missing context: [files] -> strategic alignment / architecture fit checked against general B2B SaaS standards only.`

## Before You Start

1. Read the target PRD and available workspace context files (`PRODUCT_CONTEXT.md`, `config/strategy-context.md`, `config/tech-stack.md`, `config/ai-constraints.md`).
2. Read the core four reviewer lenses:
   - [engineer.md](../../references/reviewers/engineer.md)
   - [executive.md](../../references/reviewers/executive.md)
   - [user-researcher.md](../../references/reviewers/user-researcher.md)
   - [product-analyst.md](../../references/reviewers/product-analyst.md)
3. **Conditional 5th lens:** Also read [gtm-compliance.md](../../references/reviewers/gtm-compliance.md) automatically whenever the PRD touches **any** of: enterprise RBAC/SSO/audit logs, pricing/packaging/entitlements, customer PII/GDPR/data residency, third-party AI model vendors, breaking changes, or major external launches.

## Workflow

### 1. Focused Context Check (Max 3 Open Questions)
Ask at most 3 brief questions in one round (skip any already answered in the PRD):
1. What triggered this initiative (customer pull, churn risk, strategy, competitive pressure)?
2. Are there hard deadlines, compliance limits, or budget/headcount caps not written in the PRD?
3. Which risk or decision angle should reviewers hit hardest?

Proceed immediately after answers; no second round of clarifying questions.

### 2. Independent Parallel Review
Launch independent review passes in parallel (using parallel subagents where supported; otherwise execute each lens strictly sequentially with isolated criteria). Provide every reviewer:
- The full PRD text and the user's context answers
- Their lens file from `references/reviewers/`
- Relevant context files (`config/strategy-context.md` for Executive; `config/tech-stack.md` + `config/ai-constraints.md` for Engineer & GTM/Compliance)

### 3. Consolidate Without Hiding Conflicts
Combine all reports (4 or 5 lenses) into a sharp, non-diplomatic synthesis:
- **Executive Summary:** Verdict (`Proceed` | `Revise` | `More Discovery Needed`), top 2-3 strengths, top 2-3 blockers (with owner/lens).
- **Lens Findings:** Engineer, Executive, User Researcher, Product Analyst, and (if triggered) GTM/Security/Compliance.
- **Conflicts & Trade-Offs:** Explicitly spotlight where lenses clash (e.g. Executive urgency vs. Engineer migration/eval risk; Sales packaging wish vs. User Researcher friction) so the PM decides consciously.
- **Prioritized Action Items:**
  - *Critical* (blocks `pm-slice` / `pm-ai-eval` / `pm-spec`)
  - *Important* (resolve before GA)
  - *Optional* (polish or follow-up)

Offer to save next to the PRD as `projects/[initiative-slug]/prd-review.md` (or in `reports/` if the input came from an external link/paste).

## Rules

- **No superficial praise:** Lead with weak evidence, missing baselines, Goodhart metrics, AI non-determinism traps, and opportunity cost.
- **Portable lenses:** Never depend on vendor-specific agent definitions or hardcoded models; rely strictly on `references/reviewers/*.md`.
- **Do not rewrite the PRD unasked:** Present findings and wait for the PM to approve which edits to incorporate.
