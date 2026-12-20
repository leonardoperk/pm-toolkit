# PM Toolkit

A portable, LLM-agnostic PM setup covering the full loop from discovery to production. It connects classic product management workflows (customer signals, competitive research, discovery prototyping, PRDs, story slicing, forecasting, docs review, outcome tracking) with Spec-Driven Development on top of [OpenSpec](https://github.com/Fission-AI/OpenSpec).

I built this for my own work because no off-the-shelf setup fit how I actually work. This repo holds the generic tool layer: zero company data, ready to plug into a private PM workspace and any product code repository.

## How the pieces connect

```text
DISCOVERY (PM Workspace)               SLICING                  SPEC (Product Repo)
pm-signals / pm-compete                pm-slice                 pm-spec
pm-prototype (OST + Assumptions)  -->  Epic -> Linked Stories -> 1 Story = 1 OpenSpec Change
pm-prd -> pm-prd-review                pm-forecast / RICE       (zero ambiguity, mapping-table sign-off)
                                                                       |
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
                                                       POST-LAUNCH & LOOP CLOSURE
                                                       pm-docs-review | pm-release-notes | pm-outcome
```

Discovery and delivery are not forced into one rigid pipeline. Small, clear features enter straight at `Story -> pm-spec`. Bug fixes that only restore existing behavior, refactors, and token tweaks skip OpenSpec completely.

## Epics, Stories, and OpenSpec

Each layer has one job:

| Layer | Artifact | Lives where | Job |
|---|---|---|---|
| **Initiative** | Epic + Hybrid PRD | Issue tracker + PM Workspace | Problem, evidence, success metrics, non-goals |
| **Shippable slice** | User Story (`parent = Epic`) | Issue tracker | Independently valuable user slice, backlog and forecasting unit |
| **Behavioral contract** | OpenSpec Change (`proposal`, delta `specs`, `design`, optional `tasks`) | Product Repo (`openspec/changes/`) | Zero-ambiguity `GIVEN/WHEN/THEN` scenarios signed off before building; links back via `x-epic`, `x-story`, `x-prd` in `.openspec.yaml` |
| **Living product truth** | OpenSpec Main Specs | Product Repo (`openspec/specs/`) | Current production behavior, updated only when changes ship |

The behavioral spec is the seam. From there, a Story takes one of two equal paths:
- **Path A (Agentic Dev):** adds `tasks.md`, builds Red-Green test-first from the signed-off scenarios, runs deterministic parity and sync scripts, verifies with an independent reviewer pass, and ships through a PR + CI gate.
- **Path B (Engineering Handover):** skips `tasks.md`, enriches the existing Story in your team's story format, links the signed-off Spec as the test contract, and carries over settled product decisions so engineers do not have to re-ask solved questions.

OpenSpec handles the spec schema, validation (`openspec validate --all --strict`), and change tracking. This toolkit does not reimplement OpenSpec; its skills call OpenSpec's CLI directly and add what a PM workflow needs around it (ambiguity gate, sign-off table, Epic/Story linkage, deterministic parity/sync checks, PR/merge gates, and handover).

## The 16 skills

| Stage | Skill | What it does |
|---|---|---|
| **Setup** | `pm-setup` | Initializes a private PM Workspace (`workspace.yaml`, product/company context, tech stack, story standards) without touching the tool repo |
| **Discovery** | `pm-signals` | Reads a batch of support tickets or customer feedback in one pass -> ranked bugs, feature requests, pain points, gaps, candidate opportunities |
| **Discovery** | `pm-compete` | Parallel per-competitor research with source tags -> comparison matrix, positioning angles, whitespace opportunities |
| **Discovery** | `pm-prototype` | Opportunity Solution Tree (3+ directions) -> rough drafts -> Assumption Mapping -> clickable prototype and `brief.md` outside the prod repo |
| **Discovery** | `pm-prd` | Conversational problem-first Hybrid PRD and tracker Epic creation |
| **Discovery** | `pm-prd-review` | Four independent review lenses in parallel (engineer, executive, user researcher, product analyst) |
| **Slicing** | `pm-slice` | Slices a PRD into independently valuable Stories in one pass, linked to the parent Epic and tagged with delivery path |
| **Planning** | `pm-forecast` | Runs deterministic Python scripts for day-by-day Monte Carlo sprint forecasts, 4-scenario epic timelines, and capacity-aware RICE scoring |
| **SDD Setup** | `pm-sdd-init` | Sets up any product repo (web, API, CLI, fullstack) with OpenSpec, a repo-specific `AGENTS.md` profile, automated tests, and CI check |
| **Spec** | `pm-spec` | Ambiguity audit -> OpenSpec change (`proposal`, `specs`, `design`) -> Criterion-to-Scenario sign-off table -> `Spec:` commit |
| **Handover** | `pm-handover` | Enriches the Story in team format with linked Spec contract and settled decisions (slices by user value only on unsliced Epics) |
| **Build** | `pm-build` | Red-Green test-first build -> `sdd_check_parity.py` 1:1 scenario-to-test check -> independent adversarial verification |
| **Ship** | `pm-ship` | Syncs delta specs -> `sdd_check_sync.py` verbatim check -> archives -> plain-language push/merge gates -> live check -> closes Story |
| **Docs** | `pm-docs-review` | Checks shipped sprints, archived OpenSpec changes, or chatbot gaps -> recall-first doc update proposals behind an approval gate |
| **Comms** | `pm-release-notes` | Turns completed sprints or archived OpenSpec changes into customer-facing release notes |
| **Outcome** | `pm-outcome` | Compares a shipped Epic's actual metrics and support signals against the original PRD Success Metrics, feeding learnings back into discovery |

`pm-docs-review` has its own regression eval measuring recall on 29 human-confirmed stories: [evals/docs-classification/](evals/docs-classification/README.md).

## Deterministic scripts (not prose)

Checks that should never depend on an LLM eyeballing counts run as tested Python scripts in `scripts/` (covered by `scripts/tests/`):

- `sdd_run.py`: runs repo commands (`openspec`, `git`, `gh`, test runners) inside a target product root without changing the caller's working directory.
- `sdd_check_parity.py`: verifies 1:1 parity between OpenSpec scenario names and active tests (JS/TS, Python, Go, or custom regex; flags skipped tests as failures).
- `sdd_check_sync.py`: verifies before archiving that every `ADDED` and `MODIFIED` requirement and scenario landed verbatim in `openspec/specs/` and every `REMOVED` requirement is gone.
- `forecast_sprint.py`, `forecast_epic.py`, `rice_prioritizer.py`: sprint Monte Carlo, 4-scenario epic timelines, and capacity-checked RICE prioritization.
- `link_skills.py`: registers `skills/` across runtimes without copying files.

## Architecture: tool, workspace, product repo

Three things stay strictly separated so the toolkit works across companies, repos, and AI runtimes:

1. **Tool (`pm-toolkit`, this repo):** Portable `agentskills.io` skills (`skills/*/SKILL.md`), templates, reviewer lenses (`references/`), deterministic scripts (`scripts/`), and evals (`evals/`). Zero company data, never mutated at runtime.
2. **PM Workspace (your private folder):** Holds `workspace.yaml`, `PRODUCT_CONTEXT.md`, company context, PRDs, discovery prototypes, reports, and captured learnings (`knowledge/`).
3. **Product Repo (each codebase):** Holds its own `AGENTS.md` (stack, test command, merge strategy, deploy model, optional UI/owner rules), `openspec/`, code, tests, and CI check. Someone cloning the product repo without this toolkit can still work spec-first with plain OpenSpec.

Because the skills follow the open `agentskills.io` format with zero vendor-specific tool syntax, one `skills/` folder loads into **Antigravity / Gemini**, **Claude Code**, **OpenAI Codex**, and **Cursor** via `scripts/link_skills.py`.

## Outcomes from my own use

- Drafting a PRD went from the better part of a day to under an hour. The interview structures the thinking instead of leaving me staring at a blank template.
- An epic forecast projected 14 sprints for work that had been scheduled for 5, far enough off that it triggered a strategic rethink instead of a quiet reschedule.
- A clickable prototype built with this workflow validated an automation redesign that was later built out and shipped as a product feature.
- Building and maintaining my own tooling became routine; this repo is part of that.

## Honest limitations

- It does not replace product judgment. Forecasts assume stable teams and comparable story sizes; automated reviews are a first pass, not sign-off; CI proves scenarios pass, not that you wrote the right scenarios.
- `pm-handover` has been validated for story format and zero-loss scenario coverage, not yet measured with a live engineering team over multiple sprints.
- The v2 SDD scripts and full Path A loop have been tested on a real web PWA (`sdd_check_parity.py`, `sdd_check_sync.py`) and end-to-end on a Node.js CLI test repo; multi-service enterprise repos remain unverified.
- Requires real context and data to be useful. An unconfigured workspace produces generic output.

## Getting started

See [SETUP.md](SETUP.md) for the 3-step setup (link skills into your agent runtime, run `pm-setup` in your private PM workspace, and optionally run `pm-sdd-init` in any product repo).

**Requirements:** Python 3.10+ (`numpy`, `matplotlib` for forecasting charts), Node.js 22+, Git, GitHub CLI (`gh`, for PR workflows), and `@fission-ai/openspec` (`2.3.0+`) for SDD repos.
