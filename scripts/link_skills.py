#!/usr/bin/env python3
"""
Cross-runtime skill linker for pm-toolkit.

Connects this repository's portable `skills/` directory to one or more AI agent
runtimes without copying files:
  - antigravity : registers `skills/` in ~/.gemini/config/skills.json
  - claude      : links each skill folder into ~/.claude/skills/<skill-name>
  - agents      : links each skill folder into ~/.agents/skills/<skill-name>
                  (or a custom --dest directory such as <workspace>/.agents/skills)

Supports --status, --dry-run, and --unlink. Never deletes non-link directories.

Examples:
  python scripts/link_skills.py --target antigravity --dry-run
  python scripts/link_skills.py --target claude --target antigravity
  python scripts/link_skills.py --target agents --dest /path/to/workspace/.agents/skills
  python scripts/link_skills.py --target antigravity --unlink
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def default_toolkit_root() -> Path:
    return Path(__file__).resolve().parent.parent


def discover_skills(skills_dir: Path) -> list[Path]:
    if not skills_dir.is_dir():
        return []
    return sorted(
        p for p in skills_dir.iterdir() if p.is_dir() and (p / "SKILL.md").is_file()
    )


def normalize(path: Path) -> str:
    return os.path.normcase(os.path.realpath(str(path)))


def is_link_or_junction(path: Path) -> bool:
    if path.is_symlink():
        return True
    if os.name == "nt" and path.exists():
        # Directory junctions on Windows report reparse point via os.lstat
        try:
            st = os.lstat(path)
            return bool(getattr(st, "st_file_attributes", 0) & 0x0400)
        except OSError:
            return False
    return False


def create_dir_link(src: Path, dest: Path, dry_run: bool) -> str:
    if dest.exists() or dest.is_symlink():
        if is_link_or_junction(dest) and normalize(dest) == normalize(src):
            return "already_linked"
        return "conflict_exists"

    if dry_run:
        return "would_link"

    dest.parent.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":
        # Junction works on Windows without Developer Mode / Administrator privileges
        proc = subprocess.run(
            ["cmd", "/c", "mklink", "/J", str(dest), str(src)],
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"mklink /J failed: {proc.stderr.strip() or proc.stdout.strip()}")
    else:
        os.symlink(src, dest, target_is_directory=True)
    return "linked"


def remove_dir_link(src: Path, dest: Path, dry_run: bool) -> str:
    if not dest.exists() and not dest.is_symlink():
        return "not_present"
    if not is_link_or_junction(dest):
        return "skipped_real_dir"
    if normalize(dest) != normalize(src):
        return "skipped_other_target"
    if dry_run:
        return "would_unlink"
    if os.name == "nt":
        # rmdir removes a Windows junction without touching target files
        os.rmdir(dest)
    else:
        dest.unlink()
    return "unlinked"


def link_antigravity(skills_dir: Path, config_path: Path, unlink: bool, dry_run: bool) -> dict:
    data: dict = {}
    if config_path.is_file():
        data = json.loads(config_path.read_text(encoding="utf-8"))
    entries = list(data.get("entries", []))
    target_str = skills_dir.resolve().as_posix()
    target_norm = normalize(skills_dir)

    existing_idx = None
    for idx, entry in enumerate(entries):
        raw_path = entry.get("path", "")
        if raw_path and normalize(Path(os.path.expanduser(raw_path))) == target_norm:
            existing_idx = idx
            break

    if unlink:
        if existing_idx is None:
            return {"target": "antigravity", "config": str(config_path), "action": "not_present"}
        if dry_run:
            return {"target": "antigravity", "config": str(config_path), "action": "would_unlink"}
        entries.pop(existing_idx)
        data["entries"] = entries
        config_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        return {"target": "antigravity", "config": str(config_path), "action": "unlinked"}

    if existing_idx is not None:
        return {"target": "antigravity", "config": str(config_path), "action": "already_linked"}

    if dry_run:
        return {"target": "antigravity", "config": str(config_path), "action": "would_link", "path": target_str}

    entries.append({"path": target_str})
    data["entries"] = entries
    config_path.parent.mkdir(parents=True, exist_ok=True)
    config_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return {"target": "antigravity", "config": str(config_path), "action": "linked", "path": target_str}


def link_directory_target(
    target_name: str, skills: list[Path], dest_dir: Path, unlink: bool, dry_run: bool
) -> dict:
    results = {}
    for skill in skills:
        dest = dest_dir / skill.name
        if unlink:
            results[skill.name] = remove_dir_link(skill, dest, dry_run)
        else:
            results[skill.name] = create_dir_link(skill, dest, dry_run)
    return {
        "target": target_name,
        "dest": str(dest_dir),
        "skills": results,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Link pm-toolkit skills into agent runtimes.")
    parser.add_argument(
        "--target",
        action="append",
        choices=["antigravity", "claude", "agents"],
        required=True,
        help="Target runtime (repeatable)",
    )
    parser.add_argument("--skills-dir", help="Override toolkit skills/ directory")
    parser.add_argument("--dest", help="Override destination dir (for claude/agents) or skills.json path (for antigravity)")
    parser.add_argument("--unlink", action="store_true", help="Remove links instead of creating them")
    parser.add_argument("--dry-run", action="store_true", help="Report planned actions without writing")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Output JSON")
    args = parser.parse_args(argv)

    skills_dir = Path(args.skills_dir).resolve() if args.skills_dir else (default_toolkit_root() / "skills")
    skills = discover_skills(skills_dir)
    home = Path.home()

    outputs = []
    for target in args.target:
        if target == "antigravity":
            cfg = Path(args.dest) if args.dest else (home / ".gemini" / "config" / "skills.json")
            outputs.append(link_antigravity(skills_dir, cfg, args.unlink, args.dry_run))
        elif target == "claude":
            dest_dir = Path(args.dest) if args.dest else (home / ".claude" / "skills")
            outputs.append(link_directory_target("claude", skills, dest_dir, args.unlink, args.dry_run))
        elif target == "agents":
            dest_dir = Path(args.dest) if args.dest else (home / ".agents" / "skills")
            outputs.append(link_directory_target("agents", skills, dest_dir, args.unlink, args.dry_run))

    if args.as_json:
        print(json.dumps({"skills_dir": str(skills_dir), "skills_found": len(skills), "results": outputs}, indent=2))
    else:
        print(f"Skills dir: {skills_dir} ({len(skills)} skill(s) found)")
        for item in outputs:
            if item["target"] == "antigravity":
                print(f"  [antigravity] {item['action']} ({item['config']})")
            else:
                summary: dict[str, int] = {}
                for status in item["skills"].values():
                    summary[status] = summary.get(status, 0) + 1
                print(f"  [{item['target']}] {item['dest']} -> {summary}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
