---
framework_version: 1.5.1
---

# CV Templates and Tailoring Guide

<!-- SETUP: Profile statements and section ordering are personalized by running /setup -->

## Stock CV design system

The stock CV is a one-column `article` document using `templates/application_style.tex` and the locally bundled Lato family. `cv/main_example.tex` is the structural example. Compile from `cv/` with `lualatex -interaction=nonstopmode -halt-on-error main_<company>_<role>.tex`. A custom `ACTIVE-TEMPLATE` block, when present, still overrides the stock source and compile command.

### Typography and layout policy

- Use Lato Regular, Bold and Italic from `cover_letters/OpenFonts/fonts/lato/` throughout the stock CV. Do not mix font families or use icon fonts, emoji, invisible text, white text, overlays, sidebars, text boxes or hidden ATS instructions.
- Use the shared `\applicationheader` for a prominent name and literal, extractable location, phone, email and profile URL. The contact line and one restrained rule are the only header decoration; put no essential information in page headers or footers.
- **Aligned header separators (recommended for all CVs):** when two contact lines carry a `|` separator (for example phone | email and birth year | nationality/permit in photo CVs), the two `|` should sit exactly above each other. Set those two lines as a two-column tabular inside the header argument, `egin{tabular}{@{}l@{\quad|\quad}l@{}} +XX ... & email\ Birth year & Nationality/permit \end{tabular}\`, never as free text with `\quad|\quad`. Check the rendered header visually.
- **Languages section (user decision, 2026-11-10, all future CVs):** always list Chinesisch "Grundkenntnisse (HSK-1-Niveau), im Aufbau" (English: "Chinese (Mandarin): basic, HSK 1 level, currently learning") after French, regardless of the role. English is written "sehr gut (C2, zertifiziert)" / "C2, certified", never naming EF.
- Use `\applicationbodycv`, `\cvsection`, `\cvrole`, `cvbullets` and `\cvfact` from the shared file. The styles establish a consistent size hierarchy, 14pt body leading, section spacing, role spacing and bullet rhythm. Avoid ad-hoc font changes and negative spacing.
- Keep content in normal document flow and source order. Use clear standard headings in the CV language. Avoid forced columns and glyphs that require font fallback.
- Target two comfortable A4 pages. Balance content across pages by section and relevance; do not shrink type, margins or line spacing simply to force a count. If two readable pages are impossible, stop and report the conflict.

### Stock structure

```latex
\documentclass[11pt,a4paper]{article}
\def\ApplicationFontPath{../cover_letters/OpenFonts/fonts/lato/}
\input{../templates/application_style.tex}
\begin{document}
\applicationbodycv
\applicationheader{[First] [Last]}{[Location] | [Phone] | [printed email]}{[printed profile URL]}
\cvsection{Profile}
[Role-specific, fact-checked profile]
\cvsection{Professional Experience}
\cvrole{[Employer]}{[Location]}{[Role]}{[Month Year - Month Year]}
\begin{cvbullets}
\item {[Grounded contribution.]}
\end{cvbullets}
\end{document}
```

Keep role and education dates as plain ASCII ranges. Put experience directly after the profile when a competency block would repeat role bullets; a compact skills index can follow experience and education. A page break may be placed between complete sections after visual inspection; never strand a role heading apart from its bullets. Omit a References section unless the employer requests specific references and the user has authorized sharing their details. Never print "References available upon request" as filler.

### Section language and bullet spacing

Translate headings and labels with the CV body. Set bullet spacing once in the shared style; do not insert `\vspace` between items. A bullet beginning with a literal `[` must be braced as `\item {[text]}` to avoid LaTeX treating it as an optional label.

## Section-by-Section Tailoring

### Profile Statement / Elevator Pitch (Best Practice)
This is the most important section to customize. It appears right after `\applicationheader`.

Write two or three short sentences, targeting three to four visible layout lines. Lead with the strongest role-specific, profile-supported argument. Do not repeat the professional-experience bullets, and do not claim unconfirmed formal experience in the target role.

Generate the framing dynamically from the role family and the eligible Experience IDs in `01-candidate-profile.md`:

- **Supplier Development / Supplier Quality / Supplier Performance / Supplier Recovery / Expediting:** lead with the strongest supported supplier-facing commercial, coordination, reporting, recovery-support or delivery-follow-up contribution. Do not imply formal quality-auditor, 8D-leadership or recovery-leadership experience where the profile does not confirm it.
- **Supplier Industrialization / Manufacturing Transfer / International Project Supply Chain:** lead with the strongest supported cross-site, engineering, production-readiness, logistics, supplier-coordination or schedule contribution. Do not imply end-to-end transfer, serial-ramp-up or supply-chain-accountability ownership unless confirmed.
- **International Project Management / Global or Emerging-Markets Sourcing:** lead with the strongest supported commercial project, stakeholder, negotiation or international coordination contribution. Treat Global, China/APAC and emerging-markets sourcing as target directions, never as past experience unless the profile confirms it.

Use the posting's terminology only where it remains factually equivalent to the selected evidence. If the role sits outside the documented experience domain, put the truthful adjacent-transfer argument first rather than inventing a formal target-role identity.

Statements labeled *[Used for: <company>_<role>]* were extracted from archived application drafts by `/setup` Path A. They are **phrasing references, never fact sources**: when drafting from one, every factual claim still comes from `01-candidate-profile.md` - a past tailored draft does not vouch for its own accuracy.

### Core Competencies / Skills Section (Optional)
Use a separate section only when it improves scanning beyond the experience bullets. Prefer a few compact categories and verified tools or language levels over a second set of achievement sentences. Place it after experience and education when the work history is the stronger evidence. Do not repeat the same contribution in both places merely to fill space or add keywords.

Use the posting's own core term in a category label only when it truthfully applies. Put a confirmed work-percentage preference in a separate availability field when material; do not attach a study-day arrangement to a degree title.

### Education
- Always include your highest degrees
- For senior roles, keep education brief (dates and titles only)
- Include thesis topics when relevant to the target role

#### In-progress qualifications must say so explicitly

**A bare year range is not enough.** An entry reading `2025–2026`, seen partway through 2026, looks like a *finished* degree, because a reader skimming a CV treats a closed range as closed. A profile statement that says "currently completing…" does not fix it: the education entry is where a reader checks the credential, so it has to stand on its own.

State completion inside the entry itself:

```latex
\cvrole{[Institution]}{[Location]}{[Degree], in progress}{2025 - present}
Expected completion: [Month Year]. [Relevant topics]
```

Any consistent form works: `In progress, expected <Month Year>.` / `Expected completion <Month Year>.` / a date field of `2025–present`.

Claiming a credential not yet held is a factual misstatement, and it is the kind discovered at transcript or reference check rather than at interview. It costs nothing to prevent. The same applies to in-progress certifications and courses.

**Check for agreement:** for a current student, the profile statement, the education entry, and any availability or work-permit note must all give the same completion date. Contradiction between them is worse than any single version.

### Professional Experience
- Rewrite bullet points to emphasize aspects most relevant to the target role
- Use 4-6 bullets for most recent role, 3-4 for previous, 2-3 for older
- **Emphasize measurable results** where possible: "Reduced processing time by X%", "Model adopted by the team"

#### Check tenure against visible output

Before finalizing, look at each role the way a stranger will: **date span versus how much work is shown.** A two-year role represented by a single project reads as low output, whether or not that is fair. The reader cannot know what filled the time, so they guess, and the guess is unflattering.

This bites hardest on **career changers** (part of the tenure went into learning the new field), on **long-cycle work** (industrial deployment, clinical or regulatory projects, research — one delivery genuinely takes quarters), and on anyone whose employer kept them on a single account or product.

Three honest fixes, in order of preference:

1. **Surface more real work.** Ask what else the period contained. There are often real secondary projects, internal tooling, or support work that never reached the CV because it felt minor. Best fix when the material exists.
2. **Make the phases within the role explicit.** If the span genuinely had stages, say so — an initial period learning the domain or supporting the team, then ownership of the named work through to delivery. A phased arc reads as a growth curve; an undifferentiated multi-year block reads as stagnation.
3. **Name what made the cycle long.** Data collection from a live environment, validation with domain experts, deployment and iteration against real output. Reviewers who know the domain accept this immediately.

**Never** pad with invented projects, and **never** quietly shorten the employment dates so the ratio looks better. Both are discoverable, and both are worse than the perception problem being solved.

**Prepare the interview answer too.** If a long span against little visible output survives these fixes, the question is coming. The candidate needs a ready two-part answer — what actually filled the time, and what the outcome was — recorded in their interview prep rather than improvised in the room.

### Handling Employment Gaps (Best Practice)
If there is a gap in your employment history:
- The gap should be explained matter-of-factly if needed
- Describe how professional development continued during the gap
- Frame as deliberate skill-building and career repositioning

### Publications
- Include Google Scholar link if applicable
- Select 3-4 most relevant publications (not always all of them)
- For non-academic roles, keep brief

### Evidence Links
Wherever the CV names a verifiable artifact - a public project, a hackathon entry, a publication - carry its link (`\href`) so a reader can verify the claim in one click. A CV whose strongest claims are checkable reads as more credible everywhere else too.

### Honors and Awards
- Keep format brief, one line each

### References

Omit generic reference offers. Add named references only when the employer requests them and the user has authorized the specific contact details.

### LaTeX Special Characters (important)

Postings and profile data arrive as plain text; the CV is LaTeX. Escape these wherever they land in body text - company names, achievement bullets, skill lists:

| Character | Write | Typical trigger |
|---|---|---|
| `&` | `\&` | company names: Bang \& Olufsen, Brüel \& Kjær, H\&M |
| `%` | `\%` | quantified achievements: "cut latency by 40\%" |
| `$` | `\$` | salary and cost figures |
| `#` | `\#` | "ranked \#1", C\# |
| `_` | `\_` | file names, code identifiers |
| `~` | `\textasciitilde{}` | URLs, "approx. 5 years" tildes |
| `^` | `\textasciicircum{}` | version strings, math |

Two failure modes deserve special care:

- **`%` fails silently.** An unescaped `%` starts a LaTeX comment: the compile succeeds with zero errors, and everything after the `%` on that line vanishes from the PDF. `Cut inference latency by 40% and saved DKK 2M annually` renders as "Cut inference latency by 40" - the bullet keeps its impressive-looking fragment and loses the actual result. Quantified achievement bullets are exactly where the guidance steers you ("use numbers where possible"), so check every `%` in every bullet before compiling.
- **`&` fails loudly** inside `\cvrole` (alignment-tab errors, `Missing } inserted`). The compile loop catches it, but escape employer names up front rather than debugging the compile.

Related trap: a bullet whose text begins with a literal `[` must be braced - `\item {[text]}` - or LaTeX parses the bracketed text as `\item`'s optional label and renders it clipped off the left page edge with a clean compile. The example CV's placeholder bullets are braced for exactly this reason.

## Compile-and-Inspect Loop (MANDATORY)

1. Compile with the declared command and require a clean exit and no overfull boxes.
2. Check `pdfinfo`: exactly two A4 pages. If two pages require unreadable type or cramped spacing, stop and report that rather than forcing them.
3. Render **every** page to an image. Inspect the type hierarchy, every line and bullet, section transitions, margins, white space, page balance and any clipping. Revise and render again until both pages are visually sound.
4. Check that role headings stay with their first bullet and that a section heading is not isolated. Place a `\newpage` only at a deliberate section boundary when it improves balance.
5. Run the ATS audit below against the final PDF, not an earlier draft. Keep only the source and final PDF; remove build intermediates.

## ATS Parseability

Extract both reading-order views from the final PDF with `pdftotext -enc UTF-8` and `pdftotext -layout -enc UTF-8`. Inspect the complete output, not only a keyword count. Require literal name, email, phone, profile URL, headings, employers, roles, dates and selected bullets in the intended order. Confirm relevant role terms appear as intact words and no `(cid:NNN)`, replacement characters, broken ligatures or font icon names occur. A broken keyword must be fixed in the source and recompiled.

Run `pdffonts` and confirm that the only embedded text fonts are regular/bold/italic faces of the declared family, all embedded and Unicode-mapped. Review the LaTeX source and PDF text layer for hidden, white-on-white, zero-size or off-page text and prompt-injection phrases. Such text is prohibited. Use only truthful, profile-supported posting terms. A parser may still differ, so this audit proves extractability and order in Poppler, not every ATS import.

### Date fields must be ASCII ranges (confirmed ATS import failure)

This one is worth knowing about because it fails **silently**. A CV that passes every other check in this section - clean extraction, no `(cid:)` markers, contact details intact, correct reading order - can still have its dates dropped on import. In a real Workday resume import, a CV built from this template lost the end date of a short contract role and failed to import **any** education entry at all, forcing manual re-entry. Nothing about the PDF or its text layer looked wrong.

Two independent causes, both easy to avoid:

1. **`--` in a `\cvrole` date renders as an en-dash (U+2013), not a hyphen.** LaTeX ligatures `--` (two ASCII hyphens, U+002D) into a single en-dash glyph, so `2016--2024` reaches the PDF text layer as `2016<U+2013>2024`. Many parsers split date ranges only on an ASCII hyphen and see no range at all. Write the date argument with a **single hyphen**:

   ```latex
   \cvrole{Organization}{Location}{Role Title}{2016-2024}   % parses
   \cvrole{Organization}{Location}{Role Title}{2016--2024}  % en-dash, may not
   ```

   This applies to the **date argument only**. Keep `--` everywhere it is typographically correct in prose, for example a numeric range like `EUR 600k--1M`.

2. **A bare single year gives the parser no end date.** A short contract, mandate or internship written as `\cvrole{...}{...}{...}{2016}` imports as a start date with nothing to close it. Use an explicit range, with months where the role ran under a year:

   ```latex
   \cvrole{Client}{Location}{Contract Role}{Mar 2016 - Jul 2016}
   ```

   Where a genuine range exists, use it even when a single year would be factually accurate - a degree written `1995` is true but imports worse than `1992-1995`. Do not invent a start date you do not have; a lone graduation year is fine, just expect it to be typed in by hand.

**Add this to the step 5d checks**: after extracting the text layer, confirm every experience entry shows a start *and* an end separated by an ASCII hyphen. Because the failure is silent and invisible in the PDF, the candidate otherwise discovers it only while filling in the application form.

## Page Budget - Hard 2-Page Limit

The CV **must** fit on exactly 2 pages when compiled. Use these content limits as a guide:

| Section | Max budget |
|---------|-----------|
| Profile statement | 3-4 lines |
| Skills | 5 items, each 1-2 lines |
| Most recent role | 4-5 bullets |
| Previous role | 2-3 bullets |
| Older roles | 2 bullets (1 line each) |
| Education | 2-3 entries |
| Publications | 2-3 entries |
| Awards | 3 entries, single line each |

**If in doubt, cut rather than squeeze.** Reducing `\vspace` or geometry scale to force-fit content makes the CV look cramped.

## Relevance-weighted cutting (the right way to shrink a CV)

**Cut by signal, not by section.** Static priority lists ("remove oldest education first, then shorten the earliest role...") are wrong when a relevant "lower-priority" item is competing with an irrelevant "higher-priority" item. An older-role bullet that speaks directly to the posting is worth more than a recent-role bullet that does not.

For every candidate line, score three things:

1. **Relevance to THIS posting** — does the line hit a named tool, keyword, or stated responsibility in the job ad?
2. **Uniqueness** — is it the only place this claim appears, or is it duplicated elsewhere in the CV?
3. **Narrative load** — does the cover letter depend on it? If cutting the line would force you to rewrite a cover-letter paragraph, it is load-bearing.

Cut the lowest-total-score line first, regardless of which section it sits in.

### Practical order of cuts (easiest → last resort)

1. **Redundancy.** If an achievement appears in both Core Competencies AND a role bullet, the Core Competencies version is usually the cleaner cut (the experience bullet is more concrete evidence).
2. **Profile-statement fluff.** A sentence that just restates what Publications or Skills will show. ("Peer-reviewed publications on X..." is already a Publications entry — profile can claim it once and stop.)
3. **Low-relevance experience bullets.** A bullet about work that does not touch posting keywords, wherever it sits. This cuts across sections before touching the structural list.
4. **Low-relevance supporting content.** An older-role bullet that does not speak to the target role. A certification that does not touch the posting's stack. A language entry that can be condensed to one line.
5. **Low-relevance publications.** Keep 1-2 publications that best match the posting. Cut the rest before touching experience bullets.
6. **Last-resort structural cuts.** Oldest education entry, tightening an older role to 2 bullets, collapsing Certifications into a single line. These only happen if the relevance-weighted cuts above have already been exhausted.

### Pitfalls to avoid

- Do not mechanically cut from the bottom of a static section list without checking relevance. "Cut the oldest role first" is wrong if that role is literally about the skill the posting asks for.
- Do not cut the one concrete example the cover letter leans on. Relevance is measured against the cover letter you wrote, not just the job posting — interviewers will have read both.
- Do not shrink type or margins to force a borderline document into two pages. Review section placement and relevance first; if readable two-page layout is not possible, report the conflict.

## Recommended Section Order

The section order varies by role type:

**For technical / data science / ML roles:**
1. Profile statement / elevator pitch
2. Core competencies / Skills
3. Professional Experience (reverse chronological)
4. Education (reverse chronological)
5. Languages
6. Publications & Awards

**For domain-specific / specialist roles:**
1. Profile statement / elevator pitch
2. Core competencies / Skills
3. Education (reverse chronological) - credentials are a key qualifier
4. Professional Experience (reverse chronological)
5. Publications & Awards

## Candidate-specific CV selection architecture

### Fact authority and selection pipeline

`01-candidate-profile.md` is the only factual source. The master CV, tailored CVs, cover letters and `CLAUDE.md` may provide structure or wording references, but may not introduce facts. For every approved future CV: classify requirements; pass hard gates; filter eligible Experience IDs; score candidates; remove redundancy; enforce diversity; select 4-6 current-role bullets; localize; audit facts; compile and inspect; then obtain user approval before any submission.

### 30-point bullet score

Score each eligible Experience ID from 0 to 5 for: (1) job relevance, (2) personal contribution, (3) result/value, (4) evidence and credibility, (5) truthful ATS-keyword fit and (6) concision/clarity. Maximum: 30.

The score never permits an untrue claim, a claim beyond a formulation boundary, a missing user decision, an unsupported qualification or a failed hard gate.

### Mandatory selection rules

- For the current role, target five bullets; allow four to six only. Keep every bullet to one or two final-layout lines.
- Cover at least three distinct competency areas. Avoid five near-identical project-management points.
- Include at least one bullet with clear personal contribution and, where genuinely available, one with a result or verified scope.
- Exclude untrue, exaggerated, unsupported, confidential or human-gated claims. Missing metrics alone are not a reason to weaken a factual statement.
- Keep administrative details out unless directly relevant. Merge closely related administrative Experience IDs into one bullet; use logistics-type IDs only for operations/logistics/test/expediting roles.
- Use active verb + task/problem + context/scope + effect. Avoid “verantwortlich für”, “geholfen bei”, unsupported superlatives, keyword stuffing, weak hedges and unexplained internal abbreviations.
- Do not expose internal caveats about partial personal closing contribution in visible CV bullets. Preserve them in the bank and use only the approved aggregate external wording.
- Explain project-internal names and acronyms in one clause unless the target audience clearly uses them.

### Role-family selection profiles

| Role family | Preferred IDs | Reserve IDs | Default exclusions | Typical categories / ATS focus | Development gap / positioning |
|---|---|---|---|---|---|
| [ROLE_FAMILY_1] | [EX-001, EX-002, ...] | [EX-0xx] | [EX-0yy] | [KEYWORDS_AND_CATEGORIES] | [CLAIM_BOUNDARY_AND_POSITIONING, e.g. "no formal auditor qualification"] |
| [ROLE_FAMILY_2] | [EX-IDs] | [EX-IDs] | [EX-IDs] | [KEYWORDS] | [BOUNDARY] |

<!-- /setup fills this table from your Master Experience Bank: one row per role family you target, with the Experience IDs that best evidence it. -->

For German CVs use idiomatic German role language; for international/English postings use English. The two versions must remain factually equivalent but need not be literal translations.

### ATS and HR validation

Use field-level PASS/FAIL rather than invented percentage precision. Require: all hard gates passed; no unsupported claim; readable name, contacts, employer, title, employment dates, headings and selected bullets; correct reading order; no broken special characters or mixed sections; exactly two pages; visual inspection of both pages; no overlong bullets or redundancy; at least four of the five most important truthful requirements visible on page one; complete language localization.

Use the shared one-column stock style. For every personalized CV, compare plain and layout `pdftotext` extraction, dates, non-ASCII text, contacts, headings, complete bullets and both rendered pages. Check embedded fonts and reject fallback or hidden ATS text.
