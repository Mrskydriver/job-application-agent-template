"""Semantic guards for the canonical search-to-rank pipeline."""

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
PROFILE = ROOT / ".claude" / "skills" / "job-application-assistant" / "01-candidate-profile.md"
EVALUATION = ROOT / ".claude" / "skills" / "job-application-assistant" / "04-job-evaluation.md"
SCRAPE = ROOT / ".claude" / "skills" / "job-scraper" / "SKILL.md"
RANK = ROOT / ".claude" / "commands" / "rank.md"
SEARCH = ROOT / ".claude" / "skills" / "job-scraper" / "search-queries.md"


def section(text: str, heading: str, next_heading: str) -> str:
    return text.split(heading, 1)[1].split(next_heading, 1)[0]


class SearchRankingCanonicalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.profile = PROFILE.read_text(encoding="utf-8")
        cls.evaluation = EVALUATION.read_text(encoding="utf-8")
        cls.scrape = SCRAPE.read_text(encoding="utf-8")
        cls.rank = RANK.read_text(encoding="utf-8")
        cls.search = SEARCH.read_text(encoding="utf-8")

    def test_scrape_language_gate_uses_only_the_canonical_profile(self):
        quick_fit = section(self.scrape, "### Step 3: Quick Fit Assessment", "### Step 4:")
        self.assertIn("01-candidate-profile.md", quick_fit)
        self.assertNotIn("CLAUDE.md", quick_fit)

    def test_rank_uses_no_alternative_candidate_fact_source(self):
        load_state = section(self.rank, "## Step 1: Load State", "## Step 2:")
        self.assertIn("01-candidate-profile.md", load_state)
        self.assertIn("Candidate facts, language levels, gates and claim boundaries come only", load_state)
        self.assertNotIn("CLAUDE.md", self.rank)
        self.assertIn("sole canonical source", self.profile)

    def test_unassessed_behavior_is_normalized_not_invented(self):
        scoring = section(self.rank, "## Step 2: Batch-Fetch and Score", "## Step 3:")
        aggregation = section(self.rank, "## Step 3: Aggregate and Rank", "## Step 4:")
        self.assertIn("Behavioral Fit: NOT_ASSESSED", scoring)
        self.assertIn("do not infer traits", scoring)
        self.assertIn("normalize Technical 30%, Experience 25% and Career Alignment 30% proportionally", aggregation)
        self.assertIn("neither a penalty nor a positive signal", aggregation)

    def test_trainable_and_direct_experience_gaps_are_not_automatic_vetoes(self):
        classification = section(
            self.evaluation,
            "### Requirement classification",
            "### Hard exclusions",
        )
        scoring = section(self.rank, "## Step 2: Batch-Fetch and Score", "## Step 3:")
        self.assertIn("A. Trainable knowledge or domain gap", classification)
        self.assertIn("Do not treat it as a disqualifier", classification)
        self.assertIn("B. Missing several years of direct experience", classification)
        self.assertIn("not an automatic exclusion", classification)
        self.assertIn("actually makes it mandatory", classification)
        self.assertIn("not elevated to a `HARD_GATE` merely", classification)
        self.assertIn("A/B/C evidence-gap distinction", scoring)

    def test_rank_is_optional_and_apply_requires_explicit_user_choice(self):
        presentation = section(self.scrape, "### Step 5: Present Results", "### Step 6:")
        rank_presentation = section(self.rank, "## Step 5: Present the Shortlist", "## Important Rules")
        self.assertIn("`/scrape` never starts `/rank` or `/apply`", presentation)
        self.assertIn("For roughly 10 or fewer, do not present `/rank` as a required next step", presentation)
        self.assertIn("more than roughly 10 usable matches or many similarly strong ones", presentation)
        self.assertIn("A user-selected role can go directly to the full `/apply` evaluation", presentation)
        self.assertIn("Never start `/apply`", rank_presentation)
        self.assertIn("explicit user selection and confirmation", rank_presentation)


if __name__ == "__main__":
    unittest.main()
