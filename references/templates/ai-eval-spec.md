# AI Eval Spec: [Feature / Capability Name]

**Status:** Draft | Approved | Live  
**Owner:** [PM name]  
**Linked PRD / Spec:** [PRD path or OpenSpec Change / Ticket]  
**Model / Runtime Assumptions:** [Provider/model tier, constraints from `config/ai-constraints.md` or `TBD`]  
**Last Updated:** [YYYY-MM-DD]

---

## 1. Task Taxonomy & Input Boundaries
- **User job:** [Exact task the AI performs]
- **In-scope inputs:** [Languages, formats, lengths, user roles, data sources]
- **Out-of-scope / adversarial inputs:** [Missing context, prompt injection, unsupported languages, PII/restricted docs]
- **Determinism boundary:** [Which parts stay deterministic code/rules vs. LLM reasoning]

## 2. Golden Dataset & Ground Truth
- **Dataset size & source:** [Minimum N realistic examples, anonymized or synthetic; include hard/ambiguous edge cases]
- **Stratification:** [Share of common cases, long-tail cases, negative/no-action cases, adversarial inputs]
- **Ground-truth ownership:** [Who labels/approves gold answers; never let the model grade its own gold labels unchecked]
- **Refresh cadence:** [When new production failures enter the regression set]

## 3. Asymmetric Error Costs & Target Metrics

State explicitly which error hurts more and optimize accordingly (do not default blindly to accuracy):

| Error Class | User / Business Impact | Cost | Primary Metric | Go-Live Threshold |
|---|---|---|---|---|
| False Negative (miss) | [e.g. silent missed doc update / missed escalation] | [High / Med / Low] | [Recall / Coverage] | [Target %] |
| False Positive (noise) | [e.g. noisy flag human dismisses in 1s] | [High / Med / Low] | [Precision] | [Target %] |
| Hallucination / Ungrounded | [e.g. fabricated policy or citation] | [High / Med / Low] | [Groundedness / Citation accuracy] | [Target %] |

## 4. Failure Modes & Guardrails

| Failure Mode | Trigger Example | Severity | Guardrail / Mitigation |
|---|---|---|---|
| [e.g. Wrong citation / fabricated fact] | | [Blocker / High / Med] | [e.g. schema check, retrieval grounding, refuse-to-answer] |
| [e.g. Silent over-confidence] | | [Blocker / High / Med] | [e.g. confidence threshold -> manual fallback] |
| [e.g. Data leakage across tenants] | | [Blocker / High / Med] | [e.g. tenant-scoped retrieval + auth test] |

## 5. Latency & Cost Envelope
- **Target latency:** p50 `[X s]` | p95 `[Y s]` | timeout `[Z s]`
- **Token / inference cost:** avg cost per task `$[...]`, power-user monthly cap `$[...]`
- **Margin check:** Verify cost per active account stays within the pricing tier margin target

## 6. Human-in-the-Loop & Fallback UX
- **Confidence / autonomy mode:** [Draft-only / One-click approve / Auto-execute within strict guardrail]
- **What users see on failure or timeout:** [Deterministic fallback, clear error, never blank screen or fake answer]
- **Feedback capture:** [Approve / Edit / Dismiss / Thumbs signal logged for dataset growth]

## 7. Go-Live Gate & Drift Monitoring
- **Pre-launch gate:** [Offline golden-set threshold + security/privacy check + shadow-mode run if high stakes]
- **Post-launch signals:** [Acceptance/edit rate, fallback rate, cost/task, p95 latency, sample audit cadence]
- **Rollback trigger:** [Exact metric regression that turns off the feature flag]
