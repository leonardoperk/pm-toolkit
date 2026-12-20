#!/usr/bin/env python3
"""
Epic Completion Forecast - Reusable Tool
Forecasts epic completion based on historical epic velocity across 4 scenarios.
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
    if target_stories_completed > target_total_stories:
        raise ValueError("Completed stories cannot exceed total stories")

    target_stories_remaining = target_total_stories - target_stories_completed
    epic_velocity = reference_stories_completed / reference_sprints_taken
    size_ratio = target_total_stories / reference_stories_completed

    if historical_throughput:
        average_total_throughput = float(np.mean(historical_throughput))
        epic_capacity_ratio = epic_velocity / average_total_throughput
    else:
        average_total_throughput = None
        epic_capacity_ratio = None

    scenario1_sprints = reference_sprints_taken * size_ratio
    scenario2_sprints = target_stories_remaining / epic_velocity
    scenario3_velocity = epic_velocity * 0.8
    scenario3_sprints = target_stories_remaining / scenario3_velocity
    scenario4_velocity = epic_velocity * 1.2
    scenario4_sprints = target_stories_remaining / scenario4_velocity
    avg_sprints = float(np.mean([scenario1_sprints, scenario2_sprints, scenario3_sprints, scenario4_sprints]))

    print("=" * 72)
    print(f"EPIC COMPLETION FORECAST: {target_epic_name.upper()}")
    print(f"Reference: {reference_epic_name} ({reference_stories_completed} stories / {reference_sprints_taken} sprints = {epic_velocity:.2f}/sprint)")
    print("=" * 72)
    print(f"Target: {target_total_stories} total, {target_stories_completed} done, {target_stories_remaining} remaining (Current: Sprint {current_sprint})")
    if historical_throughput:
        print(f"Team capacity: {epic_velocity:.2f} / {average_total_throughput:.2f} items/sprint ({epic_capacity_ratio:.1%} dedicated to epic)")
    print("\nScenarios:")
    print(f"  1. Linear (size ratio {size_ratio:.2f}x):   {scenario1_sprints:.1f} sprints -> Sprint {current_sprint + scenario1_sprints:.1f}")
    print(f"  2. Velocity (1.0x):           {scenario2_sprints:.1f} sprints -> Sprint {current_sprint + scenario2_sprints:.1f}")
    print(f"  3. Conservative (0.8x):       {scenario3_sprints:.1f} sprints -> Sprint {current_sprint + scenario3_sprints:.1f}")
    print(f"  4. Optimistic (1.2x):         {scenario4_sprints:.1f} sprints -> Sprint {current_sprint + scenario4_sprints:.1f}")
    print(f"\nAverage: {avg_sprints:.1f} sprints -> Sprint {current_sprint + avg_sprints:.1f} "
          f"(range: Sprint {current_sprint + scenario4_sprints:.0f} to Sprint {current_sprint + scenario3_sprints:.0f})")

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

        scenarios = ["Linear\nProjection", "Velocity\nBased", "Conservative\n(0.8x)", "Optimistic\n(1.2x)"]
        sprint_estimates = [scenario1_sprints, scenario2_sprints, scenario3_sprints, scenario4_sprints]
        colors = ["#3498db", "#9b59b6", "#e67e22", "#2ecc71"]
        bars = ax2.barh(scenarios, sprint_estimates, color=colors, edgecolor="black", alpha=0.8)
        ax2.axvline(x=avg_sprints, color="red", linestyle="--", linewidth=2, label=f"Average: {avg_sprints:.1f} sprints")
        ax2.axvline(x=reference_sprints_taken, color="gray", linestyle=":", linewidth=2, label=f"Reference: {reference_sprints_taken} sprints")
        ax2.set_xlabel("Estimated Sprints to Complete", fontsize=11, fontweight="bold")
        ax2.set_title("Sprint Forecast Scenarios", fontsize=12, fontweight="bold")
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
        "scenarios": {
            "linear": scenario1_sprints,
            "velocity_based": scenario2_sprints,
            "conservative": scenario3_sprints,
            "optimistic": scenario4_sprints,
            "average": avg_sprints,
        },
        "completion_sprints": {
            "optimistic": current_sprint + scenario4_sprints,
            "average": current_sprint + avg_sprints,
            "conservative": current_sprint + scenario3_sprints,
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
            historical_throughput=args.throughput,
            output_path=args.output,
        )
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
