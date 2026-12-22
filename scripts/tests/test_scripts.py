#!/usr/bin/env python3
"""
Unit tests for deterministic PM + SDD scripts in scripts/.

Covers both happy paths and negative/failure cases (missing tests, skipped tests,
truncated synced specs, lingering removed requirements, link safety, math sanity).
"""

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SCRIPTS_DIR))

import forecast_epic
import forecast_sprint
import link_skills
import rice_prioritizer
import sdd_check_parity
import sdd_check_sync
import sdd_run


DELTA_SPEC = """# demo-cap Specification

## Purpose
Demo capability for testing deterministic OpenSpec checks.

## ADDED Requirements

### Requirement: First rule
The system SHALL show a banner when due.

#### Scenario: Banner appears when due
- **GIVEN** the item is due
- **WHEN** the user opens Home
- **THEN** the banner appears

#### Scenario: No banner before due date
- **GIVEN** the item is not due
- **WHEN** the user opens Home
- **THEN** no banner appears

## MODIFIED Requirements

### Requirement: Existing rule
The system SHALL allow tapping the banner.

#### Scenario: Tap opens settings
- **GIVEN** the banner is visible
- **WHEN** the user taps the banner
- **THEN** Settings opens

## REMOVED Requirements

### Requirement: Legacy rule
The system SHALL show a popup.

#### Scenario: Popup appears
- **GIVEN** old behavior
- **WHEN** opened
- **THEN** popup appears
"""

VALID_MAIN_SPEC = """# demo-cap Specification

## Purpose
Demo capability for testing deterministic OpenSpec checks.

## Requirements

### Requirement: Unrelated older rule
The system SHALL keep older rules intact.

#### Scenario: Older rule holds
- **GIVEN** an existing user
- **WHEN** they open the app
- **THEN** older behavior holds

### Requirement: First rule
The system SHALL show a banner when due.

#### Scenario: Banner appears when due
- **GIVEN** the item is due
- **WHEN** the user opens Home
- **THEN** the banner appears

#### Scenario: No banner before due date
- **GIVEN** the item is not due
- **WHEN** the user opens Home
- **THEN** no banner appears

### Requirement: Existing rule
The system SHALL allow tapping the banner.

#### Scenario: Tap opens settings
- **GIVEN** the banner is visible
- **WHEN** the user taps the banner
- **THEN** Settings opens
"""


class TestParityChecker(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.change = self.root / "openspec" / "changes" / "demo"
        (self.change / "specs" / "demo-cap").mkdir(parents=True)
        (self.change / "specs" / "demo-cap" / "spec.md").write_text(DELTA_SPEC, encoding="utf-8")
        self.tests_dir = self.root / "tests"
        self.tests_dir.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def test_js_exact_match_passes_and_ignores_removed(self):
        (self.tests_dir / "demo.spec.js").write_text(
            """
            test('Banner appears when due', async () => {});
            test("No banner before due date", async () => {});
            it(`Tap opens settings`, async () => {});
            """,
            encoding="utf-8",
        )
        res = sdd_check_parity.check_parity(self.change, None, self.tests_dir, lang="js")
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["scenarios_count"], 3)
        self.assertEqual(res["matched_count"], 3)
        self.assertEqual(res["missing_count"], 0)

    def test_missing_scenario_fails(self):
        (self.tests_dir / "demo.spec.js").write_text(
            """
            test('Banner appears when due', async () => {});
            test('Tap opens settings', async () => {});
            """,
            encoding="utf-8",
        )
        res = sdd_check_parity.check_parity(self.change, None, self.tests_dir, lang="js")
        self.assertFalse(res["ok"])
        self.assertEqual(res["missing_count"], 1)
        self.assertEqual(res["missing"][0]["name"], "No banner before due date")

    def test_skipped_test_counts_as_failure(self):
        (self.tests_dir / "demo.spec.js").write_text(
            """
            test('Banner appears when due', async () => {});
            test.skip('No banner before due date', async () => {});
            test('Tap opens settings', async () => {});
            """,
            encoding="utf-8",
        )
        res = sdd_check_parity.check_parity(self.change, None, self.tests_dir, lang="js")
        self.assertFalse(res["ok"])
        self.assertEqual(res["skipped_count"], 1)
        self.assertEqual(res["skipped"][0]["name"], "No banner before due date")

    def test_python_slug_and_marker_support(self):
        (self.tests_dir / "test_demo.py").write_text(
            """
            import pytest

            def test_banner_appears_when_due():
                pass

            @pytest.mark.scenario("No banner before due date")
            def test_custom_name():
                pass

            def test_tap_opens_settings():
                pass
            """,
            encoding="utf-8",
        )
        res = sdd_check_parity.check_parity(self.change, None, self.tests_dir, lang="py")
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["matched_count"], 3)

    def test_go_subtests_support(self):
        (self.tests_dir / "demo_test.go").write_text(
            """
            package demo
            func TestDemo(t *testing.T) {
                t.Run("Banner appears when due", func(t *testing.T) {})
                t.Run("No banner before due date", func(t *testing.T) {})
                t.Run("Tap opens settings", func(t *testing.T) {})
            }
            """,
            encoding="utf-8",
        )
        res = sdd_check_parity.check_parity(self.change, None, self.tests_dir, lang="go")
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["matched_count"], 3)


