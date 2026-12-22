---
name: pm-prototype
description: Turn an opportunity, ticket, or PRD section into a discovery prototype (UI clickdummy OR non-UI/AI Wizard-of-Oz/eval prototype): diverge across 3+ distinct directions (OST), map differentiating assumptions, commit to one direction or A/B pair with a quantifiable kill criterion and unbiased test script, and test before writing specs or production code.
---

# PM Prototype (Discovery Prototype)

Validates **desirability, output quality, and direction** outside the production repository before spending engineering or SDD capacity. Treats **UI clickdummies** and **Non-UI / AI prototypes** as equal first-class paths.

## Input Contract

- **Accepted channels:** Opportunity from `pm-signals` / `pm-compete`, tracker ticket, PRD section, rough concept note, or anonymized sample dataset (for AI/non-UI prototypes). Works standalone without `workspace.yaml`.
- **Hard minimum:** A user problem/request plus who experiences it. If only a feature wish is supplied ("add an AI summary button"), reframe it into an underlying opportunity before building anything.
- **Graceful degradation:** Optional `workspace.yaml`, Figma/component library, `config/design-system.md`, and real anonymized inputs. If no design system exists, use clean neutral styling (never invent fake branding). If no real sample inputs exist for an AI prototype, mark test outputs as `synthetic-only -> validate on real anonymized data before pm-ai-eval`.

## Before You Start

1. Read `workspace.yaml`, `config/design-system.md` (if present), and [assumption-mapping-matrix.md](../../references/frameworks/assumption-mapping-matrix.md).
2. Set folder: `projects/prototypes/[slug]/` in the PM Workspace. If `brief.md` already exists there, resume at Step 5 (Feedback Loop) instead of restarting.

## Workflow

### 1. Reframe Request into Opportunity (Diverge)
- Separate the requested solution from the underlying **opportunity** (one sentence, user need, zero solution inside).
- Clarify who has the problem, frequency, current workaround, and what counts as a meaningful win vs. wasted build.
- Propose **3+ genuinely distinct directions** (e.g. requested flow, minimal 80/20 version, structurally different/automated flow). Never propose cosmetic variations of one idea.

### 2. Rough Drafts (Pick Track Per Direction)
Build quick, disposable drafts in `projects/prototypes/[slug]/drafts/`:
- **UI Track:** Plain-styled interactive HTML draft (fake data, core interaction only, no design-system polish yet).
- **Non-UI / AI Track:** Wizard-of-Oz output examples, manual prompt/rule runs against 5-10 realistic anonymized inputs (showing *both* good cases and failure/edge cases), or a concise input-to-output workflow mock.

Walk through drafts with the PM; revise, merge, or drop until strong candidates remain.

### 3. Assumption Mapping & Direction Commit
- List only assumptions that **differ** between remaining directions and map them on Importance x Evidence (`assumption-mapping-matrix.md`).
- Commit to **one direction** when deciding assumptions are well-backed or cheaply testable; pick an **A/B pair** only when a behavioral leap of faith can genuinely be observed during testing.
- Write and confirm `projects/prototypes/[slug]/brief.md`:
  - Opportunity, Prototype Track (`UI` | `Non-UI / AI` | `Hybrid`), Chosen Direction (or A/B), User & Job, Core Flow (3-6 steps), Out of Scope, Assumption Matrix, and:
  - **Quantifiable `Decides if` (Pass / Kill Criterion):** concrete observable threshold (e.g. *"4 of 5 target users complete task X without help and rate output trustworthy enough to skip manual rework"*, or *"draft quality needs zero factual edits on >= 8 of 10 real tickets"*).
  - **5-Question Unbiased Test Script:** task-first, past-behavior anchored, zero leading questions ("would you use this?" is banned).

### 4. Build & Verify Prototype
- **UI Clickdummy:** Connect design system in priority order (Figma integration -> read-only component library -> `config/design-system.md` -> neutral plain styling). Build playable flow in `projects/prototypes/[slug]/` (`a/` and `b/` for A/B) with realistic fake data (zero real customer PII), no backend/auth. Open in browser, click every step, fix dead clicks.
- **Non-UI / AI Prototype:** Build a runnable, side-by-side input/output review artifact (HTML or Markdown/notebook) on realistic anonymized examples, explicitly exposing error modes, latency expectations, and human override/fallback moments. Hand off to **`pm-ai-eval`** if testing reveals quality/error-cost sensitivity that needs a full golden set.

### 5. Hand Over & Feedback Loop
Summarize direction, track, `Decides if`, 5-question test script, click/review path, out-of-scope items, and files.
- **When feedback returns:** score strictly against `Decides if`:
  - *Holds:* record verdict in `brief.md`; feed into `pm-prd` (multi-story bet), `pm-ai-eval` (AI output contract), or `pm-spec` (single Story).
  - *A/B winner:* archive loser under `archive/`, record winner.
  - *Fails:* record why in `brief.md` and return to Step 1 with the new evidence.

## Rules

- **Diverge before converging:** Never build a polished clickdummy or full prompt pipeline before committing to a direction.
- **Discovery only, never production code:** Discovery prototypes live in `projects/prototypes/` and are **never** committed to a product repository.
- **No leading test questions & no real PII:** Test observable tasks/outputs, and anonymize all customer data.
