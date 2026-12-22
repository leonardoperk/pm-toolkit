#!/usr/bin/env python3
"""
RICE Prioritization Framework (Sanity-Check Filter)
Calculates RICE scores for feature prioritization:
RICE = (Reach x Impact x Confidence) / Effort

Note: RICE is a rough ranking heuristic, not a dependency-aware roadmap.
It ignores ARR tier weighting, strategic bets, and engineering dependencies.
"""

import argparse
import csv
import json
import sys
from typing import Dict, List, Union

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


class RICECalculator:
    """Calculate RICE scores with strict input validation."""

    def __init__(self):
        self.impact_map = {
            "massive": 3.0,
            "high": 2.0,
            "medium": 1.0,
            "low": 0.5,
            "minimal": 0.25,
        }
        self.confidence_map = {
            "high": 100,
            "medium": 80,
            "low": 50,
        }
        # Person-months
        self.effort_map = {
            "xl": 12,
            "l": 6,
            "m": 3,
            "s": 1,
            "xs": 0.5,
        }

    def _validate_choice(self, value: str, mapping: Dict, field_name: str) -> str:
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Invalid {field_name} '{value}'. Valid values: {', '.join(mapping.keys())}")
        key = value.strip().lower()
        if key not in mapping:
            raise ValueError(f"Invalid {field_name} '{value}'. Valid values: {', '.join(mapping.keys())}")
        return key

    def _validate_reach(self, reach: Union[int, float, str]) -> float:
        if isinstance(reach, bool):
            raise ValueError(f"Invalid reach '{reach}': must be a non-negative number")
        try:
            value = float(reach)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Invalid reach '{reach}': must be a non-negative number") from exc
        if value < 0:
            raise ValueError(f"Invalid reach '{reach}': cannot be negative")
        return value

    def calculate_rice(self, reach: Union[int, float, str], impact: str, confidence: str, effort: str) -> float:
        reach_value = self._validate_reach(reach)
        impact_key = self._validate_choice(impact, self.impact_map, "impact")
        confidence_key = self._validate_choice(confidence, self.confidence_map, "confidence")
        effort_key = self._validate_choice(effort, self.effort_map, "effort")

        impact_score = self.impact_map[impact_key]
        confidence_score = self.confidence_map[confidence_key] / 100
        effort_score = self.effort_map[effort_key]
        return round((reach_value * impact_score * confidence_score) / effort_score, 2)

    def prioritize_features(self, features: List[Dict]) -> List[Dict]:
        for feature in features:
            feature["rice_score"] = self.calculate_rice(
                feature.get("reach"),
                feature.get("impact"),
                feature.get("confidence"),
                feature.get("effort"),
            )
        return sorted(features, key=lambda x: x["rice_score"], reverse=True)

    def analyze_portfolio(self, features: List[Dict]) -> Dict:
        if not features:
            return {}
        total_effort = sum(
            self.effort_map[self._validate_choice(f.get("effort"), self.effort_map, "effort")]
            for f in features
        )
        total_reach = sum(self._validate_reach(f.get("reach")) for f in features)
        effort_distribution: Dict[str, int] = {}
        impact_distribution: Dict[str, int] = {}
        for feature in features:
            effort = self._validate_choice(feature.get("effort"), self.effort_map, "effort")
            impact = self._validate_choice(feature.get("impact"), self.impact_map, "impact")
            effort_distribution[effort] = effort_distribution.get(effort, 0) + 1
            impact_distribution[impact] = impact_distribution.get(impact, 0) + 1

        quick_wins = [
            f
            for f in features
            if f.get("impact", "").strip().lower() in ["massive", "high"]
            and f.get("effort", "").strip().lower() in ["xs", "s"]
        ]
        big_bets = [
            f
            for f in features
            if f.get("impact", "").strip().lower() in ["massive", "high"]
            and f.get("effort", "").strip().lower() in ["l", "xl"]
        ]
        return {
            "total_features": len(features),
            "total_effort_months": total_effort,
            "total_reach": total_reach,
            "average_rice": round(sum(f["rice_score"] for f in features) / len(features), 2),
            "effort_distribution": effort_distribution,
            "impact_distribution": impact_distribution,
            "quick_wins": len(quick_wins),
            "big_bets": len(big_bets),
            "quick_wins_list": quick_wins[:3],
            "big_bets_list": big_bets[:3],
        }

    def generate_roadmap(self, features: List[Dict], team_capacity: float = 10) -> List[Dict]:
        if isinstance(team_capacity, bool) or team_capacity <= 0:
            raise ValueError(f"Invalid team_capacity '{team_capacity}': must be greater than 0")
        quarters = []
        current_quarter = {
            "quarter": 1,
            "features": [],
            "capacity_used": 0,
            "capacity_available": team_capacity,
        }
        for feature in features:
            effort = self.effort_map[self._validate_choice(feature.get("effort"), self.effort_map, "effort")]
            if current_quarter["capacity_used"] + effort <= team_capacity:
                current_quarter["features"].append(feature)
                current_quarter["capacity_used"] += effort
            else:
                if current_quarter["features"]:
                    current_quarter["capacity_available"] = team_capacity - current_quarter["capacity_used"]
                    quarters.append(current_quarter)
                current_quarter = {
                    "quarter": len(quarters) + 1,
                    "features": [feature],
                    "capacity_used": effort,
                    "capacity_available": team_capacity - effort,
                    "over_capacity": effort > team_capacity,
                }
        if current_quarter["features"]:
            current_quarter["capacity_available"] = team_capacity - current_quarter["capacity_used"]
            quarters.append(current_quarter)
        return quarters


