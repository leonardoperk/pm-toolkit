---
name: pm-prd-review
description: Pressure-test a PRD from four independent perspectives in parallel (Engineer, Executive, User Researcher, Product Analyst) and consolidate critical blockers, trade-offs, and action items. Use before approving a PRD or slicing it into Stories.
---

# PM PRD Review

Runs a multi-perspective critique of a PRD before spending engineering or SDD build time.

## Before You Start

1. Read the target PRD file (from arguments or ask for the path in `projects/`).
2. Read `PRODUCT_CONTEXT.md` and `config/tech-stack.md` in the PM Workspace (if present).
3. Read the four portable reviewer lenses:
   - [engineer.md](../../references/reviewers/engineer.md)
   - [executive.md](../../references/reviewers/executive.md)
   - [user-researcher.md](../../references/reviewers/user-researcher.md)
   - [product-analyst.md](../../references/reviewers/product-analyst.md)

## Workflow

### 1. Focused Context Check (Max 3 Open Questions)
Ask at most 3 brief questions in one round (skip any already answered in the PRD):
1. What triggered this initiative (customer pull, strategy, competitive pressure)?
2. Are there hard deadlines, compliance limits, or technical constraints not stated in the PRD?
3. Which angle or risk do you most want pressure-tested?

Proceed immediately after answers; no second round of clarifying questions.

### 2. Independent Four-Lens Review
Launch four independent review passes in parallel (using parallel subagents where the runtime supports them; otherwise execute each lens strictly sequentially with isolated criteria). Give every reviewer:
- The full PRD text
- The user's context answers
- Their lens file from `references/reviewers/` (plus `config/tech-stack.md` for the Engineer lens)

### 3. Consolidate Without Hiding Conflicts
Combine the four reports into a structured review:
- **Executive Summary:** Verdict (`Proceed` | `Revise` | `More Discovery Needed`), top 2 to 3 strengths, top 2 to 3 critical blockers.
- **Perspective Sections:** Engineer, Executive, User Researcher, Product Analyst (concise, concrete findings).
- **Conflicts & Trade-offs:** Where two lenses disagree (for example, Executive wants fast launch vs. Engineer flags migration risk), highlight the trade-off explicitly for the PM to decide.
- **Prioritized Action Items:** Critical (must resolve before `pm-slice` / `pm-spec`), Important (resolve before ship), Optional.

Save the review next to the PRD as `projects/[initiative-slug]/prd-review.md` if the user wants it persisted.

## Rules

- **No superficial praise:** Lead with gaps, weak evidence, unmeasurable metrics, and hidden complexity.
- **Portable roles:** Never depend on vendor-specific agent definitions or hardcoded models; use the Markdown lenses in `references/reviewers/`.
- **Do not rewrite the PRD unasked:** Present findings and wait for the PM to decide which changes to incorporate.
