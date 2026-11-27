"""Decision-boundary regression checks for the canonical prose-only search workflow."""

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
PROFILE = (ROOT / ".claude/skills/job-application-assistant/01-candidate-profile.md").read_text(encoding="utf-8")
EVALUATION = (ROOT / ".claude/skills/job-application-assistant/04-job-evaluation.md").read_text(encoding="utf-8")
QUERIES = (ROOT / ".claude/skills/job-scraper/search-queries.md").read_text(encoding="utf-8")
SCRAPE = (ROOT / ".claude/skills/job-scraper/SKILL.md").read_text(encoding="utf-8")
RANK = (ROOT / ".claude/commands/rank.md").read_text(encoding="utf-8")


def table_after(text: str, header: str) -> list[list[str]]:
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(header))
    table = []
    for line in lines[start:]:
        if not line.startswith("|"):
            break
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        table.append(cells)
    if len(table) < 3:
        raise AssertionError(f"Missing table after {header}")
    widths = {len(row) for row in table}
    if len(widths) != 1:
        raise AssertionError(f"Unequal markdown table column counts after {header}: {widths}")
    return table[2:]


class CommercialCompensationPolicyTests(unittest.TestCase):
    def test_degree_and_travel_gates_remain_independent_of_commercial_fit(self):
        self.assertIn("An Engineering/STEM degree expressly mandatory", EVALUATION)
        self.assertIn("Mark `HARD_GATE: FAIL` when the qualification is truly mandatory", EVALUATION)
        self.assertIn("If the degree is preferred, ideal or accepts equivalent experience, it is not an automatic gate", EVALUATION)
        self.assertIn("None of the HIGH/MEDIUM examples above passes without posting-evidenced recurring travel", EVALUATION)
        self.assertIn("Stretch never bypasses Travel, Search Lane, language, eligibility or hard requirements", RANK)
        self.assertIn("`travel_gate: FAIL` means do not present the job as a match", SCRAPE)

    def test_asia_evidence_cases_have_provenance_and_no_invented_salary(self):
        rows = table_after(EVALUATION, "| Asia evidence scenario | Evidence level | Viability decision |")
        cases = {row[0]: row[1:] for row in rows}
        self.assertEqual("POSTING_CONFIRMED", cases["Posting gives a salary range"][0])
        self.assertEqual("EMPLOYER_ROLE_MARKET_EVIDENCE", cases["Posting omits pay; targeted credible employer/role/location source found"][0])
        self.assertEqual(["COMPENSATION_UNKNOWN", "UNKNOWN; no salary number"], cases["Posting omits pay; no reliable public data found"])
        self.assertIn("STRONG possible", cases["Publicly documented strong expat package applicable to the role"][1])
        self.assertIn("WEAK possible", cases["Reliable comparable compensation and cost evidence materially below savings goal"][1])
        for field in ('"compensation_evidence_level"', '"compensation_evidence_source"', '"compensation_viability"', '"commercial_function_fit"'):
            self.assertIn(field, SCRAPE)
            self.assertIn(field, RANK)
        self.assertIn("Posting facts remain separate from sourced external estimates", RANK)
        self.assertIn("No invented salary figure", EVALUATION)
        self.assertIn("No invented salary", EVALUATION)

    def test_output_columns_and_optional_rank(self):
        for content, header in ((SCRAPE, "| # | Quick Fit | Commercial Function Fit |"), (RANK, "| # | Score | Verdict | Commercial Function Fit |")):
            table_after(content, header)
            for column in ("Search Lane", "Work model", "Pensum", "Compensation Viability", "Compensation Evidence Source"):
                self.assertIn(column, content.split(header, 1)[1].splitlines()[0])
        self.assertIn("For roughly 10 or fewer, do not present `/rank` as a required next step", SCRAPE)
        self.assertIn("more than roughly 10 usable matches or many similarly strong ones", SCRAPE)
        self.assertIn("A user-selected role can go directly to the full `/apply` evaluation", SCRAPE)


if __name__ == "__main__":
    unittest.main()