def format_output(features: List[Dict], analysis: Dict, roadmap: List[Dict]) -> str:
    output = ["=" * 60, "RICE PRIORITIZATION RESULTS", "=" * 60, "\nTOP PRIORITIZED FEATURES\n"]
    for i, feature in enumerate(features[:10], 1):
        output.append(f"{i}. {feature.get('name', 'Unnamed')}")
        output.append(f"   RICE Score: {feature['rice_score']}")
        output.append(
            f"   Reach: {feature.get('reach', 0)} | Impact: {feature.get('impact')} | "
            f"Confidence: {feature.get('confidence')} | Effort: {feature.get('effort')}\n"
        )

    output.append("\nPORTFOLIO ANALYSIS\n")
    output.append(f"Total Features: {analysis.get('total_features', 0)}")
    output.append(f"Total Effort: {analysis.get('total_effort_months', 0)} person-months")
    output.append(f"Total Reach: {analysis.get('total_reach', 0):,.0f} users")
    output.append(f"Average RICE Score: {analysis.get('average_rice', 0)}")

    output.append(f"\nQuick Wins: {analysis.get('quick_wins', 0)} features")
    for qw in analysis.get("quick_wins_list", []):
        output.append(f"   - {qw.get('name', 'Unnamed')} (RICE: {qw['rice_score']})")

    output.append(f"\nBig Bets: {analysis.get('big_bets', 0)} features")
    for bb in analysis.get("big_bets_list", []):
        output.append(f"   - {bb.get('name', 'Unnamed')} (RICE: {bb['rice_score']})")

    output.append("\nCAPACITY FIT (SANITY CHECK ONLY - NOT A DEPENDENCY-AWARE ROADMAP)\n")
    output.append(
        "Caveat: Raw RICE bin-packing ignores dependencies, ARR tier weighting, skill bottlenecks, and strategic buckets.\n"
    )
    for quarter in roadmap:
        total_cap = quarter["capacity_used"] + quarter["capacity_available"]
        output.append(f"\nQ{quarter['quarter']} - Capacity: {quarter['capacity_used']}/{total_cap} person-months")
        if quarter.get("over_capacity"):
            output.append("   Warning: This feature alone exceeds a quarter's capacity: split it, or plan across quarters")
        for feature in quarter["features"]:
            output.append(f"   - {feature.get('name', 'Unnamed')} (RICE: {feature['rice_score']})")
    return "\n".join(output)


