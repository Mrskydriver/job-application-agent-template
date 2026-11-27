"""Regression tests for the personalized candidate-selection architecture."""

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
PROFILE = ROOT / ".claude" / "skills" / "job-application-assistant" / "01-candidate-profile.md"
EVALUATION = ROOT / ".claude" / "skills" / "job-application-assistant" / "04-job-evaluation.md"
CV_RULES = ROOT / ".claude" / "skills" / "job-application-assistant" / "05-cv-templates.md"
APPLY = ROOT / ".claude" / "commands" / "apply.md"
SEARCH = ROOT / ".claude" / "skills" / "job-scraper" / "search-queries.md"
SETUP = ROOT / ".claude" / "commands" / "setup.md"


class TestCandidateArchitecture(unittest.TestCase):
    def setUp(self):
        self.profile = PROFILE.read_text(encoding="utf-8")
        self.evaluation = EVALUATION.read_text(encoding="utf-8")
        self.cv_rules = CV_RULES.read_text(encoding="utf-8")
        self.apply = APPLY.read_text(encoding="utf-8")
        self.search = SEARCH.read_text(encoding="utf-8")
        self.setup = SETUP.read_text(encoding="utf-8")

    def test_language_gate_uses_only_the_canonical_candidate_profile(self):
        language_gate = self.evaluation.split("## Language Gate", 1)[1].split("## Scoring Dimensions", 1)[0]
        self.assertIn("`01-candidate-profile.md`", language_gate)
        self.assertIn("sole factual authority", language_gate)
        self.assertNotIn("CLAUDE.md", language_gate)

    def test_unpersonalized_behavioral_profile_is_not_scored(self):
        self.assertIn("Behavioral Fit: NOT_ASSESSED", self.evaluation)
        self.assertIn("normalize the remaining", self.evaluation)
        self.assertIn("do not infer traits from placeholders", self.apply)

    def test_apply_uses_german_or_english_not_legacy_danish_logic(self):
        self.assertNotIn("Danish", self.apply)
        self.assertIn("German or English", self.apply)

    def test_active_cv_profile_rule_is_compact_dynamic_and_truthful(self):
        self.assertNotIn("Write 5-7 lines", self.cv_rules)
        self.assertNotRegex(
            self.cv_rules,
            r"\[YOUR_(?:PRIMARY_ROLE_TYPE|SECONDARY_ROLE_TYPE|PROFILE_STATEMENT_TEMPLATE_[12])\]",
        )
        self.assertIn("two or three short sentences", self.cv_rules)
        self.assertIn("three to four visible layout lines", self.cv_rules)
        self.assertIn("Supplier Development / Supplier Quality", self.cv_rules)
        self.assertIn("Supplier Industrialization / Manufacturing Transfer", self.cv_rules)
        self.assertIn("International Project Management / Global or Emerging-Markets Sourcing", self.cv_rules)
        self.assertIn("do not claim unconfirmed formal experience", self.cv_rules)

    def test_apply_uses_classified_requirements_and_strengths_first(self):
        self.assertIn("Requirement classification and document strategy", self.apply)
        self.assertIn("A failed hard gate stops the workflow", self.apply)
        self.assertIn("missing critical requirement requires a user decision", self.apply)
        self.assertIn("CV primarily shows verified strengths", self.apply)
        self.assertIn("Fit Report", self.apply)
        self.assertNotIn("Every requirement the posting states gets addressed", self.apply)
        self.assertNotIn("gap gets acknowledged in the cover letter's framing", self.apply)

    def test_setup_completion_labels_authority_and_unconfigured_states(self):
        completion = self.setup.split("## Step 4: Confirm & Next Steps", 1)[1].split("## Design Principles", 1)[0]
        self.assertIn("Thin operational overview; not a full candidate profile", completion)
        self.assertIn("sole factual authority", completion)
        self.assertIn("otherwise unconfigured and `NOT_ASSESSED`", completion)
        self.assertIn("Experience-ID-based STAR candidates; not finished STAR stories", completion)
        self.assertIn("Layout and structure reference; not an independent facts source", completion)


if __name__ == "__main__":
    unittest.main()
