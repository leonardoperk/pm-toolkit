# Rumelt's Strategy Kernel

Source: Richard Rumelt, *Good Strategy, Bad Strategy*. A sharp strategy is not a list of revenue targets or features; it is a coherent set of choices and trade-offs.

## The Three Parts

1. **Diagnosis:** What is actually going on? Name the core bottleneck, market shift, or constraint so the situation becomes clear enough to act on.
2. **Guiding Policy:** Our overall approach to overcoming the diagnosis. Must create leverage and explicitly state what we will **not** do.
3. **Coherent Actions:** Concrete, sequenced, mutually reinforcing steps that execute the policy within real resource constraints.

## The Litmus Test

Apply this test to your Guiding Policy before accepting it:

> **Would a reasonable, smart competitor choose the opposite?**

If nobody could reasonably disagree ("delight customers", "grow ARR", "ship AI faster"), it is a goal or slogan, not a strategy.

## B2B SaaS + AI Example

- **Diagnosis:** Mid-market support teams spend 40% of handle time copy-pasting order context across disconnected tools. Incumbents bolted generic chat wrappers onto old ticket views; they hallucinate on account-specific rules and earn low agent trust.
- **Guiding Policy:** Win mid-market renewal and expansion by embedding deterministic-tool-backed AI triage directly inside existing inbox workflows with mandatory source citations and one-click override. Explicitly **do not** build a standalone chat app or chase enterprise custom-LLM hosting this year.
- **Coherent Actions:**
  1. Ship read-only context assembly + citation bar before any auto-send capability.
  2. Build a human-owned golden eval set from 150 real tickets before GA (`pm-ai-eval`).
  3. Package citation-backed triage inside the Pro tier to drive expansion from Starter rather than discounting seats.

## Red Flags (Bad Strategy)

- **Goals masquerading as strategy:** "Reach 120% NRR" describes a wish, not a mechanism.
- **No explicit trade-offs:** If nothing is dropped or deprioritized, resources scatter.
- **Incoherent action list:** A laundry list of stakeholder requests that do not reinforce one another.
- **Skipping diagnosis:** Jumping straight to a solution or AI vendor before naming the bottleneck.

## Fill-In Template

```text
DIAGNOSIS:       The critical challenge/opportunity is [...]. The evidence is [...].
                 The core constraint holding us back is [...].
GUIDING POLICY:  We will win for [target segment] by [...], leveraging [advantage].
                 This means we explicitly will NOT [...].
COHERENT ACTIONS: 1) [...] -> 2) [...] -> 3) [...].
                 They reinforce each other because [...].
```
