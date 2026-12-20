---
name: pm-forecast
description: Run quantitative PM forecasting and prioritization using deterministic Python scripts: day-by-day Monte Carlo sprint completion forecast, 4-scenario epic timeline forecast, or capacity-aware RICE scoring. Use for sprint planning, roadmap commitments, and backlog prioritization.
---

# PM Forecast & Prioritization

Uses deterministic Python scripts for all arithmetic and charts. Never estimate probabilities or RICE rankings by hand in prose.

## Modes

Choose the mode matching the user's request:
1. **Sprint Forecast** (`scripts/forecast_sprint.py`): probability of completing remaining items in the active sprint using daily historical throughput (preferred) or multi-sprint totals.
2. **Epic Forecast** (`scripts/forecast_epic.py`): 4-scenario timeline estimate (Linear, Velocity 1.0x, Conservative 0.8x, Optimistic 1.2x) for an Epic based on a completed reference Epic.
3. **RICE Prioritization** (`scripts/rice_prioritizer.py`): ranks candidate initiatives/Epics by `(Reach x Impact x Confidence) / Effort` and builds a capacity-checked quarterly roadmap.

## Before You Start

Read `workspace.yaml` in the PM Workspace to determine `tracker.product_project` and `tracker.engineering_project` (or accept manually supplied numbers / CSV input when no tracker is connected).

## Workflow

### Mode 1: Sprint Forecast
1. Confirm target sprint (default: active sprint) and history window (default: last 4 completed sprints; minimum 10 historical working days for daily mode).
2. Fetch Done **Stories** (exclude bugs/subtasks) with resolution dates from `tracker.engineering_project` (or user input) and build the daily done counts across working days (0 for zero-completion days; skip weekends/holidays). Fetch remaining Stories and working days left in the target sprint.
3. Run:
   ```bash
   python ../../scripts/forecast_sprint.py --daily <counts...> --remaining <N> --days-left <D> --sprint-name "<Name>" --output reports/forecasts/<slug>-sprint-forecast.png
   ```
   *(If resolution dates are unavailable, fall back to `--sprint-totals` and state explicitly that the signal is weaker; never call a 1-sprint historical share a simulation.)*
4. Report: bottom-line completion probability + confidence tier, P15/P50/P85 items, days needed at 50%/85%, risk drivers, and descope recommendation.

### Mode 2: Epic Forecast
1. Confirm target Epic key (with total and completed Story count), reference completed Epic (completed Stories and sprints taken), optional module prefix filter, and current sprint number.
2. Run:
   ```bash
   python ../../scripts/forecast_epic.py --reference-name "<Ref>" --reference-stories <R> --reference-sprints <S> --target-name "<Target>" --target-total <T> --target-completed <C> --current-sprint <N> --output reports/forecasts/<slug>-epic-forecast.png
   ```
3. Save a concise markdown summary to `reports/forecasts/<slug>-epic-forecast.md` with assumptions and all 4 scenarios.

### Mode 3: RICE Prioritization
1. Take a CSV (`name,reach,impact,confidence,effort`) or gather candidate items from the user (effort scale: `xs=0.5`, `s=1`, `m=3`, `l=6`, `xl=12` person-months) plus quarterly team capacity in person-months.
2. Run:
   ```bash
   python ../../scripts/rice_prioritizer.py <input.csv> --capacity <C>
   ```
3. Present ranked features, Quick Wins vs. Big Bets, and any over-capacity warnings.

## Rules

- **Scripts do the math:** Always execute the Python script; never eyeball Monte Carlo percentages or RICE scores.
- **State assumptions honestly:** Flag small samples (<10 working days or <5 reference stories) and note that throughput assumes comparable Story sizing.
- **Consistent output location:** Save charts and forecast reports under `reports/forecasts/` in the PM Workspace.
