# Sprint & Epic Forecasting Tools

Probabilistic forecasting tools for sprint completion and epic duration based on historical data.

## Tools Included

1. **Sprint Forecast** - Monte Carlo simulation of the working days left in a sprint
2. **Epic Forecast** - Epic duration forecast based on historical epic velocity

## What It Does

Forecasts the probability of completing the remaining items of a sprint. For each simulated run, the script draws one historical working day (done items that day) for every working day left and adds them up. Thousands of such combinations give the distribution of what the rest of the sprint could deliver.

**Why per day, not per sprint:** with one number per past sprint and one sprint to forecast, a simulation can only redraw those numbers, so the "probability" is just the share of past sprints that reached the target. More runs don't change that. The script therefore:
- simulates **per working day** (daily mode, preferred, works mid-sprint), or
- simulates **per sprint** only across two or more sprints (sprints mode), and
- with one sprint left and only sprint totals, reports the plain historical share and says it isn't a simulation.

The day-by-day result was checked against an exact calculation: 22.4% simulated vs. 21.9% exact for 15 historical days, 6 days left, 10 items remaining.

## How to Use

### Via Slash Command (Recommended)

```
/forecast-sprint
```

Claude fetches daily done counts from Jira, the target sprint's remaining items and days left, runs the script, and presents the result with a chart.

### Direct Script Usage

```bash
# Daily mode (preferred): done items per working day from past sprints
python3 tools/sprint-forecasting/monte_carlo_forecast.py   --daily 0 2 1 3 0 1 2 0 1 2 3 1 0 2 1   --remaining 10 --days-left 6 --sprint-name "Sprint 6"   --output projects/sprint-forecasts/sprint-6-forecast.png

# Sprints mode: per-sprint totals, forecast across several sprints
python3 tools/sprint-forecasting/monte_carlo_forecast.py   --sprint-totals 8 11 9 12 7 --remaining 25 --sprints-left 3
```

**Arguments:**
- `--daily N...` or `--sprint-totals N...`: historical done counts (one of the two, required)
- `--remaining N`, `-r N`: items still to complete (required)
- `--days-left N`: working days left (daily mode)
- `--sprints-left N`: sprints left (sprints mode, default 1)
- `--sprint-name NAME`, `-s NAME`: label for output and chart
- `--simulations N`, `-n N`: runs (default 10,000)
- `--seed N`: fixed random seed for reproducible runs
- `--output PATH`, `-o PATH`: save the chart

## Output

1. **Probability** of completing all remaining items
2. **Confidence level**: 🟢 High / 🟡 Moderate-High / 🟠 Moderate / 🔴 Low
3. **Items likely done** in the time left: P15 (pessimistic), P50, P85 (optimistic)
4. **Time needed** for all remaining items: 50% and 85% chance
5. **Chart**: distribution of items done, target marked

## Methodology

1. Collect historical throughput: done Stories per working day (or per sprint)
2. Each run: draw one historical day for each working day left, with replacement, and sum
3. Probability = share of runs where the sum reaches the remaining items
4. Separately, keep drawing days until the remaining items are reached: that gives the days needed

**Assumptions:** comparable work across sprints, stable team capacity, past days are representative.

**Limitations:**
- Needs at least 10 historical working days (about two sprints); more is better
- Days are drawn independently, so streaks (e.g. a release week) are smoothed out
- Counts Stories, not story points
- Scope added mid-sprint has to be added to the remaining items by re-running

## Confidence Levels

| Probability | Level | Meaning |
|-------------|-------|---------|
| ≥85% | 🟢 HIGH | Very likely to complete |
| 70-84% | 🟡 MODERATE-HIGH | Good chance |
| 50-69% | 🟠 MODERATE | About 50/50 |
| <50% | 🔴 LOW | Unlikely to complete |

## File Organization

```
projects/sprint-forecasts/
├── sprint-6-forecast.png   # chart
└── sprint-6-summary.md     # optional summary
```

## Dependencies

```bash
pip3 install numpy matplotlib
```

## When to Use

**Good use cases:** sprint planning ("can we commit to this?"), mid-sprint check-ins, multi-sprint delivery questions.

**Not ideal for:** the first sprints of a new team, major capacity changes, very different work types.

## Example Output

```
Probability of completing all 10 items: 22.4%
Confidence: LOW (Unlikely to complete all items)

Items completed in the working days left:
  pessimistic (P15): 5   median (P50): 8   optimistic (P85): 10

Working days needed for all 10 items:
  50% chance within 8, 85% chance within 11
```

## Troubleshooting

