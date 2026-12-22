# PM Toolkit

A portable, LLM-agnostic PM setup covering the full loop from discovery and strategy through execution to post-launch outcomes. It pairs B2B SaaS and AI product management workflows (signals and win/loss synthesis, competitive packaging teardowns, strategy decision memos, UI and AI discovery prototypes, PRDs, AI eval specs, story slicing, delivery forecasting, docs review, multi-audience launches, outcome reviews) with Spec-Driven Development on top of [OpenSpec](https://github.com/Fission-AI/OpenSpec).

I built this for my own work because no off-the-shelf setup fit how I actually work. This repo holds the generic tool layer only: zero company data, ready to plug into a private PM workspace and any product code repository.

> [!NOTE]
> **Build your own setup.**
>
> Some of the PM skills in here come straight from the job: I was working at an AI startup and built what I needed, when I needed it. Others come out of my own head. It's a collection of what I've already used at companies and what I believe works well. They will still change a lot, and some of them depend on the product or company.
>
> What matters is being able to build a system like this yourself, one that fits your own product, company and way of working.

## How the pieces connect

```text
DISCOVERY & STRATEGY (PM Workspace)     SHAPING & AI EVAL        SLICING & SPEC
pm-signals (Quant + Qual/Win-Loss)      pm-prd (1-pager / full)  pm-slice (cuts + tracking)
pm-compete (Pricing/DHM/Battlecard) --> pm-ai-eval (if AI)   --> pm-forecast (Monte Carlo / Epic)
pm-decision (Trade-off Memo)            pm-prd-review (4+1)      pm-spec (1 Story = 1 Change)
pm-prototype (UI + Non-UI/AI)                                          |
                                                    +------------------+------------------+
                                                    |                                     |
                                                    v                                     v
                                       PATH A: Agentic Dev                   PATH B: Engineering Handover
                                       pm-build (Red-Green +                 pm-handover (enrich Story in
                                       parity script + independent verify)   team format + link Spec contract)
                                                    |                                     |
                                                    v                                     v
                                       pm-ship (sync check + archive         Engineering builds & ships
                                       + PR + CI gate + merge + live check)               |
                                                    |                                     |
                                                    +------------------+------------------+
                                                                       |
                                                                       v
                                                       LAUNCH, DOCS & LOOP CLOSURE
                                                       pm-docs-review | pm-launch | pm-outcome
```

Every PM skill follows an explicit **Input Contract**: flexible input channels (tracker/MCP, CSV/Markdown exports, repo artifacts, or pasted text) with a strict minimum-evidence gate and visible degradation notes when optional workspace context (ARR tiers, OKRs, AI constraints) is missing. Small, clear features enter straight at `Story -> pm-spec`. Bug fixes that only restore existing behavior, refactors, and token tweaks skip OpenSpec completely.

## Epics, Stories, and OpenSpec

Each layer has one job:

| Layer | Artifact | Lives where | Job |
|---|---|---|---|
| **Strategy / Bet** | Decision Memo | PM Workspace | Rumelt diagnosis, options (including Do Nothing), opportunity cost, recommendation |
| **Initiative** | Epic + Hybrid PRD | Issue tracker + PM Workspace | Problem, evidence, commercial/GTM fit, AI risks, success metrics, non-goals |
| **AI Contract** | AI Eval Spec *(when AI)* | PM Workspace | Golden dataset, asymmetric error costs, guardrails, latency/cost envelope, go-live gate |
| **Shippable slice** | User Story (`parent = Epic`) | Issue tracker | Independently valuable user slice with release cut, tracking check, and delivery path |
| **Behavioral contract** | OpenSpec Change (`proposal`, delta `specs`, `design`, optional `tasks`) | Product Repo (`openspec/changes/`) | Zero-ambiguity `GIVEN/WHEN/THEN` scenarios signed off before building; links back via `x-epic`, `x-story`, `x-prd` in `.openspec.yaml` |
| **Living product truth** | OpenSpec Main Specs | Product Repo (`openspec/specs/`) | Current production behavior, updated only when changes ship |

The behavioral spec is the seam. From there, a Story takes one of two equal paths:
- **Path A (Agentic Dev):** adds `tasks.md`, builds Red-Green test-first from the signed-off scenarios, runs deterministic parity and sync scripts, verifies with an independent reviewer pass, and ships through a PR + CI gate.
- **Path B (Engineering Handover):** skips `tasks.md`, enriches the existing Story in your team's story format, links the signed-off Spec as the test contract, and carries over settled product decisions so engineers do not have to re-ask solved questions.

OpenSpec handles the spec schema, validation (`openspec validate --all --strict`), and change tracking. This toolkit calls OpenSpec's CLI directly and adds what a PM workflow needs around it (ambiguity gate, sign-off table, Epic/Story linkage, deterministic parity/sync checks, PR/merge gates, and handover).

## The 18 skills

| Stage | Skill | What it does |
|---|---|---|
| **Setup** | `pm-setup` | Initializes a private PM Workspace (`workspace.yaml`, product/company/strategy context, ARR tiers, tech stack, AI constraints, story standards) |
| **Discovery** | `pm-signals` | Mode A: support/feedback triage with ARR/segment weighting and chunked batching (>100 items); Mode B: qualitative interviews & win/loss synthesis (quotes, mental models, contradictions) |
| **Discovery** | `pm-compete` | Parallel competitor research with strict source tags -> pricing/packaging teardown, DHM moat check, positioning, whitespace, optional sales battlecard |
| **Strategy** | `pm-decision` | 1-2 page Strategy & Decision Memo (Rumelt diagnosis, options incl. Do Nothing, opportunity cost, bounded impact, risks, clear recommendation, revisit trigger) |
| **Discovery** | `pm-prototype` | OST (3+ directions) -> rough drafts -> Assumption Mapping -> UI clickdummy or Non-UI/AI Wizard-of-Oz prototype with quantifiable kill criterion & 5-question test script |
| **Shaping** | `pm-prd` | One-Pager or Full Hybrid PRD (Greenfield interview or Intake/Upgrade of rough drafts) covering Commercial/GTM, Risks/Rollback, and conditional AI Capability specs |
| **AI Quality** | `pm-ai-eval` | Pre-build AI evaluation & guardrail spec: task taxonomy, human-owned golden dataset, asymmetric error costs, failure modes, latency/token cost envelope, fallback UX, go-live gate |
| **Review** | `pm-prd-review` | Parallel senior review lenses (Engineer, Executive, User Researcher, Product Analyst) + automatic 5th Enterprise GTM/Security/Compliance lens when triggered |
| **Slicing** | `pm-slice` | Single-pass vertical Story slicing with Release Cuts (Beta/GA/Follow-up), risk-first sequence, mandatory analytics/instrumentation coverage, and Epic linkage |
| **Planning** | `pm-forecast` | Deterministic Python scripts for day-by-day Monte Carlo sprint forecasts, 4-scenario epic timelines (incl. scope growth), and validated RICE sanity-check ranking |
| **SDD Setup** | `pm-sdd-init` | Sets up any product repo (web, API, CLI, fullstack) with OpenSpec, a repo-specific `AGENTS.md` profile, automated tests, and CI check |
| **Spec** | `pm-spec` | Ambiguity audit -> OpenSpec change (`proposal`, `specs`, `design`) -> Criterion-to-Scenario sign-off table -> `Spec:` commit |
| **Handover** | `pm-handover` | Enriches the Story in team format with linked Spec contract and settled decisions (slices by user value only on unsliced Epics) |
| **Build** | `pm-build` | Red-Green test-first build -> `sdd_check_parity.py` 1:1 scenario-to-test check -> independent adversarial verification |
| **Ship** | `pm-ship` | Syncs delta specs -> `sdd_check_sync.py` verbatim check -> archives -> plain-language push/merge gates -> live check -> closes Story |
| **Docs** | `pm-docs-review` | Recall-first doc proposals from sprints, OpenSpec archives, PR lists, chatbot gaps, or manual edits, with a mandatory feature-flag/GA check behind an approval gate |
| **Launch** | `pm-launch` | Multi-audience launch comms from verified shipped work: external release notes, internal Sales & CS enablement brief, admin/breaking notices, and GTM readiness checklist |
| **Outcome** | `pm-outcome` | Post-launch review vs. PRD metrics with confounders/cohort check, AI telemetry (when relevant), Keep/Iterate/Sunset decision, 5-line exec readout, and next-loop opportunities |

`pm-docs-review` has its own regression eval measuring recall on 29 human-confirmed stories: [evals/docs-classification/](evals/docs-classification/README.md).

## Deterministic scripts (not prose)

Checks and math that should never depend on an LLM eyeballing counts run as tested Python scripts in `scripts/` (covered by `scripts/tests/`):

- `sdd_run.py`: runs repo commands (`openspec`, `git`, `gh`, test runners) inside a target product root without changing the caller's working directory.
- `sdd_check_parity.py`: verifies 1:1 parity between OpenSpec scenario names and active tests (JS/TS, Python, Go, or custom regex; flags skipped tests as failures).
- `sdd_check_sync.py`: verifies before archiving that every `ADDED` and `MODIFIED` requirement and scenario landed verbatim in `openspec/specs/` and every `REMOVED` requirement is gone.
- `forecast_sprint.py`: day-by-day Monte Carlo sprint forecast (with honest fallback to plain historical share when given only per-sprint totals and 1 sprint left).
- `forecast_epic.py`: 4-scenario epic timeline over remaining stories only (`1.0x` base, `0.8x` conservative, `1.2x` optimistic, and configurable `--scope-growth`).
- `rice_prioritizer.py`: strictly validated RICE sanity-check ranking and capacity fit check (explicitly framed as non-dependency-aware).
- `link_skills.py`: registers `skills/` across runtimes without copying files.

## Architecture: tool, workspace, product repo

Three things stay strictly separated so the toolkit works across companies, repos, and AI runtimes:

1. **Tool (`pm-toolkit`, this repo):** Portable `agentskills.io` skills (`skills/*/SKILL.md`), templates, frameworks, and reviewer lenses (`references/`), deterministic scripts (`scripts/`), and evals (`evals/`). Zero company data, never mutated at runtime.
2. **PM Workspace (your private folder):** Holds `workspace.yaml`, `PRODUCT_CONTEXT.md`, company/strategy/AI context, PRDs, decision memos, AI eval specs, discovery prototypes, reports, and captured learnings (`knowledge/`).
3. **Product Repo (each codebase):** Holds its own `AGENTS.md` (stack, test command, merge strategy, deploy model, optional UI/owner rules), `openspec/`, code, tests, and CI check. Someone cloning the product repo without this toolkit can still work spec-first with plain OpenSpec.

Because the skills follow the open `agentskills.io` format with zero vendor-specific tool syntax, one `skills/` folder loads into **Antigravity / Gemini**, **Claude Code**, **OpenAI Codex**, and **Cursor** via `scripts/link_skills.py`.

## Proven in use

Parts of this toolkit come from earlier workflows I used in day-to-day B2B SaaS work; others were built and verified in v2:

**From earlier day-to-day SaaS use (predecessor workflows behind `pm-prd`, `pm-forecast`, `pm-prototype`):**
- Drafting a PRD went from the better part of a day to under an hour, using the interview to structure the thinking instead of starting from a blank template.
- An epic forecast projected 14 sprints for work scheduled for 5, far enough off to trigger a strategic rethink instead of a quiet reschedule.
- A clickable prototype validated an automation redesign that was later built out and shipped as a product feature.

**Verified on the current v2 toolkit:**
- The Path A SDD loop (`pm-spec` -> `pm-build` -> `pm-ship`, including `sdd_check_parity.py` and `sdd_check_sync.py`) shipped real features to a live web PWA and ran end-to-end on a Node.js CLI test repo.
- The `pm-docs-review` classifier holds 100% recall and 94% precision across 29 human-confirmed stories in raw ticket wording ([evals/docs-classification/](evals/docs-classification/README.md)).

## Honest limitations

- Does not replace product judgment. Forecasts assume stable teams and comparable story sizes; automated reviews are a first pass, not sign-off; CI proves scenarios pass, not that you wrote the right scenarios.
- `pm-decision`, `pm-ai-eval`, `pm-launch`, the qualitative mode in `pm-signals`, and the upgraded Input Contract / SaaS+AI sections are covered by automated integrity and script tests, not yet field-tested across multiple quarters with a live team.
- `pm-handover` is verified for story format and zero-loss scenario coverage, not yet measured with a live engineering team over multiple sprints.
- The SDD layer builds on OpenSpec for spec management; my wrapper skills and scripts have so far been tested on single-repo projects (a web PWA and a Node.js CLI repo), not yet across multi-service enterprise repos.
- Requires real context and data to produce sharp output. Without them, skills flag missing context explicitly and fall back to generic output.

## Getting started

See [SETUP.md](SETUP.md) for the 3-step setup (link skills into your agent runtime, run `pm-setup` in your private PM workspace, and optionally run `pm-sdd-init` in any product repo).

**Requirements:** Python 3.10+ (`numpy`, `matplotlib` for forecasting charts), Node.js 22+, Git, GitHub CLI (`gh`, for PR workflows), and `@fission-ai/openspec` (`2.3.0+`) for SDD repos.
