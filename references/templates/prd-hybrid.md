# [Initiative / Epic Name] - PRD

**Status:** Draft | In Review | Approved | Shipped  
**Depth:** One-Pager | Full Hybrid PRD  
**Owner:** [PM name]  
**Tracker Epic:** [EPIC-KEY or TBD]  
**Discovery Inputs:** [Links to `pm-signals`, `pm-compete`, `pm-decision`, or `projects/prototypes/<slug>/brief.md`]  
**Last Updated:** [YYYY-MM-DD]

---

## Core Questions

### Description: What is it?
[One-paragraph summary readable on its own.]

### Problem: What problem is this solving?
[1 to 2 sentences stating the user problem clearly enough that a colleague can communicate the value and risk from this alone.]

### Why: How do we know this is real and worth solving now?
[Evidence: support tickets with ARR/segment weight, qualitative research, usage data, win/loss notes, competitive gaps. Separate verified evidence from assumptions.]

### Success: How do we know we solved it?
- **Primary metric:** [Metric, current baseline, target, evaluation window]
- **Supporting metrics:** [Leading adoption/usage signals + week-4 retention where relevant]
- **Guardrail metrics:** [What must not degrade: support load, latency, error rate, gross margin]

### Audience: Who are we building for?
[Target user roles, customer segments/ARR tiers, and who feels the problem most acutely.]

### What: Roughly, what does this look like in the product?
[High-level solution direction. Detailed screen/edge-case behavior belongs in Story-level OpenSpec changes, not here.]

### Non-Goals: What are we explicitly not doing?
- [Explicit exclusion and why]

---

## Solution Alignment

### Key Capabilities (Candidate Story Slices)
1. **[Capability 1]** - [User-facing outcome] - Release Cut: [Beta / GA / Follow-up] - Priority: [Must / Should / Nice] - Path: [agentic | engineering | TBD]
2. **[Capability 2]** - [User-facing outcome] - Release Cut: [Beta / GA / Follow-up] - Priority: [Must / Should / Nice] - Path: [agentic | engineering | TBD]

### Key User Flows
#### Flow 1: [Flow Name]
1. **User:** [Action]
2. **System:** [Response]

**Known edge cases to settle at Spec time:**
- [Open edge case]

### Key Business Rules & Constraints
- [Permissions/RBAC, data constraints, compliance/GDPR, SLAs, non-functional requirements]

---

## Commercial, Packaging & GTM *(Full PRD)*

- **Tier & packaging:** [Included in existing tier / add-on / upgrade driver / usage-based pricing]
- **Business lever:** [Retention / expansion / new logo conversion / lower cost-to-serve] + rough range via `impact-estimation-framework.md`
- **Sales & CS enablement:** [Who needs briefing, pitch, caveats, beta cohort eligibility]

## AI Capability Spec *(Include if AI-powered)*

- **Task & input boundaries:** [What the AI does and what inputs are out of scope]
- **Error / hallucination tolerance:** [What error class hurts most: false negative vs. false positive vs. ungrounded claim]
- **Eval & golden set:** [Link to `pm-ai-eval` spec, dataset owner, go-live threshold]
- **Latency & token cost envelope:** [Target p95 latency, estimated cost per task/account at power-user volume]
- **Human-in-the-loop fallback:** [Confidence gate, citations, manual override, graceful degradation on model outage]
- **Data privacy & training boundary:** [What customer data is sent to models, retention, zero-training terms, regional residency]

## Risks, Dependencies & Rollback

| Risk / Dependency | Impact | Mitigation / Owner | Rollback or Kill Trigger |
|---|---|---|---|
| [Risk 1] | [High / Med / Low] | [Mitigation] | [Signal that triggers pause/rollback] |

---

## Execution

### Rollout & Validation Plan
[Feature flag / dark launch, design-partner beta cohort, GA criteria, instrumentation check before launch.]

### Milestones
| Milestone | Target Date | Notes |
|---|---|---|
| Discovery / Prototype Settled | [YYYY-MM-DD or TBD] | |
| AI Eval Spec Approved *(if AI)* | [YYYY-MM-DD or TBD] | |
| Stories Sliced (`pm-slice`) | [YYYY-MM-DD or TBD] | |
| First Slice Shipped | [YYYY-MM-DD or TBD] | |
| Outcome Review (`pm-outcome`) | [YYYY-MM-DD or TBD] | |
