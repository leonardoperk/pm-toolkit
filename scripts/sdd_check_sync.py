#!/usr/bin/env python3
"""
Deterministic post-sync checker for OpenSpec changes.

Verifies before archiving that every ADDED and MODIFIED requirement and every
scenario (including its GIVEN/WHEN/THEN lines) from a change's delta specs
exists verbatim in the corresponding main specs under `openspec/specs/`, and
that every REMOVED requirement is gone from the main specs.

Catches silent truncation bugs (for example, broken sync regexes) that schema
validation alone can miss.

Examples:
  python scripts/sdd_check_sync.py --change openspec/changes/my-change --specs openspec/specs
  python scripts/sdd_check_sync.py --change openspec/changes/my-change --specs openspec/specs --json
"""

import argparse
import json
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

DELTA_SECTION_RE = re.compile(r"^##\s+(ADDED|MODIFIED|REMOVED)\s+Requirements\s*$", re.IGNORECASE)
SECTION_RE = re.compile(r"^##\s+")
REQ_RE = re.compile(r"^###\s+Requirement:\s*(.+?)\s*$")
SCENARIO_RE = re.compile(r"^####\s+Scenario:\s*(.+?)\s*$")


def normalize_lines(lines: list[str]) -> list[str]:
    """Strip trailing spaces and drop leading/trailing blank lines for robust comparison."""
    cleaned = [line.rstrip() for line in lines]
    while cleaned and cleaned[0] == "":
        cleaned.pop(0)
    while cleaned and cleaned[-1] == "":
        cleaned.pop()
    return cleaned


def parse_requirements_tree(text: str, is_delta: bool) -> dict[str, dict[str, dict]]:
    """
    Parse a spec into:
      { mode: { req_name: { "body": [...], "scenarios": { scen_name: [...] } } } }
    For main specs, mode is always "MAIN".
    For delta specs, mode is "ADDED", "MODIFIED", or "REMOVED".
    """
    tree: dict[str, dict[str, dict]] = {}
    current_mode: str | None = None if is_delta else "MAIN"
    current_req: str | None = None
    current_scen: str | None = None

    for raw_line in text.splitlines():
        line = raw_line.rstrip("\r")

        delta_match = DELTA_SECTION_RE.match(line)
        if delta_match and is_delta:
            current_mode = delta_match.group(1).upper()
            current_req = None
            current_scen = None
            tree.setdefault(current_mode, {})
            continue

        if SECTION_RE.match(line) and not (delta_match and is_delta):
            if is_delta:
                current_mode = None
            current_req = None
            current_scen = None
            continue

        req_match = REQ_RE.match(line)
        if req_match and current_mode is not None:
            current_req = req_match.group(1).strip()
            current_scen = None
            tree.setdefault(current_mode, {})[current_req] = {
                "body": [],
                "scenarios": {},
            }
            continue

        scen_match = SCENARIO_RE.match(line)
        if scen_match and current_mode is not None and current_req is not None:
            current_scen = scen_match.group(1).strip()
            tree[current_mode][current_req]["scenarios"][current_scen] = []
            continue

        if current_mode is not None and current_req is not None:
            if current_scen is not None:
                tree[current_mode][current_req]["scenarios"][current_scen].append(line)
            else:
                tree[current_mode][current_req]["body"].append(line)

    # Normalize captured bodies
    for mode_reqs in tree.values():
        for req_data in mode_reqs.values():
            req_data["body"] = normalize_lines(req_data["body"])
            for scen_name, scen_lines in req_data["scenarios"].items():
                req_data["scenarios"][scen_name] = normalize_lines(scen_lines)

    return tree


