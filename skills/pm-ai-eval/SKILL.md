---
name: pm-ai-eval
description: Define a pre-build evaluation and guardrail contract for AI-powered product features: task taxonomy, human-owned golden dataset, asymmetric error costs (recall vs. precision vs. groundedness), failure modes, latency/token cost envelope, human-in-the-loop fallback UX, and go-live/rollback gates.
---

# PM AI Eval Spec

Defines **what "good enough to ship" means** for non-deterministic AI features *before* engineering builds prompts or pipelines. Prevents silent regressions, hallucination surprises, and runaway inference costs.

## Input Contract

- **Accepted channels:** AI feature section from a PRD (`projects/.../prd.md`), discovery prototype brief (`pm-prototype` Non-UI/AI track), prompt/workflow draft, existing failure logs, or freeform feature idea. Works standalone without `workspace.yaml`.
- **Hard minimum:** The concrete user task the AI performs and at least 1-2 example inputs/outputs (or clear input format). Refuse to write vague "95% accurate" targets without defining the actual error classes first.
- **Graceful degradation:** Optional `config/ai-constraints.md` (model/privacy/latency/cost ceilings) and anonymized real sample inputs. If real customer data is unavailable yet, design the dataset plan with synthetic examples tagged `bootstrap-synthetic -> replace with >= 30 real anonymized cases before GA`.

## Before You Start

1. Read available context (`PRODUCT_CONTEXT.md`, `config/ai-constraints.md`, linked PRD or prototype `brief.md`).
2. Read:
   - [ai-eval-spec.md](../../references/templates/ai-eval-spec.md)
   - [assumption-mapping-matrix.md](../../references/frameworks/assumption-mapping-matrix.md)
3. Reference the worked recall-first benchmark pattern in [evals/docs-classification/README.md](../../evals/docs-classification/README.md) when designing asymmetric error-cost trade-offs, blind human ground truth, and input/answer-key separation.

## Workflow

### 1. Draw the Determinism Boundary & Task Taxonomy
- Separate what should stay **deterministic code/rules** (permissions, schema validation, math, hard routing, tenant filtering) from what genuinely needs LLM reasoning.
- Define in-scope inputs, out-of-scope inputs, and adversarial cases (empty/malformed input, conflicting instructions, prompt injection, restricted/PII data).

### 2. Design the Golden Dataset & Ground-Truth Ownership
- Specify sample size, sources (anonymized real production logs/tickets preferred over clean synthetic demos), and stratification: common cases, hard/ambiguous edge cases, negative/no-action cases, and adversarial cases.
- **Anti-leak rule:** Keep input fixtures and gold answer keys separated so the system under test can never read hints or labels (avoid "v1 leaked answers" traps).
- Name a **human owner** for final gold labels; LLM-as-a-judge may assist triage or scale checks, never define ground truth unverified.

### 3. Define Asymmetric Error Costs (Not Generic Accuracy)
Identify which mistake costs more in the real product:
- **False Negative (miss):** e.g. missed safety/compliance/doc-gap flag -> optimize **Recall**.
- **False Positive (noise):** e.g. wrong automated email or noisy alert causing alert fatigue -> optimize **Precision**.
- **Hallucination / Ungrounded claim:** e.g. invented pricing/policy -> require **Groundedness / Citation accuracy** + refuse-to-answer fallback.

Set concrete go-live thresholds *and* note statistical honesty on small sets (e.g. zero misses on 16 positives is consistent with a ~80% true recall floor, not perfection).

### 4. Map Failure Modes, Latency & Unit Economics
- List top failure modes (hallucination, over-confidence, multi-tenant leakage, tool misuse, schema breakage) with severity (`Blocker` / `High` / `Med`) and concrete guardrails.
- Set **latency** (p50, p95, hard timeout) and **token/inference cost envelope** at *power-user* volume, verifying compatibility with pricing tier gross margin.

### 5. Specify Human-in-the-Loop UX, Go-Live Gate & Drift Loop
- Pick autonomy level proportional to risk: `Draft-only` | `One-click approve` | `Auto-execute with strict deterministic guardrail`.
- Define exact **fallback UX** on timeout, low confidence, or provider outage (never blank screen or invented answer).
- Define **pre-launch gate** (golden-set score + privacy/security check + optional shadow mode), **post-launch telemetry** (acceptance/edit rate, fallback rate, cost/task, p95 latency), and a **numeric rollback trigger**.
- Save to `projects/[initiative-slug]/ai-eval-spec.md` in the PM Workspace.

## Rules

- **Never ship AI on vibes or demo anecdotes:** Define testable failure classes and thresholds before GA.
- **Asymmetric costs over vanity accuracy:** Choose Precision, Recall, or Groundedness explicitly based on real error cost.
- **Human-owned truth:** Never silently tune gold labels to match a failing model run.
- **No PII leakage into eval files:** Anonymize all real customer examples.
- **Workspace only:** Write project eval specs into the PM Workspace, never into `pm-toolkit`.
