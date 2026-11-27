"""Regression guards for the canonical, prose-driven search policy.

The repository's scraper and ranker are workflow specifications, so these tests
pin each decision boundary in the authoritative policy and both consumers.
"""

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
PROFILE = ROOT / ".claude/skills/job-application-assistant/01-candidate-profile.md"
EVALUATION = ROOT / ".claude/skills/job-application-assistant/04-job-evaluation.md"
SEARCH = ROOT / ".claude/skills/job-scraper/search-queries.md"
SCRAPE = ROOT / ".claude/skills/job-scraper/SKILL.md"
RANK = ROOT / ".claude/commands/rank.md"


class FinalSearchPolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.profile = PROFILE.read_text(encoding="utf-8")
        cls.evaluation = EVALUATION.read_text(encoding="utf-8")
        cls.search = SEARCH.read_text(encoding="utf-8")
        cls.scrape = SCRAPE.read_text(encoding="utf-8")
        cls.rank = RANK.read_text(encoding="utf-8")
        cls.rules = cls.evaluation.split("### Location, travel, industry and compensation ranking", 1)[1].split("### Work authorization", 1)[0]

    def test_travel_evidence_decisions(self):
        cases = {
            "no evidence fails": "Missing or ambiguous recurrence means `travel_gate: FAIL`",
            "international suppliers alone fail": "international company/suppliers, global responsibility",
            "one annual meeting fails": "One-off annual meetings, occasional theoretical travel",
            "supplier visits pass": "supplier visits, customer/plant/site visits",
            "audit FAI field pass": "on-site supplier or quality audits, on-site FAIs, field quality/support deployments",
            "rampup and recovery pass": "multi-site manufacturing transfer/ramp-up, or on-site supplier recovery/escalation",
            "regional presence needs proof": "presence at multiple locations, customers or suppliers is expressly required",
            "ideal travel": "Prefer 20-40%; accept 15-50%",
            "over 50 negative but eligible": "Above 50% and permanent site rotation are negative, not automatic exclusions",
            "Friday travel strongly negative": "regular Friday/weekend travel is strongly negative",
        }
        for scenario, required in cases.items():
            with self.subTest(scenario=scenario):
                self.assertIn(required, self.rules)
        for evidence_type in (
            "EXPLICIT_PERCENTAGE", "EXPLICIT_RECURRING_TRAVEL",
            "RECURRING_SUPPLIER_VISITS", "RECURRING_SITE_VISITS",
            "AUDIT_FAI_FIELD_ACTIVITY", "MANUFACTURING_TRANSFER_RAMPUP",
            "OTHER_STRONGLY_EVIDENCED_TRAVEL",
        ):
            with self.subTest(evidence_type=evidence_type):
                self.assertIn(evidence_type, self.rules)
        self.assertIn("posting-grounded description", self.rules)
        self.assertIn("only when stated", self.rules)

    def test_scrape_and_rank_enforce_and_report_policy(self):
        self.assertIn("Present only new jobs with `travel_gate: PASS`", self.scrape)
        self.assertIn("`travel_gate: FAIL` means do not present", self.scrape)
        self.assertIn("`hard_gate`, `travel_gate` and Search Lane eligibility first", self.rank)
        self.assertIn("any FAIL or out-of-lane job is excluded without a score or shortlist row", self.rank)
        for field in (
            '"search_lane"', '"work_model"', '"travel_gate"',
            '"travel_evidence_type"', '"travel_note"', '"travel_percentage"',
            '"pensum"', '"compensation_evidence"', '"visa_support"',
        ):
            with self.subTest(field=field):
                self.assertIn(field, self.scrape)
                self.assertIn(field, self.rank)
        self.assertIn("Main strength | Main gap", self.scrape)
        self.assertIn("Strengths | Trainable gaps | Hard gates", self.rank)
        self.assertIn("Legacy entries without stored Search Lane or Travel Gate evidence are unverified", self.rank)
        self.assertIn("`\"status\": \"skipped\"` and `\"fit\": null`", self.scrape)


if __name__ == "__main__":
    unittest.main()
