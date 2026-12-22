#!/usr/bin/env python3
"""
Monte Carlo forecast for sprint completion, based on historical throughput.

Why day by day: if you only have one number per past sprint and ask about one
whole sprint, a "simulation" can only redraw those numbers. The result is just
the share of past sprints that reached the target, and more runs change nothing.
A simulation adds information only when it combines several random draws:

  daily mode    Draw one historical working day for each working day left in
                the sprint and add them up. Works mid-sprint, and the
                combinations give a real distribution.
  sprints mode  Draw one historical sprint for each sprint left and add them
                up. For forecasts across two or more sprints.

With one sprint left and only per-sprint totals, the script says so and reports
the plain historical share instead of pretending to simulate.

Examples:
  # 6 working days left, 10 items remaining, daily done counts from past sprints
  python scripts/forecast_sprint.py --daily 0 2 1 3 0 1 2 0 1 2 3 1 0 2 1 --remaining 10 --days-left 6

  # 3 sprints left for 25 items, per-sprint totals
  python scripts/forecast_sprint.py --sprint-totals 8 11 9 12 7 --remaining 25 --sprints-left 3
"""

import argparse
import sys

import numpy as np

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def confidence_label(probability):
    if probability >= 85:
        return "HIGH", "Very likely to complete"
    if probability >= 70:
        return "MODERATE-HIGH", "Good chance of completion"
    if probability >= 50:
        return "MODERATE", "About 50/50"
    return "LOW", "Unlikely to complete all items"


def simulate(samples, periods_left, remaining, num_simulations, rng, max_periods):
    """Sum `periods_left` random draws per run; also how many periods the rest would take."""
    samples = np.asarray(samples)
    draws = rng.choice(samples, size=(num_simulations, periods_left))
    completed = draws.sum(axis=1)
    probability = float((completed >= remaining).mean() * 100)

    long_draws = rng.choice(samples, size=(num_simulations, max_periods)).cumsum(axis=1)
    reached = long_draws >= remaining
    needed = np.where(reached.any(axis=1), reached.argmax(axis=1) + 1, max_periods + 1)
    return completed, probability, needed


