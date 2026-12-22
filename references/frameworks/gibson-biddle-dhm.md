# Gibson Biddle's DHM Model

Source: Gibson Biddle (former VP Product, Netflix). A practical filter to test whether a product bet builds durable advantage or only ships copyable features.

## The Three Axes

| Axis | Core Question | Strong B2B SaaS + AI Signal | Weak Signal (Red Flag) |
|---|---|---|---|
| **D = Delight** | Does this solve a painful job dramatically better than alternatives? | Cuts real workflow time or failure rate; users notice immediately if removed | Feature-parity checklist item or novelty demo with weak week-4 retention |
| **H = Hard to Copy** | What gets stronger over time so rivals cannot copy it in 6 months? | Proprietary workflow data, system-of-record lock-in, eval feedback loops, deep integrations, trusted brand | Thin prompt wrapper over a commodity foundation model; "we shipped first" |
| **M = Margin-Enhancing** | Does it improve unit economics (retention, expansion, pricing power, or lower cost-to-serve)? | Raises NRR/tier upgrade, lowers support cost, or automates expensive manual work above inference cost | High LLM/API compute cost with no monetization path or flat retention |

## AI Product Reality Check

For AI capabilities, **Hard to Copy** and **Margin-Enhancing** fail more often than **Delight**:
- Foundation model access is commoditized. A durable moat comes from proprietary context, workflow integration, human feedback captured in production, and domain eval datasets that keep accuracy ahead of rivals.
- Check gross margin *per successful task*: compute token/latency costs at realistic power-user volume, not median demo usage.

## Portfolio Evaluation Grid

| Bet | Delight | Hard to Copy | Margin-Enhancing | Verdict |
|---|---|---|---|---|
| Citation-backed triage on private ticket history | High | High (proprietary history + eval loop) | High (tier upgrade + fewer escalations) | Fund |
| Generic "summarize thread" button | Medium | Low (commodity LLM feature) | Low (token cost, zero pricing power) | Table stakes only; keep cost minimal |
| Bespoke single-customer LLM fine-tune | High (for 1 logo) | Low (unreusable) | Low (high ops drag) | Decline unless paid NRE + strategic path |

## How to Apply in `pm-compete`

1. Score **our product** and the top 2-3 **competitors** honestly on D, H, and M (mark unknown margin/moat claims as `[unverified]`).
2. Look for high-D / low-H competitor moves (easy to neutralize) vs. compounding-H moves (real strategic threat).
3. Target positioning and roadmap bets where we can credibly move at least **two** axes to High without eroding the third.
