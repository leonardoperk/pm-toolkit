---
description: "Monte Carlo sprint completion forecast from historical daily throughput"
---

# Sprint Completion Forecast Command

You are executing the `/forecast-sprint` command. It forecasts the probability of completing the remaining items of a sprint by simulating the working days left, day by day, from the team's historical throughput.

**Why day by day:** with one number per past sprint and one sprint to forecast, a simulation can only redraw those numbers; the "probability" is then just the share of past sprints that reached the target. Combining one random historical day per remaining working day gives a real distribution, and it works mid-sprint.

## Workflow

### 1. Gather Information

Ask only for the sprint to forecast (default: the active sprint). Use the last 4 completed sprints as history unless the user says otherwise (minimum 2).

### 2. Fetch Historical Daily Throughput

For each historical sprint, fetch the stories that reached Done, with their resolution date:

```jql
project = [ENG_PROJECT] AND type = Story AND sprint = "Sprint X" AND status = Done
```

Count done stories per **working day** of that sprint (days with zero count as 0, weekends and holidays don't count). The result is one list of daily done counts across all historical sprints.

**Count only Stories that reached Done.** No bugs, no subtasks.

If resolution dates aren't available, fall back to per-sprint totals (Step 4, sprints mode) and say that the forecast is weaker.

### 3. Fetch the Target Sprint

```jql
project = [ENG_PROJECT] AND type = Story AND sprint = "Sprint X"
```

From it: total, done, **remaining** stories, and the **working days left** until the sprint ends (at sprint start: the full sprint length).

### 4. Run the Forecast

Use `tools/sprint-forecasting/monte_carlo_forecast.py`:

```bash
# Preferred: daily mode
python3 tools/sprint-forecasting/monte_carlo_forecast.py --daily [daily counts...] \
  --remaining [N] --days-left [D] --sprint-name "Sprint X" \
  --output projects/sprint-forecasts/sprint-x-forecast.png

# Fallback, only per-sprint totals available
python3 tools/sprint-forecasting/monte_carlo_forecast.py --sprint-totals [totals...] \
  --remaining [N] --sprints-left [S] --sprint-name "Sprint X"
```

In sprints mode with one sprint left, the script doesn't simulate: it reports the plain share of past sprints that reached the target, flagged as a rough signal. Pass that on as it is; don't call it a simulation.

The script returns: completion probability, confidence level, the range of items likely done in the days left (P15 / P50 / P85), and how many days the remaining items would take (50% / 85%).

### 5. Present Results

1. **Bottom line:** X% probability of completing the remaining items of Sprint Y
2. **Data:** history used (sprints, working days, mean per day), target sprint scope (total, done, remaining, days left)
3. **Forecast:** probability, confidence level, P15 / P50 / P85 items, days needed at 50% and 85%, chart
4. **Insights:** gap between remaining items and the likely range; what drives the risk (variability, many zero days)
5. **Recommendations:** what to descope or escalate, and when to re-run

### 6. Save Artifacts

Save to `projects/sprint-forecasts/`:
- Chart: `sprint-x-forecast.png`
- Summary (optional): `sprint-x-summary.md`

## Confidence Levels

- **🟢 HIGH** (≥85%): Very likely to complete
- **🟡 MODERATE-HIGH** (70-84%): Good chance of completion
- **🟠 MODERATE** (50-69%): About 50/50
- **🔴 LOW** (<50%): Unlikely to complete all items

## Error Handling

- Fewer than 10 historical working days (about two sprints): say so and stop, or use sprints mode with a clear warning
- Target sprint has no scope yet: explain that committed items are needed
- Jira connection fails: clear error message
- Python dependencies missing: `pip3 install numpy matplotlib`

## Notes

- Throughput counts Stories only, not story points; it assumes comparable work across sprints
- Re-run mid-sprint: the days left shrink, the forecast sharpens
- `--seed` makes a run reproducible, e.g. to compare before and after a scope change
