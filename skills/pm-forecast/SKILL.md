---
name: pm-forecast
description: Run quantitative PM delivery forecasting and prioritization sanity checks using deterministic Python scripts: day-by-day Monte Carlo sprint forecasts, 4-scenario epic timelines (including scope growth), and strictly validated RICE ranking. Never estimates probabilities or scores by hand.
---

# PM Forecast & Prioritization

Uses deterministic Python scripts for all arithmetic and charts. Never estimate probabilities, completion sprints, or RICE scores by hand in prose.

## Input Contract

- **Accepted channels:** Tracker API/MCP (`workspace.yaml -> tracker.engineering_project` / `product_project`), CSV/JSON export, or numbers supplied directly in chat. Works standalone without `workspace.yaml`.
- **Hard minimum:**
  - *Sprint Forecast:* >= 10 historical daily done counts (preferred) + remaining items + working days left (or >= 2 sprint totals as weaker fallback).
  - *Epic Forecast:* Completed reference Epic (stories + sprints taken), target total + completed stories, and current sprint.
  - *RICE Check:* Candidate items with numeric `reach`, valid `impact`/`confidence`/`effort`, and positive quarterly `capacity` (person-months).
- **Graceful degradation:** If daily resolution dates are unavailable, fall back to `--sprint-totals` and state the weaker confidence explicitly. If reference Epic has < 5 stories or sample < 10 days, surface the warning prominently instead of hiding it.

## Script Resolution Rule (Important)

Resolve script paths relative to **this skill file's toolkit root** (`<pm-toolkit-root>/scripts/`), **not** relative to your current working directory (which is usually the PM Workspace). Script links for reference:
- [forecast_sprint.py](../../scripts/forecast_sprint.py)
- [forecast_epic.py](../../scripts/forecast_epic.py)
- [rice_prioritizer.py](../../scripts/rice_prioritizer.py)

## Before You Start

Read `workspace.yaml` (if present) to resolve `tracker.product_project` and `tracker.engineering_project`. Confirm mode (`Sprint Forecast`, `Epic Forecast`, or `RICE Sanity Check`).

## Workflow

### Mode 1: Sprint Forecast (Monte Carlo)
1. Confirm target sprint (default: active sprint) and history window (default: last 4 completed sprints; >= 10 historical working days for daily mode).
2. Gather Done **Stories** (exclude bugs/subtasks) with resolution dates and build daily done counts across working days (`0` for zero-completion days; skip weekends/holidays). Gather remaining Stories and working days left.
3. Run:
   ```bash
   python "<pm-toolkit-root>/scripts/forecast_sprint.py" --daily <counts...> --remaining <N> --days-left <D> --sprint-name "<Name>" --output "reports/forecasts/<slug>-sprint-forecast.png"
   ```
   *(Fallback without resolution dates: `--sprint-totals <totals...> --sprints-left <K>`. Never call a 1-sprint historical share a simulation.)*
4. Report: completion probability + confidence tier, P15/P50/P85 items, days needed at 50%/85%, **sprint-end clustering caveat** (if stories typically close in the final 2-3 days, mid-sprint daily draws overestimate predictability), risk drivers, and descope recommendation.

### Mode 2: Epic Forecast (4 Scenarios Over Remaining Stories)
1. Confirm target Epic (total and completed Stories), completed reference Epic (Stories and sprints taken), optional scope-growth rate (default `0.25` = +25% discovered scope on remaining stories), and current sprint number.
2. Run:
   ```bash
   python "<pm-toolkit-root>/scripts/forecast_epic.py" --reference-name "<Ref>" --reference-stories <R> --reference-sprints <S> --target-name "<Target>" --target-total <T> --target-completed <C> --current-sprint <N> --scope-growth <0.25> --output "reports/forecasts/<slug>-epic-forecast.png"
   ```
3. All 4 scenarios project **remaining stories only** (never double-counting completed work): Base Velocity (`1.0x`), Conservative (`0.8x`), Optimistic (`1.2x`), and Scope Growth (`+25%` default on remaining).
4. Save a concise markdown summary to `reports/forecasts/<slug>-epic-forecast.md` with reference-sizing assumptions and the full range.

### Mode 3: RICE Prioritization (Sanity-Check Filter Only)
RICE is a **rough ranking heuristic**, not a dependency-aware roadmap. Raw RICE systematically favors high-reach/low-effort tweaks over enterprise ARR blockers, security debt, and platform bets.
1. Take a CSV (`name,reach,impact,confidence,effort`) or gather items (`impact`: `massive|high|medium|low|minimal`; `confidence`: `high|medium|low`; `effort`: `xs=0.5|s=1|m=3|l=6|xl=12` person-months) plus quarterly team capacity in person-months (`> 0`).
2. Run:
   ```bash
   python "<pm-toolkit-root>/scripts/rice_prioritizer.py" "<input.csv>" --capacity <C>
   ```
   *(Invalid values now fail loudly instead of silently falling back to defaults. Fix invalid rows explicitly.)*
3. Present ranked items, Quick Wins vs. Big Bets, and Capacity Fit warnings **paired with strategic overrides**: explicitly note ARR/churn-tier blockers, dependencies, and active strategic bets (`config/strategy-context.md`) before committing any quarter plan.

## Rules

- **Scripts do the math:** Always execute the Python script; never eyeball percentages or scores.
- **Honest assumptions & uncertainty:** Report ranges, sample-size warnings, and clustering/RICE caveats visibly.
- **Consistent output location:** Save charts and reports under `reports/forecasts/` in the PM Workspace.
