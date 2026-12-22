---
name: pm-decision
description: Draft a sharp 1-2 page Strategy and Decision Memo for leadership or stakeholders using Rumelt's kernel, distinct options including Do Nothing, trade-offs and opportunity cost, bounded impact estimates, commercial/AI risks, a clear recommendation, and revisit triggers.
---

# PM Decision Memo

Structures high-stakes product, roadmap, build-vs-buy, packaging, or prioritization choices so leadership can align quickly around explicit trade-offs rather than feature wishlists.

## Input Contract

- **Accepted channels:** Freeform strategy question, meeting notes, Slack debate, stakeholder emails, or outputs from `pm-signals`, `pm-compete`, `pm-outcome`, or `pm-forecast`. Works standalone without `workspace.yaml`.
- **Hard minimum:** The concrete decision to be made (who decides, what changes) plus at least basic context/constraints. Refuse to fabricate evidence; if the decision question itself is vague, sharpen it into a single sentence first.
- **Graceful degradation:** Optional `config/strategy-context.md`, `config/company-context.md`, and `config/ai-constraints.md`. If unavailable, proceed and note at the top: `Missing context: strategy/ARR context -> opportunity cost assessed against stated constraints only.`

## Before You Start

1. Read available PM Workspace context (`PRODUCT_CONTEXT.md`, `config/strategy-context.md`, `config/company-context.md`, `config/ai-constraints.md`).
2. Read:
   - [decision-memo.md](../../references/templates/decision-memo.md)
   - [rumelt-strategy-kernel.md](../../references/frameworks/rumelt-strategy-kernel.md)
   - [impact-estimation-framework.md](../../references/frameworks/impact-estimation-framework.md)

## Workflow

### 1. Frame the Decision & Diagnosis
Ask at most one bundled round of clarifying questions if critical pieces are missing (hard deadline, owner, constraints, competing bets). Then establish:
- **Reversibility:** `Two-Way Door` (decide fast, test cheap) vs. `One-Way Door` (pricing, public API, major migration, lock-in -> require stronger evidence).
- **Diagnosis (Rumelt):** What is actually going on, backed by verified facts (`[unverified]` for guesses), and the constraint forcing a choice *now*.

### 2. Build Real Options (Always Include Option 0)
Define **2 to 4 genuinely distinct options** (never fake strawmen built only to flatter one choice):
- **Option 0: Do Nothing / Defer** (mandatory baseline: cost of inaction over 2 quarters).
- **Option A / B / C:** meaningfully different mechanisms (e.g. build vs. buy, narrow vertical slice vs. platform bet, rule-based vs. AI-powered, tier packaging shift).

### 3. Score Trade-Offs, Opportunity Cost & Risks
- Compare all options side by side on strategic fit, **bounded impact range** (Pessimistic / Base / Optimistic per `impact-estimation-framework.md`, separating Year-1 collected revenue vs. exit ARR), effort/time-to-value, **opportunity cost** (what explicitly slips), unit economics/margin (including AI inference costs where relevant), and reversibility.
- Surface commercial, technical, compliance, and AI risks honestly without burying weak spots.

### 4. Make an Unambiguous Recommendation
A senior memo does not end with "it depends." Commit to one option, explain why it wins over the runner-up given the Diagnosis, state explicitly **what gets deprioritized / NOT done**, and define:
- Open assumptions to validate cheaply before full commitment
- A concrete **revisit / kill trigger** (date or metric threshold)

### 5. Save & Share
Save to `projects/decisions/[YYYY-MM-DD]-[slug]-decision-memo.md` in the PM Workspace (keeping it crisp: target 1-2 pages readable in under 5 minutes). Ask once whether to update `knowledge/prd-learnings.md` if a reusable strategic principle emerged.

## Rules

- **No fake certainty:** Tag unbacked assumptions `[unverified]` and present impact ranges, never single-point promises.
- **No strawman options:** Every alternative option must be one a reasonable colleague could argue for.
- **Rumelt litmus test:** If a Guiding Policy or recommendation states only goals ("grow ARR") instead of choices and trade-offs, rewrite it until a smart competitor could reasonably choose the opposite.
- **Workspace only:** Never write decision memos into `pm-toolkit`.