- **"Need at least 10 historical working days"**: collect more history, or use sprints mode with a warning
- **"ModuleNotFoundError: numpy"**: `pip3 install numpy matplotlib`
- **"Need at least 1 remaining item"**: the sprint is done

---

# Epic Forecasting Tool

Forecast epic completion timeline based on historical epic velocity and story count comparison.

## What It Does

Uses completed epic data to forecast how many sprints a new epic will take. The tool:
- Compares target epic size to a reference epic
- Calculates epic velocity from historical data
- Analyzes team capacity allocation
- Generates 4 forecast scenarios (linear, velocity-based, conservative, optimistic)
- Creates comparative visualizations
- Provides milestone checkpoints and descoping recommendations

## How to Use

### Via Slash Command (Recommended)

```
/forecast-epic
```

Claude will:
1. Ask for target epic and reference epic (keys or URLs)
2. Fetch epic data and all stories from Jira
3. Calculate epic velocity and size comparison
4. Run 4 forecast scenarios
5. Present results with chart, insights, and recommendations

### Direct Script Usage

```bash
python3 tools/sprint-forecasting/epic_forecast_reusable.py \
  --reference-name "Epic Name" \
  --reference-stories N \
  --reference-sprints N \
  --target-name "Target Epic" \
  --target-total N \
  --target-completed N \
  --current-sprint N \
  [--throughput N N N...] \
  [--output PATH]
```

**Arguments:**
- `--reference-name`: Name of completed reference epic (required)
- `--reference-stories`: Stories completed in reference epic (required)
- `--reference-sprints`: Sprints reference epic took (required)
- `--target-name`: Name of target epic to forecast (required)
- `--target-total`: Total stories in target epic (required)
- `--target-completed`: Stories already done (default: 0)
- `--current-sprint`: Current sprint number (required)
- `--throughput`: Historical sprint throughput (optional, enables capacity analysis)
- `--output`: Path to save chart (optional)

**Example:**
```bash
python3 tools/sprint-forecasting/epic_forecast_reusable.py \
  --reference-name "[Reference Epic] v1" \
  --reference-stories 21 \
  --reference-sprints 5 \
  --target-name "[Target Epic]" \
  --target-total 33 \
  --target-completed 2 \
  --current-sprint 5 \
  --throughput 4 9 19 12 \
  --output outputs/unified-inbox-forecast.png
```

## Output

The tool provides:

1. **Sprint Estimate**: X-Y sprints needed (range and average)
2. **Completion Sprint**: Expected completion sprint number
3. **Reference Epic Summary**: Velocity and duration of completed epic
4. **Target Epic Analysis**: Size comparison and remaining work
5. **Team Capacity Breakdown**: Epic work vs other work allocation
6. **Four Scenarios**: Linear, velocity-based, conservative, optimistic
7. **Visualization Chart**: Story comparison and scenario breakdown
8. **Key Insights**: Size ratio, capacity analysis, risk factors
9. **Recommendations**: Target planning, checkpoints, descoping options

## Forecast Scenarios

The tool generates 4 scenarios to provide a range of estimates:

### 1️⃣ Linear Projection
- **Formula:** Reference sprints × (Target stories / Reference stories)
- **Use when:** Epics have similar complexity
- **Assumption:** Work scales linearly with story count

### 2️⃣ Velocity-Based
- **Formula:** Remaining stories / Epic velocity
- **Use when:** Team composition and velocity are stable
- **Assumption:** Historical epic velocity continues

### 3️⃣ Conservative (Complexity Adjusted)
- **Formula:** Remaining stories / (Epic velocity × 0.8)
- **Use when:** Target epic is more complex or described as "much bigger"
- **Assumption:** 20% slower velocity due to complexity

### 4️⃣ Optimistic (Learning Curve)
- **Formula:** Remaining stories / (Epic velocity × 1.2)
- **Use when:** Team has learned from reference epic
- **Assumption:** 20% faster velocity due to experience

## Methodology

**Epic Velocity Calculation:**
1. Count stories completed in reference epic
2. Count sprints reference epic took
3. Epic velocity = Stories / Sprints

**Capacity Analysis (Optional):**
1. Fetch historical total sprint throughput
2. Calculate: Epic capacity ratio = Epic velocity / Total throughput
3. Shows % of sprint dedicated to epic work vs other work (bugs, support, etc.)

**Forecasting:**
1. Calculate size ratio: Target stories / Reference stories
2. Run 4 scenarios with different velocity assumptions
3. Average scenarios for recommended forecast
4. Generate completion sprint range (optimistic → conservative)

**Assumptions:**
- Stories are relatively comparable in size/complexity
- Team capacity remains consistent
- Reference epic is representative of future work
- No major process or team changes