def load_features_from_csv(filepath: str) -> List[Dict]:
    features = []
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row_idx, row in enumerate(reader, start=2):
            name = (row.get("name") or "").strip()
            raw_reach = (row.get("reach") or "").strip()
            if not raw_reach:
                raise ValueError(f"Row {row_idx} ({name or 'unnamed'}): missing 'reach' value")
            try:
                reach_num = float(raw_reach)
            except ValueError as exc:
                raise ValueError(f"Row {row_idx} ({name or 'unnamed'}): invalid reach '{raw_reach}'") from exc
            if reach_num < 0:
                raise ValueError(f"Row {row_idx} ({name or 'unnamed'}): reach cannot be negative ({raw_reach})")
            reach_val: Union[int, float] = int(reach_num) if reach_num.is_integer() else reach_num
            features.append(
                {
                    "name": name or f"Feature {row_idx - 1}",
                    "reach": reach_val,
                    "impact": (row.get("impact") or "").strip(),
                    "confidence": (row.get("confidence") or "").strip(),
                    "effort": (row.get("effort") or "").strip(),
                    "description": (row.get("description") or "").strip(),
                }
            )
    return features


def create_sample_csv(filepath: str):
    sample_features = [
        ["name", "reach", "impact", "confidence", "effort", "description"],
        ["User Dashboard Redesign", "5000", "high", "high", "l", "Complete redesign of user dashboard"],
        ["Mobile Push Notifications", "10000", "massive", "medium", "m", "Add push notification support"],
        ["Dark Mode", "8000", "medium", "high", "s", "Implement dark mode theme"],
        ["API Rate Limiting", "2000", "low", "high", "xs", "Add rate limiting to API"],
        ["Social Login", "12000", "high", "medium", "m", "Add Google/Facebook login"],
    ]
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(sample_features)
    print(f"Sample CSV created at: {filepath}")


def main():
    parser = argparse.ArgumentParser(description="RICE Framework for Feature Prioritization")
    parser.add_argument("input", nargs="?", help='CSV file with features or "sample" to create sample')
    parser.add_argument("--capacity", type=float, default=10, help="Team capacity per quarter (person-months)")
    parser.add_argument("--output", choices=["text", "json", "csv"], default="text")
    args = parser.parse_args()

    if args.input == "sample":
        create_sample_csv("sample_features.csv")
        return

    try:
        if not args.input:
            features = [
                {"name": "User Dashboard", "reach": 5000, "impact": "high", "confidence": "high", "effort": "l"},
                {"name": "Push Notifications", "reach": 10000, "impact": "massive", "confidence": "medium", "effort": "m"},
                {"name": "Dark Mode", "reach": 8000, "impact": "medium", "confidence": "high", "effort": "s"},
                {"name": "API Rate Limiting", "reach": 2000, "impact": "low", "confidence": "high", "effort": "xs"},
                {"name": "Social Login", "reach": 12000, "impact": "high", "confidence": "medium", "effort": "m"},
            ]
        else:
            features = load_features_from_csv(args.input)

        calculator = RICECalculator()
        prioritized = calculator.prioritize_features(features)
        analysis = calculator.analyze_portfolio(prioritized)
        roadmap = calculator.generate_roadmap(prioritized, args.capacity)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    if args.output == "json":
        print(json.dumps({"features": prioritized, "analysis": analysis, "roadmap": roadmap}, indent=2))
    elif args.output == "csv":
        if prioritized:
            keys = list(prioritized[0].keys())
            print(",".join(keys))
            for feature in prioritized:
                print(",".join(str(feature.get(k, "")) for k in keys))
    else:
        print(format_output(prioritized, analysis, roadmap))


if __name__ == "__main__":
    main()
