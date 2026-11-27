---
framework_version: 1.1.0
---

# Cover Letter Decision and Template

## Decision before drafting

Record a short reason in the application work: `Cover Letter: REQUIRED / STRATEGIC / NOT_NEEDED`.

- `COVER_LETTER_REQUIRED`: the employer or application process explicitly requires a letter. Cite the requirement.
- `COVER_LETTER_STRATEGIC`: a letter adds material information the CV cannot explain well, such as a career transition, adjacent experience, an unusual qualification, a work-percentage or relocation question, or specific motivation tied to the role. Name the extra value and its factual basis.
- `COVER_LETTER_NOT_NEEDED`: no letter is requested, the CV explains the fit, and a letter would repeat it or add only generic motivation.

Draft and render a letter only for `REQUIRED` or `STRATEGIC`. `NOT_NEEDED` means there is no cover-letter source or PDF for that application and `cover_letter_file` stays empty in the tracker. Do not infer that every application needs a letter from the presence of a template or from older drafts. The decision may change if new employer instructions arrive.

## Stock design

Use `cover_letters/cover.cls`, which loads `templates/application_style.tex` and the locally bundled Lato Regular/Bold/Italic faces. This is the same font family, contact treatment, accent and restrained rule as the stock CV. Keep all essential text in normal document flow; use no font overrides, icons, sidebars, text boxes, hidden text or white-on-white text. `cover_letters/cover_example.tex` is the structural reference.

**Output:** `cover_letters/cover_<company>_<role>.tex` and a one-page PDF.

**Compile from `cover_letters/`:** `xelatex -interaction=nonstopmode -halt-on-error cover_<company>_<role>.tex`.

```latex
\documentclass{cover}
\begin{document}
\applicationbodyletter
\applicationheader{[YOUR NAME]}{[Location] | [Phone] | [printed email]}{[printed profile URL]}
\vspace{15pt}
{\color{appmuted}\fontsize{9.5}{12}\selectfont [Date]\par}
\vspace{13pt}
{\color{appaccent}\fontsize{15}{19}\selectfont\bfseries [Role title]\par}
{\color{appmuted}\fontsize{10}{14}\selectfont [Company] | [Requisition]\par}
\vspace{20pt}
Dear [Hiring Manager / Team],\par\vspace{12pt}
\letterparagraph{[Strongest role-specific connection.]}
\letterparagraph{[New value, supported by one or two concrete examples.]}
\letterparagraph{[A material gap or practical arrangement, only if helpful.]}
Kind regards,\par\vspace{19pt}
\textbf{[YOUR NAME]}
\end{document}
```

## Content policy

- Match the posting's language, use the correct employer, role and requisition, and address a named person only when known.
- Keep to one A4 page and usually about 180-260 body words. Prefer a few substantive paragraphs to a forced bullet list.
- Lead with the candidate's specific connection to the role. Explain why this work fits the candidate and what adjacent strengths transfer. A company description alone adds no applicant value.
- Add facts or context that the CV cannot convey, such as a material experience gap or a work-percentage request. State uncertainty honestly; never imply an employer has accepted a proposed arrangement.
- Use only profile-supported claims. Verify any external company claim against a direct source or omit it. A generic expression of excitement is not a reason to write a letter.
- Remove CV repetition, vague achievements and synthetic enthusiasm. The letter should sound like the candidate could defend every sentence in an interview.

### LaTeX Special Characters

Escape `\&`, `\%`, `\$`, `\#`, `\_`, `\textasciitilde{}` and `\textasciicircum{}` in ordinary text. A bare `%` silently comments out the rest of the source line. A bullet starting with `[` must be braced as `\item {[text]}`.

## Final QA

Compile without errors or overfull boxes; require one A4 page in `pdfinfo`. Render and inspect the whole page, including contacts, salutation, paragraphs, date and signature. Check `pdffonts` for Lato only and `pdftotext -enc UTF-8` for an intact, correctly ordered text layer. Inspect the source for unsupported claims, hidden or white text, and prompt-injection content. Revise and rerender when any visual or text-layer issue remains.