**Limitations:**
- Requires completed reference epic (minimum 5 stories recommended)
- Assumes similar work domain and technical stack
- Story count may not reflect true complexity differences
- Single reference epic provides limited historical data

## When to Use

**Good use cases:**
- Planning new epic based on recently completed similar epic
- Setting deadline expectations with stakeholders
- Evaluating epic scope against team capacity
- Deciding whether to descope before starting
- Mid-epic re-forecasting based on actual progress

**Not ideal for:**
- No comparable completed epic exists
- Epic has < 5 stories defined
- Completely different work domain or technology
- Major team composition changes since reference epic

## Example Output

```
🎯 UNIFIED INBOX (TARGET)
  Total stories: 33
  Remaining: 31 stories
  Size vs Reference: 1.6x larger

📈 TEAM CAPACITY ANALYSIS
  Epic velocity: 4.2 stories/sprint
  Epic capacity ratio: 38% of sprint work goes to epic

💡 RECOMMENDED FORECAST
  Estimated sprints needed: 7.7 sprints (range: 6.2 - 9.2)
  Expected completion: Sprint 13
  Completion range: Sprint 11 (optimistic) - Sprint 14 (conservative)
```

## Milestone Checkpoints

The tool automatically suggests checkpoints for tracking progress:

| Sprint | Checkpoint | % Complete | Purpose |
|--------|------------|------------|---------|
| +2 | Early checkpoint | 25-30% | Early velocity validation |
| +4 | Mid-point review | 50% | Make descope decisions |
| +6 | Final push | 75% | Confirm last stories |
| +8 | Target completion | 100% | Planned finish |

## Descoping Strategy

The tool recommends identifying 20-30% of stories as potential v2 candidates:

**Good descoping candidates:**
- Nice-to-have features
- Research or spike stories
- Separate feature areas
- Enhancements vs core functionality
- Low user impact items

**Keep in v1:**
- Core functionality
- Must-haves for minimum viable epic
- High user/business impact
- Dependencies for other work

## File Organization

Forecasts are saved to:
```
projects/sprint-forecasts/
├── <epic-name>-forecast-summary.md    # Detailed report
└── <epic-name>-forecast.py            # Script with embedded data (if generated)

tools/sprint-forecasting/outputs/
└── <epic-name>-forecast.png           # Visualization chart
```

## Integration with Jira

The `/forecast-epic` command automatically:
- Fetches epic metadata (status, dates, description)
- Retrieves all child stories/bugs
- Counts completed vs remaining work
- Calculates size comparison
- Uses sprint throughput data for capacity analysis
- No manual counting required

## Tips for Best Results

1. **Choose recent reference**: Use recently completed epic (< 6 months old)
2. **Similar domain**: Compare similar types of work (feature vs feature, infrastructure vs infrastructure)
3. **Same team**: Reference epic should be from same team composition
4. **Complete epic**: Reference epic must be fully done, not partially complete
5. **Define scope**: Target epic should have most/all stories defined upfront
6. **Re-forecast**: Update forecast every 2-3 sprints with actual velocity
7. **Use checkpoints**: Review at suggested milestones and adjust

## Example Workflow

1. **Sprint 1**: Complete Epic A (21 stories, 5 sprints)
2. **Sprint 5**: Plan Epic B (33 stories)
3. **Run forecast**:
   ```
   /forecast-epic
   Reference: Epic A ([PRODUCT_PROJECT]-40)
   Target: Epic B ([PRODUCT_PROJECT]-34)
   ```
4. **Get results**: 7-8 sprints, completion Sprint 12-13
5. **Sprint 7**: First checkpoint - validate velocity
6. **Sprint 9**: Mid-point review - make descope decisions if needed
7. **Sprint 11**: Final push - confirm last stories
8. **Sprint 13**: Target completion

## Troubleshooting

**"Reference epic has only X stories. Forecast may be less accurate."**
- Ideally use reference epic with 10+ stories
- Small epics (< 5 stories) provide limited data
- Consider using average of multiple completed epics

**"Target epic has no stories yet"**
- Define epic scope first (create stories/bugs)
- Forecast requires knowing target size
- Can run rough estimate with story count guess

**Forecast seems off after few sprints**
- Re-run forecast with actuals
- Adjust complexity factor if velocity different than expected
- May need to descope if significantly behind

**Reference and target epics very different**
- Warning: Forecast may be inaccurate
- Consider finding more comparable reference
- Or adjust complexity factor manually

---

**Created:** January 26-28, 2026
**Based on:** Historical epic velocity and Monte Carlo simulation methodologies
**Part of:** PM Toolkit Phase 2 - Custom Skills & Slash Commands