def run_forecast(
    remaining,
    daily=None,
    days_left=None,
    sprint_totals=None,
    sprints_left=1,
    sprint_name="Sprint",
    num_simulations=10_000,
    seed=None,
    output_path=None,
):
    if remaining < 1:
        raise ValueError("Need at least 1 remaining item")
    rng = np.random.default_rng(seed)

    if daily is not None:
        if len(daily) < 10:
            raise ValueError("Need at least 10 historical working days (about two sprints)")
        if not days_left or days_left < 1:
            raise ValueError("--days-left is required in daily mode")
        mode, samples, periods_left, unit = "daily", daily, days_left, "working days"
    else:
        if not sprint_totals or len(sprint_totals) < 2:
            raise ValueError("Need at least 2 historical sprints")
        mode, samples, periods_left, unit = "sprints", sprint_totals, sprints_left, "sprints"

    print("=" * 60)
    print(f"{sprint_name.upper()} FORECAST ({mode} mode)")
    print("=" * 60)
    print(
        f"History: {len(samples)} {unit}, mean {np.mean(samples):.2f} items per {unit[:-1]}, "
        f"min {min(samples)}, max {max(samples)}"
    )
    print(f"Remaining: {remaining} items, {periods_left} {unit if periods_left != 1 else unit[:-1]} left")

    if mode == "sprints" and periods_left == 1:
        hits = sum(1 for t in samples if t >= remaining)
        probability = hits / len(samples) * 100
        level, insight = confidence_label(probability)
        print("\nNo simulation: with one sprint left and only per-sprint totals, a simulation")
        print("would only redraw the same numbers. Plain historical share instead:")
        print(
            f"  {hits} of {len(samples)} past sprints completed {remaining} or more items "
            f"= {probability:.0f}%"
        )
        print(f"  Confidence: {level} ({insight}). Small sample: treat this as a rough signal.")
        print("  For a real forecast, use daily mode with done counts per working day.")
        return {
            "mode": "historical-share",
            "probability": probability,
            "confidence": level,
            "hits": hits,
            "sample_size": len(samples),
        }

    max_periods = max(periods_left * 4, 20)
    completed, probability, needed = simulate(
        samples, periods_left, remaining, num_simulations, rng, max_periods
    )
    level, insight = confidence_label(probability)
    p = {q: float(np.percentile(completed, q)) for q in (15, 50, 85)}
    n50, n85 = (int(np.percentile(needed, q)) for q in (50, 85))
    capped = (needed > max_periods).mean() * 100

    print(
        f"\nSimulated {num_simulations:,} ways the {periods_left} {unit} left could go "
        f"(each a random combination of historical {unit})."
    )
    if mode == "daily":
        print(
            "Note: assumes independent daily throughput; if your team closes most stories "
            "on the last days of a sprint, treat mid-sprint estimates conservatively."
        )
    print(f"\nProbability of completing all {remaining} items: {probability:.1f}%")
    print(f"Confidence: {level} ({insight})")
    print(f"\nItems completed in the {unit} left:")
    print(f"  pessimistic (P15): {p[15]:.0f}   median (P50): {p[50]:.0f}   optimistic (P85): {p[85]:.0f}")
    print(f"\n{unit.capitalize()} needed for all {remaining} items:")
    fmt = lambda k: f"more than {max_periods}" if k > max_periods else f"within {k}"
    print(
        f"  50% chance {fmt(n50)}, 85% chance {fmt(n85)}"
        + (f"  ({capped:.1f}% of runs didn't finish within {max_periods})" if capped else "")
    )

    if output_path:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.ticker import MaxNLocator

        values, counts = np.unique(completed, return_counts=True)
        colors = ["#2ecc71" if v >= remaining else "#e74c3c" for v in values]
        fig, ax = plt.subplots(figsize=(9, 4.5))
        ax.bar(values, counts / num_simulations * 100, color=colors, edgecolor="black", alpha=0.8)
        ax.axvline(remaining - 0.5, color="#e74c3c", linestyle="--", label=f"Target: {remaining} items")
        ax.set_xlabel(f"Items completed in the {periods_left} {unit} left")
        ax.set_ylabel("Share of simulated runs (%)")
        ax.set_title(f"{sprint_name}: {probability:.1f}% chance to complete all {remaining} items")
        ax.legend()
        ax.grid(axis="y", alpha=0.3)
        ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        plt.tight_layout()
        plt.savefig(output_path, dpi=150, bbox_inches="tight")
        print(f"\nChart saved to: {output_path}")

    return {
        "mode": mode,
        "probability": probability,
        "confidence": level,
        "percentiles_items": p,
        "periods_needed": {"p50": n50, "p85": n85},
        "simulations": num_simulations,
    }


def main():
    parser = argparse.ArgumentParser(description="Monte Carlo sprint forecast from historical throughput")
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument(
        "--daily", nargs="+", type=int, help="Done items per working day from past sprints (preferred)"
    )
    src.add_argument("--sprint-totals", nargs="+", type=int, help="Done items per past sprint")
    parser.add_argument("--remaining", "-r", type=int, required=True, help="Items still to complete")
    parser.add_argument("--days-left", type=int, help="Working days left in the sprint (daily mode)")
    parser.add_argument("--sprints-left", type=int, default=1, help="Sprints left (sprints mode, default 1)")
    parser.add_argument("--sprint-name", "-s", default="Sprint")
    parser.add_argument("--simulations", "-n", type=int, default=10_000)
    parser.add_argument("--seed", type=int, help="Fix the random seed for reproducible runs")
    parser.add_argument("--output", "-o", help="Path to save the chart (optional)")
    args = parser.parse_args()
    try:
        run_forecast(
            args.remaining,
            daily=args.daily,
            days_left=args.days_left,
            sprint_totals=args.sprint_totals,
            sprints_left=args.sprints_left,
            sprint_name=args.sprint_name,
            num_simulations=args.simulations,
            seed=args.seed,
            output_path=args.output,
        )
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
