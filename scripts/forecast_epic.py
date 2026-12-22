#!/usr/bin/env python3
"""
Epic Completion Forecast - Reusable Tool
Forecasts remaining epic completion time across 4 distinct scenarios over remaining stories:
  1. Velocity base (1.0x reference velocity)
  2. Conservative (0.8x reference velocity)
  3. Optimistic (1.2x reference velocity)
  4. Scope-growth adjusted (base velocity with discovered scope growth, default +25%)
"""

import argparse
import sys

import numpy as np

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def run_epic_forecast(
    reference_epic_name,
    reference_stories_completed,
    reference_sprints_taken,
    target_epic_name,
    target_total_stories,
    target_stories_completed,
    current_sprint,
    scope_growth=0.25,
    historical_throughput=None,
    output_path=None,
):
    if reference_stories_completed < 5:
        print(f"Warning: Reference epic has only {reference_stories_completed} stories.")
        print("   Forecast may be less accurate with < 5 stories.")

    if reference_sprints_taken < 1:
        raise ValueError("Reference epic must have taken at least 1 sprint")
    if reference_stories_completed < 1:
        raise ValueError("Reference epic must have at least 1 completed story")
    if target_total_stories < 1:
        raise ValueError("Target epic must have at least 1 story")
    if target_stories_completed < 0:
        raise ValueError("Completed stories cannot be negative")
    if target_stories_completed > target_total_stories:
        raise ValueError("Completed stories cannot exceed total stories")
    if scope_growth < 0:
        raise ValueError("Scope growth rate cannot be negative")

    target_stories_remaining = target_total_stories - target_stories_completed
    epic_velocity = reference_stories_completed / reference_sprints_taken
    size_ratio = target_total_stories / reference_stories_completed

    if historical_throughput:
        average_total_throughput = float(np.mean(historical_throughput))
        epic_capacity_ratio = epic_velocity / average_total_throughput
    else:
        average_total_throughput = None
        epic_capacity_ratio = None

    if target_stories_remaining == 0:
        velocity_sprints = 0.0
        conservative_sprints = 0.0
        optimistic_sprints = 0.0
        scope_growth_sprints = 0.0
    else:
        velocity_sprints = target_stories_remaining / epic_velocity
        conservative_sprints = target_stories_remaining / (epic_velocity * 0.8)
        optimistic_sprints = target_stories_remaining / (epic_velocity * 1.2)
        scope_growth_sprints = (target_stories_remaining * (1.0 + scope_growth)) / epic_velocity

    avg_sprints = float(
        np.mean([velocity_sprints, conservative_sprints, optimistic_sprints, scope_growth_sprints])
    )
    high_bound_sprints = max(conservative_sprints, scope_growth_sprints)

    print("=" * 72)
    print(f"EPIC COMPLETION FORECAST: {target_epic_name.upper()}")
    print(
        f"Reference: {reference_epic_name} "
        f"({reference_stories_completed} stories / {reference_sprints_taken} sprints = {epic_velocity:.2f}/sprint)"
    )
    print("=" * 72)
    print(
        f"Target: {target_total_stories} total, {target_stories_completed} done, "
        f"{target_stories_remaining} remaining (Current: Sprint {current_sprint}, size ratio vs ref: {size_ratio:.2f}x)"
    )
    if historical_throughput:
        print(
            f"Team capacity: {epic_velocity:.2f} / {average_total_throughput:.2f} items/sprint "
            f"({epic_capacity_ratio:.1%} dedicated to epic)"
        )
    print("\nScenarios (remaining stories only):")
    print(f"  1. Velocity base (1.0x):                {velocity_sprints:.1f} sprints -> Sprint {current_sprint + velocity_sprints:.1f}")
    print(f"  2. Conservative (0.8x):                 {conservative_sprints:.1f} sprints -> Sprint {current_sprint + conservative_sprints:.1f}")
    print(f"  3. Optimistic (1.2x):                   {optimistic_sprints:.1f} sprints -> Sprint {current_sprint + optimistic_sprints:.1f}")
    print(f"  4. Scope growth (+{scope_growth:.0%} remaining):      {scope_growth_sprints:.1f} sprints -> Sprint {current_sprint + scope_growth_sprints:.1f}")
    print(
        f"\nAverage: {avg_sprints:.1f} sprints -> Sprint {current_sprint + avg_sprints:.1f} "
        f"(range: Sprint {current_sprint + optimistic_sprints:.0f} to Sprint {current_sprint + high_bound_sprints:.0f})"
    )

    if output_path:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        fig.suptitle(
            f"Epic Completion Forecast: {target_epic_name} vs {reference_epic_name}",
            fontsize=14,
            fontweight="bold",
        )

        epics = [f"{reference_epic_name}\n(Completed)", f"{target_epic_name}\n(In Progress)"]
        completed = [reference_stories_completed, target_stories_completed]
        remaining = [0, target_stories_remaining]
        x = np.arange(len(epics))

        ax1.bar(x, completed, 0.6, label="Completed", color="#2ecc71", edgecolor="black")
        ax1.bar(x, remaining, 0.6, bottom=completed, label="Remaining", color="#e74c3c", edgecolor="black", alpha=0.7)
        ax1.set_ylabel("Number of Stories", fontsize=11, fontweight="bold")
        ax1.set_title("Epic Story Comparison", fontsize=12, fontweight="bold")
        ax1.set_xticks(x)
        ax1.set_xticklabels(epics)
        ax1.legend()
        ax1.grid(axis="y", alpha=0.3)

        scenarios = [
            "Velocity Base\n(1.0x)",
            "Conservative\n(0.8x)",
            "Optimistic\n(1.2x)",
            f"Scope Growth\n(+{scope_growth:.0%})",
        ]
        sprint_estimates = [velocity_sprints, conservative_sprints, optimistic_sprints, scope_growth_sprints]
        colors = ["#9b59b6", "#e67e22", "#2ecc71", "#3498db"]
        bars = ax2.barh(scenarios, sprint_estimates, color=colors, edgecolor="black", alpha=0.8)
        ax2.axvline(x=avg_sprints, color="red", linestyle="--", linewidth=2, label=f"Average: {avg_sprints:.1f} sprints")
        ax2.axvline(x=reference_sprints_taken, color="gray", linestyle=":", linewidth=2, label=f"Reference: {reference_sprints_taken} sprints")
        ax2.set_xlabel("Estimated Remaining Sprints", fontsize=11, fontweight="bold")
        ax2.set_title("Remaining Sprint Forecast Scenarios", fontsize=12, fontweight="bold")
        ax2.legend(loc="lower right")
        ax2.grid(axis="x", alpha=0.3)
        for bar, val in zip(bars, sprint_estimates):
            ax2.text(val + 0.2, bar.get_y() + bar.get_height() / 2, f"{val:.1f}", va="center", fontweight="bold")

        plt.tight_layout()
        plt.savefig(output_path, dpi=150, bbox_inches="tight")
        print(f"\nChart saved to: {output_path}")

    return {
        "reference_epic": {
            "name": reference_epic_name,
            "stories": reference_stories_completed,
            "sprints": reference_sprints_taken,
            "velocity": epic_velocity,
        },
        "target_epic": {
            "name": target_epic_name,
            "total_stories": target_total_stories,
            "completed": target_stories_completed,
            "remaining": target_stories_remaining,
            "size_ratio": size_ratio,
        },
        "scope_growth_rate": scope_growth,
        "scenarios": {
            "velocity_based": velocity_sprints,
            "conservative": conservative_sprints,
            "optimistic": optimistic_sprints,
            "scope_growth": scope_growth_sprints,
            "average": avg_sprints,
        },
        "completion_sprints": {
            "optimistic": current_sprint + optimistic_sprints,
            "average": current_sprint + avg_sprints,
            "conservative": current_sprint + conservative_sprints,
            "scope_growth": current_sprint + scope_growth_sprints,
        },
    }


