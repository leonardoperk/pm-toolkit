#!/usr/bin/env python3
"""
Automated integrity and portability test suite for all 18 v2 skills.

Verifies:
  1. All 18 expected skills exist with valid agentskills.io frontmatter (name + description only).
  2. Zero vendor-specific / Claude-only syntax or runtime lock-in.
  3. Zero personal, company, tvrd, course-artifact, or em-dash leaks across all v2 deliverables.
  4. Every relative markdown link inside skills/ resolves to an existing file on disk.
  5. Every file under references/ is linked from at least one skill (zero orphan references).
  6. link_skills.py discovers all 18 skills cleanly.
"""

import re
import sys
import unittest
from pathlib import Path

TOOLKIT_ROOT = Path(__file__).resolve().parent.parent.parent
SKILLS_DIR = TOOLKIT_ROOT / "skills"
REFERENCES_DIR = TOOLKIT_ROOT / "references"
sys.path.insert(0, str(TOOLKIT_ROOT / "scripts"))

import link_skills

EXPECTED_SKILLS = sorted(
    [
        "pm-setup",
        "pm-signals",
        "pm-compete",
        "pm-decision",
        "pm-prototype",
        "pm-prd",
        "pm-ai-eval",
        "pm-prd-review",
        "pm-slice",
        "pm-forecast",
        "pm-sdd-init",
        "pm-spec",
        "pm-handover",
        "pm-build",
        "pm-ship",
        "pm-docs-review",
        "pm-launch",
        "pm-outcome",
    ]
)

BANNED_VENDOR_PATTERNS = [
    r"AskUserQuestion",
    r"subagent_type",
    r"mcp__atlassian__",
    r"\$\{CLAUDE_PLUGIN_ROOT\}",
    r"disable-model-invocation",
    r"argument-hint",
    r"\.claude/knowledge/",
    r"\.claude/context/",
    r"openspec-(?:new|continue|apply|verify|archive|sync|update)-change",
]

BANNED_LEAK_PATTERNS = [
    r"leonardo",
    r"perkunic",
    r"leope",
    r"chatlyn",
    r"tvrd",
    r"wunschliste",
    r"leo\.per",
    r"@me\.com",
    r"\u2014",  # em-dash
    r"TaskFlow",
    r"Module 2\.2",
]

MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
    if not match:
        return {}
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, val = line.split(":", 1)
            fields[key.strip()] = val.strip()
    return fields


class TestSkillsIntegrity(unittest.TestCase):
    def test_exact_18_skills_discovered(self):
        discovered = [p.name for p in link_skills.discover_skills(SKILLS_DIR)]
        self.assertEqual(discovered, EXPECTED_SKILLS)

    def test_valid_portable_frontmatter(self):
        for name in EXPECTED_SKILLS:
            skill_file = SKILLS_DIR / name / "SKILL.md"
            text = skill_file.read_text(encoding="utf-8")
            fm = parse_frontmatter(text)
            self.assertEqual(set(fm.keys()), {"name", "description"}, f"Unexpected frontmatter keys in {name}: {fm}")
            self.assertEqual(fm["name"], name, f"Frontmatter name mismatch in {name}")
            self.assertGreaterEqual(len(fm["description"]), 40, f"Description too short in {name}")

    def test_zero_vendor_lockin_in_skills(self):
        for name in EXPECTED_SKILLS:
            text = (SKILLS_DIR / name / "SKILL.md").read_text(encoding="utf-8")
            for pattern in BANNED_VENDOR_PATTERNS:
                self.assertIsNone(
                    re.search(pattern, text),
                    f"Found banned vendor pattern '{pattern}' in skills/{name}/SKILL.md",
                )

    def test_zero_personal_company_tvrd_or_emdash_leaks(self):
        roots = [
            TOOLKIT_ROOT / "AGENTS.md",
            TOOLKIT_ROOT / "CLAUDE.md",
            TOOLKIT_ROOT / "README.md",
            TOOLKIT_ROOT / "SETUP.md",
            TOOLKIT_ROOT / "skills",
            TOOLKIT_ROOT / "references",
            TOOLKIT_ROOT / "scripts",
            TOOLKIT_ROOT / "evals",
        ]
        files: list[Path] = []
        for root in roots:
            if root.is_file():
                files.append(root)
            elif root.is_dir():
                files.extend(
                    p
                    for p in root.rglob("*")
                    if p.is_file() and p.suffix != ".pyc" and p.name != "test_skills_integrity.py"
                )
        for path in files:
            text = path.read_text(encoding="utf-8", errors="replace")
            for pattern in BANNED_LEAK_PATTERNS:
                self.assertIsNone(
                    re.search(pattern, text, re.IGNORECASE),
                    f"Found leak pattern '{pattern}' in {path.relative_to(TOOLKIT_ROOT)}",
                )

    def test_all_relative_links_in_skills_resolve(self):
        for name in EXPECTED_SKILLS:
            skill_file = SKILLS_DIR / name / "SKILL.md"
            text = skill_file.read_text(encoding="utf-8")
            for target in MD_LINK_RE.findall(text):
                if target.startswith(("http://", "https://", "#")):
                    continue
                resolved = (skill_file.parent / target).resolve()
                self.assertTrue(
                    resolved.exists(),
                    f"Broken link '{target}' in skills/{name}/SKILL.md (resolved: {resolved})",
                )

    def test_no_orphan_reference_files(self):
        referenced: set[Path] = set()
        for name in EXPECTED_SKILLS:
            skill_file = SKILLS_DIR / name / "SKILL.md"
            text = skill_file.read_text(encoding="utf-8")
            for target in MD_LINK_RE.findall(text):
                if target.startswith(("http://", "https://", "#")):
                    continue
                resolved = (skill_file.parent / target).resolve()
                referenced.add(resolved)

        all_refs = [p.resolve() for p in REFERENCES_DIR.rglob("*") if p.is_file()]
        orphans = [str(p.relative_to(TOOLKIT_ROOT)) for p in sorted(all_refs) if p not in referenced]
        self.assertEqual(orphans, [], f"Orphan file(s) in references/: {orphans}")


if __name__ == "__main__":
    unittest.main()
