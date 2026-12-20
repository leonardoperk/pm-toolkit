#!/usr/bin/env python3
"""
Deterministic 1:1 parity checker between OpenSpec scenario names and test titles.

Parses every `#### Scenario: <name>` from an OpenSpec change (ADDED and MODIFIED
requirements only, ignoring REMOVED) or a main spec file/directory, and verifies
that each scenario has an active, non-skipped test in the test suite.

Supports JS/TS (Playwright, Jest, Vitest), Python (pytest), Go (t.Run), and
custom regex patterns.

Examples:
  python scripts/sdd_check_parity.py --change openspec/changes/my-change --tests tests/
  python scripts/sdd_check_parity.py --spec openspec/specs/backup-reminder/spec.md --tests tests/ --json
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

# JS / TS test extractors (Playwright, Jest, Vitest, Mocha)
JS_ACTIVE_RE = re.compile(
    r"""\b(?:test|it)(?:\.only)?\s*\(\s*(['"`])((?:\\.|(?!\1).)+)\1"""
)
JS_SKIPPED_RE = re.compile(
    r"""\b(?:test|it)\.(?:skip|todo|fixme)\s*\(\s*(['"`])((?:\\.|(?!\1).)+)\1"""
)

# Go subtest extractor
GO_TEST_RE = re.compile(r"""\bt\.Run\s*\(\s*"((?:\\.|[^"\\])+)"\s*,""")

# Python extractors: @pytest.mark.scenario("..."), docstring title, or def test_...
PY_MARK_RE = re.compile(r"""@pytest\.mark\.scenario\s*\(\s*(['"])((?:\\.|(?!\1).)+)\1\s*\)""")
PY_DEF_RE = re.compile(r"""^\s*(?:async\s+)?def\s+(test_[a-zA-Z0-9_]+)\s*\(""", re.MULTILINE)
PY_SKIP_DECORATOR_RE = re.compile(r"""@pytest\.mark\.skip(?:if)?\b""")


def unescape_quotes(text: str) -> str:
    return text.replace(r"\'", "'").replace(r'\"', '"').replace(r"\`", "`").strip()


def slugify_for_python(name: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", name.lower()).strip("_")
    return f"test_{slug}"


def extract_scenarios_from_spec(spec_path: Path, is_delta: bool) -> list[dict]:
    """Extract scenario records from a single spec.md file."""
    text = spec_path.read_text(encoding="utf-8")
    scenarios: list[dict] = []
    current_delta_mode: str | None = None if is_delta else "ACTIVE"
    current_req: str | None = None

    for line in text.splitlines():
        delta_match = DELTA_SECTION_RE.match(line)
        if delta_match:
            current_delta_mode = delta_match.group(1).upper()
            current_req = None
            continue
        if SECTION_RE.match(line) and not delta_match:
            if is_delta:
                current_delta_mode = None
            current_req = None
            continue

        req_match = REQ_RE.match(line)
        if req_match:
            current_req = req_match.group(1).strip()
            continue

        scen_match = SCENARIO_RE.match(line)
        if scen_match:
            if is_delta and current_delta_mode not in ("ADDED", "MODIFIED"):
                continue
            scenarios.append(
                {
                    "name": scen_match.group(1).strip(),
                    "requirement": current_req or "(unknown requirement)",
                    "file": str(spec_path),
                }
            )

    return scenarios


def collect_scenarios(change_dir: Path | None, spec_path: Path | None) -> list[dict]:
    scenarios: list[dict] = []
    if change_dir is not None:
        specs_root = change_dir / "specs"
        if not specs_root.is_dir():
            raise FileNotFoundError(f"No specs/ directory found in change: {change_dir}")
        for md in sorted(specs_root.rglob("spec.md")):
            scenarios.extend(extract_scenarios_from_spec(md, is_delta=True))
    elif spec_path is not None:
        if spec_path.is_file():
            scenarios.extend(extract_scenarios_from_spec(spec_path, is_delta=False))
        elif spec_path.is_dir():
            for md in sorted(spec_path.rglob("spec.md")):
                scenarios.extend(extract_scenarios_from_spec(md, is_delta=False))
        else:
            raise FileNotFoundError(f"Spec path not found: {spec_path}")
    return scenarios


def iter_test_files(tests_path: Path, lang: str) -> list[Path]:
    if tests_path.is_file():
        return [tests_path]
    if not tests_path.is_dir():
        raise FileNotFoundError(f"Tests path not found: {tests_path}")

    ext_map = {
        "js": {".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx"},
        "py": {".py"},
        "go": {".go"},
        "auto": {".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".py", ".go"},
        "custom": None,
    }
    allowed = ext_map.get(lang)
    files: list[Path] = []
    for path in sorted(tests_path.rglob("*")):
        if not path.is_file():
            continue
        if any(part in ("node_modules", ".git", "__pycache__", ".venv", "venv") for part in path.parts):
            continue
        if allowed is None or path.suffix.lower() in allowed:
            files.append(path)
    return files


def extract_tests(
    tests_path: Path, lang: str = "auto", custom_pattern: str | None = None
) -> tuple[dict[str, list[str]], dict[str, list[str]], dict[str, list[str]]]:
    """
    Returns (active_exact, skipped_exact, py_slugs) mapping name -> list of file paths.
    """
    active_exact: dict[str, list[str]] = {}
    skipped_exact: dict[str, list[str]] = {}
    py_slugs: dict[str, list[str]] = {}
    compiled_custom = re.compile(custom_pattern) if custom_pattern else None

    for path in iter_test_files(tests_path, lang):
        content = path.read_text(encoding="utf-8", errors="replace")
        rel = str(path)
        suffix = path.suffix.lower()

        if compiled_custom:
            for match in compiled_custom.finditer(content):
                title = match.group(1).strip() if match.lastindex else match.group(0).strip()
                active_exact.setdefault(title, []).append(rel)
            continue

        if lang in ("js", "auto") and suffix in (".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx"):
            for match in JS_SKIPPED_RE.finditer(content):
                title = unescape_quotes(match.group(2))
                skipped_exact.setdefault(title, []).append(rel)
            for match in JS_ACTIVE_RE.finditer(content):
                title = unescape_quotes(match.group(2))
                active_exact.setdefault(title, []).append(rel)

        if lang in ("go", "auto") and suffix == ".go":
            for match in GO_TEST_RE.finditer(content):
                title = unescape_quotes(match.group(1))
                active_exact.setdefault(title, []).append(rel)

        if lang in ("py", "auto") and suffix == ".py":
            lines = content.splitlines()
            for idx, line in enumerate(lines):
                prev_window = "\n".join(lines[max(0, idx - 3) : idx])
                is_skipped = bool(PY_SKIP_DECORATOR_RE.search(prev_window))
                mark_match = PY_MARK_RE.search(line)
                if mark_match:
                    title = unescape_quotes(mark_match.group(2))
                    target = skipped_exact if is_skipped else active_exact
                    target.setdefault(title, []).append(rel)
                def_match = PY_DEF_RE.match(line)
                if def_match:
                    fn_name = def_match.group(1)
                    if is_skipped:
                        skipped_exact.setdefault(fn_name, []).append(rel)
                    else:
                        py_slugs.setdefault(fn_name, []).append(rel)

    return active_exact, skipped_exact, py_slugs


def check_parity(
    change_dir: Path | None,
    spec_path: Path | None,
    tests_path: Path,
    lang: str = "auto",
    custom_pattern: str | None = None,
) -> dict:
    scenarios = collect_scenarios(change_dir, spec_path)
    active_exact, skipped_exact, py_slugs = extract_tests(tests_path, lang, custom_pattern)

    matched: list[dict] = []
    missing: list[dict] = []
    skipped: list[dict] = []
    seen_names: dict[str, int] = {}

    for scen in scenarios:
        name = scen["name"]
        seen_names[name] = seen_names.get(name, 0) + 1
        py_slug = slugify_for_python(name)

        if name in skipped_exact or py_slug in skipped_exact:
            files = skipped_exact.get(name) or skipped_exact.get(py_slug, [])
            skipped.append({**scen, "test_files": files})
        elif name in active_exact:
            matched.append({**scen, "test_files": active_exact[name]})
        elif py_slug in py_slugs:
            matched.append({**scen, "test_files": py_slugs[py_slug], "matched_as": py_slug})
        else:
            missing.append(scen)

    duplicate_scenarios = [n for n, count in seen_names.items() if count > 1]
    ok = len(scenarios) > 0 and len(missing) == 0 and len(skipped) == 0 and len(duplicate_scenarios) == 0

    return {
        "ok": ok,
        "scenarios_count": len(scenarios),
        "matched_count": len(matched),
        "missing_count": len(missing),
        "skipped_count": len(skipped),
        "duplicate_scenarios": duplicate_scenarios,
        "missing": missing,
        "skipped": skipped,
        "matched": matched,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify 1:1 parity between OpenSpec scenario names and test titles."
    )
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--change", help="Path to an OpenSpec change directory")
    src.add_argument("--spec", help="Path to a main spec file or openspec/specs directory")
    parser.add_argument("--tests", required=True, help="Path to tests directory or file")
    parser.add_argument(
        "--lang",
        choices=["auto", "js", "py", "go", "custom"],
        default="auto",
        help="Test language extractor (default: auto)",
    )
    parser.add_argument("--pattern", help="Custom regex with group(1) capturing test title")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Output JSON")
    args = parser.parse_args(argv)

    try:
        result = check_parity(
            change_dir=Path(args.change) if args.change else None,
            spec_path=Path(args.spec) if args.spec else None,
            tests_path=Path(args.tests),
            lang="custom" if args.pattern else args.lang,
            custom_pattern=args.pattern,
        )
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
            f"[{status}] Scenarios: {result['scenarios_count']} | "
            f"Matched: {result['matched_count']} | "
            f"Missing: {result['missing_count']} | "
            f"Skipped: {result['skipped_count']}"
        )
        if result["duplicate_scenarios"]:
            print("Duplicate scenario names in spec:")
            for name in result["duplicate_scenarios"]:
                print(f"  - {name}")
        if result["missing"]:
            print("Missing tests:")
            for item in result["missing"]:
                print(f"  - {item['name']} (Requirement: {item['requirement']})")
        if result["skipped"]:
            print("Skipped tests (count as missing):")
            for item in result["skipped"]:
                print(f"  - {item['name']} ({', '.join(item['test_files'])})")

    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