def main():
    parser = argparse.ArgumentParser(description="Epic completion forecast based on historical epic velocity")
    parser.add_argument("--reference-name", type=str, required=True)
    parser.add_argument("--reference-stories", type=int, required=True)
    parser.add_argument("--reference-sprints", type=int, required=True)
    parser.add_argument("--target-name", type=str, required=True)
    parser.add_argument("--target-total", type=int, required=True)
    parser.add_argument("--target-completed", type=int, default=0)
    parser.add_argument("--current-sprint", type=int, required=True)
    parser.add_argument(
        "--scope-growth",
        type=float,
        default=0.25,
        help="Expected growth factor on remaining stories (e.g. 0.25 for +25%%, default 0.25)",
    )
    parser.add_argument("--throughput", nargs="+", type=int)
    parser.add_argument("--output", "-o", type=str)
    args = parser.parse_args()

    try:
        run_epic_forecast(
            reference_epic_name=args.reference_name,
            reference_stories_completed=args.reference_stories,
            reference_sprints_taken=args.reference_sprints,
            target_epic_name=args.target_name,
            target_total_stories=args.target_total,
            target_stories_completed=args.target_completed,
            current_sprint=args.current_sprint,
            scope_growth=args.scope_growth,
            historical_throughput=args.throughput,
            output_path=args.output,
        )
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