class TestSyncChecker(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.change = self.root / "openspec" / "changes" / "demo"
        self.specs = self.root / "openspec" / "specs"
        (self.change / "specs" / "demo-cap").mkdir(parents=True)
        (self.specs / "demo-cap").mkdir(parents=True)
        (self.change / "specs" / "demo-cap" / "spec.md").write_text(DELTA_SPEC, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_complete_verbatim_sync_passes(self):
        (self.specs / "demo-cap" / "spec.md").write_text(VALID_MAIN_SPEC, encoding="utf-8")
        res = sdd_check_sync.check_sync(self.change, self.specs)
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["matched_requirements"], 2)
        self.assertEqual(res["matched_scenarios"], 3)

    def test_truncated_main_spec_fails(self):
        # Simulates Run 2 bug: main spec truncated before "Existing rule"
        truncated = VALID_MAIN_SPEC.split("### Requirement: Existing rule")[0]
        (self.specs / "demo-cap" / "spec.md").write_text(truncated, encoding="utf-8")
        res = sdd_check_sync.check_sync(self.change, self.specs)
        self.assertFalse(res["ok"])
        types = [i["type"] for i in res["issues"]]
        self.assertIn("missing_requirement", types)

    def test_altered_scenario_line_fails(self):
        altered = VALID_MAIN_SPEC.replace("- **THEN** Settings opens", "- **THEN** Home stays open")
        (self.specs / "demo-cap" / "spec.md").write_text(altered, encoding="utf-8")
        res = sdd_check_sync.check_sync(self.change, self.specs)
        self.assertFalse(res["ok"])
        types = [i["type"] for i in res["issues"]]
        self.assertIn("scenario_text_mismatch", types)

    def test_lingering_removed_requirement_fails(self):
        with_removed = VALID_MAIN_SPEC + "\n### Requirement: Legacy rule\nOld.\n"
        (self.specs / "demo-cap" / "spec.md").write_text(with_removed, encoding="utf-8")
        res = sdd_check_sync.check_sync(self.change, self.specs)
        self.assertFalse(res["ok"])
        types = [i["type"] for i in res["issues"]]
        self.assertIn("removed_requirement_still_present", types)


class TestSddRun(unittest.TestCase):
    def test_runs_isolated_without_mutating_caller_cwd(self):
        cwd_before = os.getcwd()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            proc = sdd_run.run_in_root(
                root,
                [sys.executable, "-c", "import os; print(os.getcwd()); print(os.environ.get('OPENSPEC_TELEMETRY'))"],
                capture=True,
            )
            self.assertEqual(proc.returncode, 0)
            lines = proc.stdout.strip().splitlines()
            self.assertEqual(sdd_run.normalize_path(lines[0]), sdd_run.normalize_path(str(root)))
            self.assertEqual(lines[1], "0")
        self.assertEqual(os.getcwd(), cwd_before)

    def test_check_root_fails_without_openspec_config(self):
        with tempfile.TemporaryDirectory() as tmp:
            rc = sdd_run.check_openspec_root(Path(tmp))
            self.assertEqual(rc, 1)


class TestLinkSkills(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.skills_dir = self.root / "toolkit" / "skills"
        (self.skills_dir / "pm-spec").mkdir(parents=True)
        (self.skills_dir / "pm-spec" / "SKILL.md").write_text("---\nname: pm-spec\n---\n", encoding="utf-8")
        (self.skills_dir / "pm-prd").mkdir(parents=True)
        (self.skills_dir / "pm-prd" / "SKILL.md").write_text("---\nname: pm-prd\n---\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_antigravity_skills_json_preserves_existing_entries(self):
        cfg = self.root / "gemini" / "skills.json"
        cfg.parent.mkdir(parents=True)
        cfg.write_text(json.dumps({"entries": [{"path": "/other/skills"}]}), encoding="utf-8")

        res1 = link_skills.link_antigravity(self.skills_dir, cfg, unlink=False, dry_run=False)
        self.assertEqual(res1["action"], "linked")
        data = json.loads(cfg.read_text(encoding="utf-8"))
        self.assertEqual(len(data["entries"]), 2)

        res2 = link_skills.link_antigravity(self.skills_dir, cfg, unlink=False, dry_run=False)
        self.assertEqual(res2["action"], "already_linked")

        res3 = link_skills.link_antigravity(self.skills_dir, cfg, unlink=True, dry_run=False)
        self.assertEqual(res3["action"], "unlinked")
        data_after = json.loads(cfg.read_text(encoding="utf-8"))
        self.assertEqual(data_after["entries"], [{"path": "/other/skills"}])

    def test_directory_links_create_and_unlink_safely(self):
        dest = self.root / "claude" / "skills"
        skills = link_skills.discover_skills(self.skills_dir)

        res1 = link_skills.link_directory_target("claude", skills, dest, unlink=False, dry_run=False)
        self.assertEqual(res1["skills"]["pm-spec"], "linked")
        self.assertTrue((dest / "pm-spec" / "SKILL.md").is_file())

        # Unlink removes junction without deleting target files
        res2 = link_skills.link_directory_target("claude", skills, dest, unlink=True, dry_run=False)
        self.assertEqual(res2["skills"]["pm-spec"], "unlinked")
        self.assertFalse((dest / "pm-spec").exists())
        self.assertTrue((self.skills_dir / "pm-spec" / "SKILL.md").is_file())

        # Real non-link directory is never deleted by unlink
        (dest / "pm-spec").mkdir(parents=True)
        (dest / "pm-spec" / "keep.txt").write_text("do not delete", encoding="utf-8")
        res3 = link_skills.link_directory_target("claude", skills, dest, unlink=True, dry_run=False)
        self.assertEqual(res3["skills"]["pm-spec"], "skipped_real_dir")
        self.assertTrue((dest / "pm-spec" / "keep.txt").is_file())


class TestPmMathScripts(unittest.TestCase):
    def test_forecast_sprint_daily_and_fallback(self):
        daily = [1, 2, 0, 1, 2, 1, 0, 2, 1, 2, 1, 0]
        res = forecast_sprint.run_forecast(remaining=6, daily=daily, days_left=5, seed=42)
        self.assertEqual(res["mode"], "daily")
        self.assertGreaterEqual(res["probability"], 0)
        self.assertLessEqual(res["probability"], 100)

        res_share = forecast_sprint.run_forecast(remaining=10, sprint_totals=[8, 10, 12, 9], sprints_left=1)
        self.assertEqual(res_share["mode"], "historical-share")
        self.assertAlmostEqual(res_share["probability"], 50.0)

    def test_forecast_epic_scenarios(self):
        # Reference velocity: 10 / 5 = 2.0 stories/sprint; remaining: 20 - 4 = 16 stories
        res = forecast_epic.run_epic_forecast(
            reference_epic_name="Ref",
            reference_stories_completed=10,
            reference_sprints_taken=5,
            target_epic_name="Target",
            target_total_stories=20,
            target_stories_completed=4,
            current_sprint=10,
        )
        self.assertAlmostEqual(res["scenarios"]["velocity_based"], 8.0)
        self.assertAlmostEqual(res["scenarios"]["conservative"], 10.0)
        self.assertAlmostEqual(res["scenarios"]["optimistic"], 16 / 2.4, places=4)
        self.assertAlmostEqual(res["scenarios"]["scope_growth"], 10.0)
        expected_avg = (8.0 + 10.0 + (16 / 2.4) + 10.0) / 4.0
        self.assertAlmostEqual(res["scenarios"]["average"], expected_avg, places=4)
        self.assertAlmostEqual(res["completion_sprints"]["average"], 10 + expected_avg, places=4)

        # Ensure completed stories are not double-counted when scaling
        res_done = forecast_epic.run_epic_forecast(
            reference_epic_name="Ref",
            reference_stories_completed=10,
            reference_sprints_taken=5,
            target_epic_name="DoneTarget",
            target_total_stories=20,
            target_stories_completed=20,
            current_sprint=10,
        )
        self.assertEqual(res_done["scenarios"]["velocity_based"], 0.0)
        self.assertEqual(res_done["scenarios"]["scope_growth"], 0.0)
        self.assertEqual(res_done["scenarios"]["average"], 0.0)

        with self.assertRaises(ValueError):
            forecast_epic.run_epic_forecast(
                reference_epic_name="Ref",
                reference_stories_completed=10,
                reference_sprints_taken=5,
                target_epic_name="Bad",
                target_total_stories=20,
                target_stories_completed=4,
                current_sprint=10,
                scope_growth=-0.1,
            )

    def test_rice_over_capacity_has_no_empty_first_quarter(self):
        calc = rice_prioritizer.RICECalculator()
        features = [{"name": "Huge", "reach": 1000, "impact": "massive", "confidence": "high", "effort": "xl"}]
        prioritized = calc.prioritize_features(features)
        roadmap = calc.generate_roadmap(prioritized, team_capacity=6)
        self.assertEqual(len(roadmap), 1)
        self.assertEqual(roadmap[0]["quarter"], 1)
        self.assertTrue(roadmap[0]["over_capacity"])

    def test_rice_validation_rejects_invalid_inputs(self):
        calc = rice_prioritizer.RICECalculator()
        with self.assertRaises(ValueError):
            calc.calculate_rice(100, "super", "high", "m")
        with self.assertRaises(ValueError):
            calc.calculate_rice(100, "high", "certain", "m")
        with self.assertRaises(ValueError):
            calc.calculate_rice(100, "high", "high", "xxl")
        with self.assertRaises(ValueError):
            calc.calculate_rice(-5, "high", "high", "m")
        with self.assertRaises(ValueError):
            calc.calculate_rice("", "high", "high", "m")
        with self.assertRaises(ValueError):
            calc.generate_roadmap([], team_capacity=0)


if __name__ == "__main__":
    unittest.main()