def check_sync(change_dir: Path, specs_dir: Path) -> dict:
    delta_specs_root = change_dir / "specs"
    if not delta_specs_root.is_dir():
        raise FileNotFoundError(f"No specs/ folder found in change: {change_dir}")

    delta_files = sorted(delta_specs_root.rglob("spec.md"))
    if not delta_files:
        raise FileNotFoundError(f"No delta spec.md files found under: {delta_specs_root}")

    issues: list[dict] = []
    capabilities_checked: list[dict] = []
    total_delta_reqs = 0
    total_delta_scenarios = 0
    total_matched_reqs = 0
    total_matched_scenarios = 0

    for delta_file in delta_files:
        capability = delta_file.parent.relative_to(delta_specs_root).as_posix()
        main_file = specs_dir / capability / "spec.md"
        delta_tree = parse_requirements_tree(delta_file.read_text(encoding="utf-8"), is_delta=True)

        cap_delta_reqs = sum(len(delta_tree.get(m, {})) for m in ("ADDED", "MODIFIED"))
        cap_delta_scens = sum(
            len(r["scenarios"])
            for m in ("ADDED", "MODIFIED")
            for r in delta_tree.get(m, {}).values()
        )
        total_delta_reqs += cap_delta_reqs
        total_delta_scenarios += cap_delta_scens

        if not main_file.is_file():
            issues.append(
                {
                    "capability": capability,
                    "type": "missing_main_spec",
                    "message": f"Expected main spec not found: {main_file}",
                }
            )
            capabilities_checked.append(
                {
                    "capability": capability,
                    "main_spec_exists": False,
                    "delta_requirements": cap_delta_reqs,
                    "delta_scenarios": cap_delta_scens,
                    "main_requirements": 0,
                    "main_scenarios": 0,
                }
            )
            continue

        main_tree = parse_requirements_tree(main_file.read_text(encoding="utf-8"), is_delta=False)
        main_reqs = main_tree.get("MAIN", {})
        main_scen_count = sum(len(r["scenarios"]) for r in main_reqs.values())

        capabilities_checked.append(
            {
                "capability": capability,
                "main_spec_exists": True,
                "delta_requirements": cap_delta_reqs,
                "delta_scenarios": cap_delta_scens,
                "main_requirements": len(main_reqs),
                "main_scenarios": main_scen_count,
            }
        )

        # Verify ADDED and MODIFIED requirements & scenarios verbatim
        for mode in ("ADDED", "MODIFIED"):
            for req_name, req_data in delta_tree.get(mode, {}).items():
                if req_name not in main_reqs:
                    issues.append(
                        {
                            "capability": capability,
                            "type": "missing_requirement",
                            "mode": mode,
                            "requirement": req_name,
                            "message": f"{mode} requirement missing from main spec",
                        }
                    )
                    continue

                total_matched_reqs += 1
                main_req = main_reqs[req_name]

                if req_data["body"] != main_req["body"]:
                    issues.append(
                        {
                            "capability": capability,
                            "type": "requirement_text_mismatch",
                            "mode": mode,
                            "requirement": req_name,
                            "expected": req_data["body"],
                            "actual": main_req["body"],
                        }
                    )

                for scen_name, scen_lines in req_data["scenarios"].items():
                    if scen_name not in main_req["scenarios"]:
                        issues.append(
                            {
                                "capability": capability,
                                "type": "missing_scenario",
                                "mode": mode,
                                "requirement": req_name,
                                "scenario": scen_name,
                            }
                        )
                        continue

                    if scen_lines != main_req["scenarios"][scen_name]:
                        issues.append(
                            {
                                "capability": capability,
                                "type": "scenario_text_mismatch",
                                "mode": mode,
                                "requirement": req_name,
                                "scenario": scen_name,
                                "expected": scen_lines,
                                "actual": main_req["scenarios"][scen_name],
                            }
                        )
                    else:
                        total_matched_scenarios += 1

        # Verify REMOVED requirements are absent from main spec
        for req_name in delta_tree.get("REMOVED", {}):
            if req_name in main_reqs:
                issues.append(
                    {
                        "capability": capability,
                        "type": "removed_requirement_still_present",
                        "requirement": req_name,
                    }
                )

    ok = len(issues) == 0 and total_delta_reqs > 0
    return {
        "ok": ok,
        "delta_requirements": total_delta_reqs,
        "matched_requirements": total_matched_reqs,
        "delta_scenarios": total_delta_scenarios,
        "matched_scenarios": total_matched_scenarios,
        "capabilities": capabilities_checked,
        "issues": issues,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify that synced OpenSpec main specs contain all delta changes verbatim."
    )
    parser.add_argument("--change", required=True, help="Path to the OpenSpec change directory")
    parser.add_argument("--specs", required=True, help="Path to openspec/specs directory")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Output JSON")
    args = parser.parse_args(argv)

    try:
        result = check_sync(Path(args.change), Path(args.specs))
    except FileNotFoundError as exc:
        if args.as_json:
            print(json.dumps({"ok": False, "error": str(exc)}, indent=2))
        else:
            print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.as_json:
        print(json.dumps(result, indent=2))
    else:
        status = "PASS" if result["ok"] else "FAIL"
        print(
            f"[{status}] Requirements: {result['matched_requirements']}/{result['delta_requirements']} | "
            f"Scenarios: {result['matched_scenarios']}/{result['delta_scenarios']} | "
            f"Issues: {len(result['issues'])}"
        )
        for issue in result["issues"]:
            print(f"  - [{issue['capability']}] {issue['type']}: {issue.get('requirement') or issue.get('message')}")
            if issue.get("scenario"):
                print(f"      scenario: {issue['scenario']}")

    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
