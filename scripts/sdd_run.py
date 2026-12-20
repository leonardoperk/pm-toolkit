#!/usr/bin/env python3
"""
Directory-isolated command runner for SDD product repositories.

Runs git, openspec, gh, npm, pytest, or any repo-local command inside a target
product root without changing the caller's working directory. Always disables
OpenSpec telemetry (OPENSPEC_TELEMETRY=0) and resolves Windows .cmd shims.

Examples:
  python scripts/sdd_run.py --root ../my-app --check-root
  python scripts/sdd_run.py --root ../my-app -- openspec validate --all --strict --json
  python scripts/sdd_run.py --root ../my-app -- npm test
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")


def resolve_executable(cmd_name: str) -> str:
    """Resolve executable, preferring .cmd/.exe shims on Windows."""
    if os.name == "nt":
        for candidate in (f"{cmd_name}.cmd", f"{cmd_name}.exe", cmd_name):
            found = shutil.which(candidate)
            if found:
                return found
    found = shutil.which(cmd_name)
    return found or cmd_name


def normalize_path(path_str: str) -> str:
    return os.path.normcase(os.path.realpath(path_str))


def run_in_root(root: Path, command: list[str], capture: bool = False) -> subprocess.CompletedProcess:
    if not root.is_dir():
        raise FileNotFoundError(f"Product root does not exist: {root}")
    if not command:
        raise ValueError("No command provided after --")

    resolved = [resolve_executable(command[0]), *command[1:]]
    env = os.environ.copy()
    env["OPENSPEC_TELEMETRY"] = "0"

    return subprocess.run(
        resolved,
        cwd=str(root),
        env=env,
        capture_output=capture,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def check_openspec_root(root: Path) -> int:
    """Verify OpenSpec resolves its root to the exact target folder."""
    config_file = root / "openspec" / "config.yaml"
    if not config_file.is_file():
        print(
            json.dumps(
                {
                    "ok": False,
                    "error": "openspec/config.yaml not found in target root",
                    "expected_root": str(root.resolve()),
                },
                indent=2,
            )
        )
        return 1

    proc = run_in_root(root, ["openspec", "list", "--json"], capture=True)
    if proc.returncode != 0:
        print(
            json.dumps(
                {
                    "ok": False,
                    "error": "openspec list --json failed",
                    "returncode": proc.returncode,
                    "stderr": proc.stderr.strip(),
                },
                indent=2,
            )
        )
        return proc.returncode

    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        print(
            json.dumps(
                {
                    "ok": False,
                    "error": f"Invalid JSON from openspec list: {exc}",
                    "stdout": proc.stdout.strip(),
                },
                indent=2,
            )
        )
        return 1

    resolved_root = (data.get("root") or {}).get("path")
    if not resolved_root:
        print(
            json.dumps(
                {
                    "ok": False,
                    "error": "OpenSpec resolved root to null",
                    "expected_root": str(root.resolve()),
                },
                indent=2,
            )
        )
        return 1

    matches = normalize_path(resolved_root) == normalize_path(str(root))
    print(
        json.dumps(
            {
                "ok": matches,
                "expected_root": str(root.resolve()),
                "resolved_root": resolved_root,
                "changes": data.get("changes", []),
            },
            indent=2,
        )
    )
    return 0 if matches else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run commands inside a product repo without changing the caller's cwd."
    )
    parser.add_argument("--root", required=True, help="Path to the product repository root")
    parser.add_argument(
        "--check-root",
        action="store_true",
        help="Verify that OpenSpec resolves its root to --root",
    )
    parser.add_argument("command", nargs=argparse.REMAINDER, help="Command to execute (after --)")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()

    if args.check_root:
        return check_openspec_root(root)

    cmd = list(args.command)
    if cmd and cmd[0] == "--":
        cmd = cmd[1:]
    if not cmd:
        parser.error("Provide --check-root or a command after --")

    try:
        proc = run_in_root(root, cmd, capture=False)
        return proc.returncode
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
