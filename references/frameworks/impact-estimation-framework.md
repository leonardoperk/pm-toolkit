# Impact Estimation Framework

A compact, B2B-SaaS-safe way to bound expected impact before committing engineering capacity. Impact estimates are informed hypotheses with ranges, never single-point promises.

## Core Formula

```text
Incremental Units = Exposed Accounts x (Target Rate - Baseline Rate)
```

For recurring revenue businesses, separate **three numbers that teams routinely conflate**:
1. **Year-1 collected revenue:** monthly cohort ramp (`1 + 2 + ... + 12 = 78` cohort-months if flat monthly inflow, pre-churn).
2. **Exit ARR run-rate:** steady-state annualized value of the cohorts added by Month 12 (`MRR_exit x 12`). This is *not* Year-1 cash.
3. **Horizon-matched LTV:** match the label to the math (`24 months = 2-year LTV`, never `3-year LTV`), and apply gross margin (deducting AI inference costs for AI features).

## Worked Example (B2B SaaS, Illustrative)

- **Scope:** Guided setup reducing trial drop-off.
- **Exposed accounts:** 200 new trial accounts/month x 75% reach = **150 accounts/month**.
- **Baseline -> Target (Base case):** 20% -> 26% trial-to-paid (+6 pp) = 39 - 30 = **+9 paying accounts/month**.
- **Unit economics:** `$100/month` ARPA, 80% base gross margin (pre-AI). If AI-assisted and inference costs `$10/account/month`, effective gross margin drops to **70%**.
- **Investment:** 2 engineers x 1 month = **`$40,000`**.

| Metric | Formula | Value |
|---|---|---|
| Year-1 collected revenue (pre-churn) | `9 x 78 cohort-months x $100` | `$70,200` |
| Year-1 gross-margin contribution (80%) | `$70,200 x 0.80` | `$56,160` (`1.40x` cost) |
| Year-1 gross-margin with AI cost (70%) | `$70,200 x 0.70` | `$49,140` (`1.23x` cost) |
| Month-12 exit MRR / ARR run-rate | `108 accounts x $100` (`x 12`) | `$10,800 MRR` / `$129,600 ARR` (`3.24x` cost) |
| 2-year (24-month) gross-margin LTV / account | `$100 x 24 x 0.80` | `$1,920` (AI at 70%: `$1,680`) |
| 2-year LTV of Year-1 cohorts | `108 x $1,920` | `$207,360` |

## Required Three-Scenario Bounds

Always present a range instead of a single number:

| Scenario | Typical Inputs | Purpose |
|---|---|---|
| **Pessimistic (P20)** | Half the assumed reach or lift; conservative retention | Checks downside risk if the bet underperforms |
| **Base (P50)** | Historical internal analog, discounted by 30-50% | Anchor for prioritization and payback |
| **Optimistic (P80)** | Strong adoption + lift supported by a comparable test | Shows upside ceiling (do not budget against it) |

## Evidence Hierarchy for Lift Assumptions

Rank sources honestly in `pm-decision` and `pm-prd`:
1. Past A/B test or rollout in your own product (strongest)
2. Observed funnel drop-off + verified root-cause research
3. Historical analog from a similar capability you shipped
4. External benchmark (weakest; always label `[unverified]` unless sourced)

## Common Mistakes

- **Mixing MRR with annual cohort math:** Multiplying a monthly inflow by 12 and calling it MRR, then multiplying by 12 again.
- **Labeling exit ARR as Year-1 revenue:** Cash arrives gradually as cohorts onboard.
- **Ignoring churn and AI COGS:** High-usage AI features can convert well while shrinking gross margin if pricing does not cover inference cost.
- **Assuming 100% exposure:** New capabilities rarely reach every active account immediately.
- **Skipping the opportunity cost:** Compare expected return per engineer-month against the next best bet you are *not* doing.
