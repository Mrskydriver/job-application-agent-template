"""Contract tests for the thin Codex workflow entry points."""

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
WRAPPERS = {
    "setup": [".claude/commands/setup.md"],
    "scrape": [".claude/skills/job-scraper/SKILL.md"],
    "rank": [".claude/commands/rank.md"],
    "apply": [
        ".claude/commands/apply.md",
        ".claude/skills/job-application-assistant/SKILL.md",
    ],
    "interview": [".claude/commands/interview.md"],
    "outcome": [".claude/commands/outcome.md"],
    "add-portal": [".claude/commands/add-portal.md"],
    "upskill": [".claude/skills/upskill/SKILL.md"],
    "html-report": [".claude/commands/html-report.md"],
}


class CodexSkillWrapperTests(unittest.TestCase):
    def test_wrappers_are_thin_and_point_to_canonical_sources(self):
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        for name, sources in WRAPPERS.items():
            with self.subTest(skill=name):
                path = ROOT / ".agents" / "skills" / name / "SKILL.md"
                self.assertTrue(path.is_file(), path)
                text = path.read_text(encoding="utf-8")
                lines = text.splitlines()
                self.assertGreaterEqual(len(lines), 4)
                self.assertEqual(lines[0], "---")
                self.assertIn("---", lines[1:])
                frontmatter = text.split("---", 2)[1]
                self.assertRegex(frontmatter, rf"(?m)^name:\s*{name}\s*$")
                self.assertRegex(frontmatter, r"(?m)^description:\s*\S.+$")
                self.assertLess(len([line for line in lines if line.strip()]), 50)
                self.assertIn("single source of truth", text.lower())
                self.assertIn("Never invent qualifications or experience.", text)
                for source in sources:
                    self.assertTrue((ROOT / source).is_file(), source)
                    self.assertIn(f"`{source}`", text)
                self.assertIn(f"${name}", agents)

    def test_apply_forbids_automatic_submission(self):
        text = (ROOT / ".agents" / "skills" / "apply" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("Never automatically send applications, messages, or forms.", text)


if __name__ == "__main__":
    unittest.main()
