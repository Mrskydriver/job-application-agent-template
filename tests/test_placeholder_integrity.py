"""Guards for CI's placeholder-integrity sentinels and personalized profiles.

The job exists to catch personal data committed to the upstream template.
That only works when each sentinel sits IN the data /setup replaces: the
CV's old sentinel was `[YOUR_NAME]`, whose only occurrences were a header
comment and the hyperref pdftitle - /setup's documented edit ("replace
placeholder personal data with their actual name, contact info") touches
neither, so a fully personalized CV with a real name, address, phone and
email passed the check (review finding F28, 2026-08-19; proven
empirically). Same weakness for 01-candidate-profile.md's `<!-- SETUP`
comment sentinel.

These tests pin (a) that ci.yml checks data-located sentinels in the upstream
template, (b) that those sentinels exist in pristine files, and (c) that a
personalized canonical profile has no template placeholder while retaining
its explicit fact-authority marker. This allows the public template and a
private, valid profile to be checked with their correct semantics.
"""
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CI = REPO / ".github" / "workflows" / "ci.yml"
EXAMPLE_CV = REPO / "cv" / "main_example.tex"
PROFILE = REPO / ".claude" / "skills" / "job-application-assistant" / "01-candidate-profile.md"

# The literal sentinel strings (unescaped) that ci.yml's grep patterns match.
CV_SENTINELS = ["\\applicationheader{[First] [Last]}", "mailto:[your.email@example.com]"]
PROFILE_SENTINEL = "[YOUR_EMAIL]"
PERSONALIZED_AUTHORITY = "fact_authority: canonical"


def profile_state(text: str) -> str:
    """Classify the two supported profile states without weakening either guard."""
    if PERSONALIZED_AUTHORITY in text:
        placeholder = re.search(r"\[YOUR_[A-Z0-9_]+\]", text)
        if placeholder:
            raise AssertionError(
                f"a personalized canonical profile retains a template placeholder: {placeholder.group(0)}"
            )
        return "personalized"
    if PROFILE_SENTINEL in text:
        return "pristine-template"
    raise AssertionError("profile is neither a pristine template nor a personalized canonical profile")


def personalize_cv(text: str) -> str:
    """Apply /setup Step 3.7's documented edit: replace placeholder personal
    data with a real name and contact info. Header comments and hyperref
    metadata are not personal data, so they are deliberately left alone -
    that is exactly why a comment-located sentinel guards nothing."""
    return (
        text.replace("\\applicationheader{[First] [Last]}", "\\applicationheader{Jane Doe}")
        .replace("[Your Address, City, Country]", "Some Street 1, Aarhus, Denmark")
        .replace("[+XX XXXXXXXXXX]", "+45 12345678")
        .replace("[your.email@example.com]", "jane.doe@example.org")
    )


class TestCvSentinelsAreDataLocated(unittest.TestCase):
    def setUp(self):
        self.ci = CI.read_text(encoding="utf-8")
        self.cv = EXAMPLE_CV.read_text(encoding="utf-8")

    def test_ci_checks_the_name_and_email_data_lines(self):
        self.assertIn(
            "check cv/main_example.tex '\\\\applicationheader{\\[First\\] \\[Last\\]}'",
            self.ci,
            "ci.yml must assert the sentinel inside the \\applicationheader{} data line",
        )
        self.assertIn(
            "check cv/main_example.tex 'mailto:\\[your\\.email@example\\.com\\]'",
            self.ci,
            "ci.yml must assert the sentinel inside the email contact data",
        )

    def test_pristine_cv_carries_both_sentinels(self):
        for sentinel in CV_SENTINELS:
            self.assertIn(sentinel, self.cv)

    def test_setup_edit_destroys_the_sentinels(self):
        personalized = personalize_cv(self.cv)
        self.assertNotEqual(personalized, self.cv, "the simulated /setup edit must change the file")
        surviving = [s for s in CV_SENTINELS if s in personalized]
        self.assertEqual(
            surviving,
            [],
            "a sentinel survived the documented /setup personalization - the "
            f"guard would pass on committed personal data: {surviving}",
        )


class TestProfileStateIntegrity(unittest.TestCase):
    def test_ci_checks_a_data_placeholder_not_the_header_comment(self):
        ci = CI.read_text(encoding="utf-8")
        self.assertIn(
            "check .claude/skills/job-application-assistant/01-candidate-profile.md '\\[YOUR_EMAIL\\]'",
            ci,
            "01's sentinel must sit in the Identity data /setup fills, not in "
            "a header comment the model may leave untouched",
        )

    def test_pristine_template_profile_is_recognized(self):
        template = "## Identity\n- **Email:** [YOUR_EMAIL]\n"
        self.assertEqual(profile_state(template), "pristine-template")

    def test_personalized_profile_is_recognized(self):
        self.assertIn(profile_state(PROFILE.read_text(encoding="utf-8")), ("pristine-template", "personalized"))

    def test_personalized_profile_cannot_keep_template_email(self):
        with self.assertRaisesRegex(AssertionError, "retains a template placeholder"):
            profile_state(f"{PERSONALIZED_AUTHORITY}\n{PROFILE_SENTINEL}\n")


if __name__ == "__main__":
    unittest.main()
