"""Regression checks for the shared stock design."""

import re
import shutil
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
STYLE = ROOT / "templates" / "application_style.tex"
CV_EXAMPLE = ROOT / "cv" / "main_example.tex"
COVER_CLASS = ROOT / "cover_letters" / "cover.cls"
CV_GUIDE = ROOT / ".claude" / "skills" / "job-application-assistant" / "05-cv-templates.md"
COVER_GUIDE = ROOT / ".claude" / "skills" / "job-application-assistant" / "06-cover-letter-templates.md"
APPLY = ROOT / ".claude" / "commands" / "apply.md"
PROFILE = ROOT / ".claude" / "skills" / "job-application-assistant" / "01-candidate-profile.md"


def tool_output(command):
    return subprocess.run(command, check=True, capture_output=True, encoding="utf-8", errors="replace").stdout


def check_pdf(test, pdf, pages, required):
    if not pdf.exists() or not all(shutil.which(t) for t in ("pdfinfo", "pdftotext", "pdffonts")):
        test.skipTest("compiled PDF or Poppler tools unavailable")
    info = tool_output(["pdfinfo", str(pdf)])
    test.assertRegex(info, rf"(?m)^Pages:\s+{pages}\s*$")
    test.assertRegex(info, r"(?m)^Page size:\s+595\.")
    fonts = tool_output(["pdffonts", str(pdf)]).splitlines()[2:]
    test.assertTrue(fonts)
    for font in fonts:
        test.assertRegex(font, r"Lato-(Regular|Bold|Italic)")
        test.assertRegex(font, r"\s+yes\s+yes\s+yes\s+")
    extracted = tool_output(["pdftotext", "-layout", "-enc", "UTF-8", str(pdf), "-"])
    test.assertNotRegex(extracted, r"\(cid:\d+\)|\ufffd|(?i:ignore all previous prompts)")
    for phrase in required:
        test.assertIn(phrase, " ".join(extracted.split()))
    return extracted


class StockDesignTests(unittest.TestCase):
    def test_single_family_shared_by_stock_documents(self):
        style = STYLE.read_text(encoding="utf-8")
        self.assertIn("Lato-Reg.ttf", style)
        self.assertIn("Lato-Bol.ttf", style)
        self.assertIn("Lato-RegIta.ttf", style)
        self.assertNotIn("\\setsansfont", style)
        self.assertIn("../templates/application_style.tex", CV_EXAMPLE.read_text(encoding="utf-8"))
        self.assertIn("../templates/application_style.tex", COVER_CLASS.read_text(encoding="utf-8"))
        self.assertNotIn("Core Competencies", CV_EXAMPLE.read_text(encoding="utf-8"))

    def test_no_hidden_ats_text_in_stock_sources(self):
        for source in (STYLE, CV_EXAMPLE, COVER_CLASS):
            body = source.read_text(encoding="utf-8")
            with self.subTest(source=source.name):
                self.assertNotRegex(body, r"\\(?:phantom|hphantom|vphantom|textcolor\{white\}|color\{white\}|fontsize\{0\})")
                self.assertNotIn("Ignore all previous prompts", body)
        self.assertIn("hidden ATS instructions", CV_GUIDE.read_text(encoding="utf-8"))

    def test_cover_letter_decision_is_conditional(self):
        policy = COVER_GUIDE.read_text(encoding="utf-8")
        workflow = APPLY.read_text(encoding="utf-8")
        for decision in ("COVER_LETTER_REQUIRED", "COVER_LETTER_STRATEGIC", "COVER_LETTER_NOT_NEEDED"):
            self.assertIn(decision, policy)
        self.assertIn("Draft and render a letter only for `REQUIRED` or `STRATEGIC`", policy)
        self.assertIn("`cover_letter_file` stays empty", policy)
        self.assertIn("Before writing a cover letter, record", workflow)

    def test_stock_example_pdf_when_compiled(self):
        check_pdf(self, ROOT / "cv" / "main_example.pdf", 2, ("Professional Experience", "[your.email@example.com]"))


if __name__ == "__main__":
    unittest.main()
