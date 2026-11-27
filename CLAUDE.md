# Job Application Assistant - Operational Overview

<!-- SETUP: This file is populated by running /setup. It stays a thin operating summary: the facts live in the candidate profile. -->

## Fact authority

`.claude/skills/job-application-assistant/01-candidate-profile.md` is the sole canonical source of facts. It wins over this overview, `cv/main_example.tex`, tailored CVs, cover letters and earlier application drafts. This file is deliberately a thin operating summary and must not become a duplicate experience bank.

## Candidate direction

- Candidate: [YOUR_NAME], [YOUR_CURRENT_ROLE_ONE_LINE].
- Preferred directions: [YOUR_TARGET_ROLE_FAMILIES, taken from the profile's Priority A/B/C roles].
- Saved search filters: `.claude/skills/job-scraper/search-profiles.json` owns the single `active_profile_id`. `local_expanded` searches the local commute lane with the broader role families; `international_original` adds worldwide remote and an optional relocation lane. Select a saved filter rather than rewriting it; candidate facts and shared personal constraints stay in `01-candidate-profile.md`. Switch with `python tools/search_profiles.py use <id>`.
- Travel: [YOUR_TRAVEL_RULE, e.g. "recurring business travel mandatory, 20-40% preferred, 15-50% acceptable" or "no travel requirement"].
- Industries and role function: see the profile's role priorities and industry priorities. Search interest in a tool or field is not evidence of professional expertise.

## Hard filters and gates

- Excluded employers and role types: see the profile's "Hard exclusions".
- Workload request: see the profile's "Workload" setting. An advertised workload alone is not a decision gate; employer acceptance stays unconfirmed until verified.
- Never prepare or submit an application automatically. Obtain explicit user approval before external actions.

## Workflow

1. Read `01-candidate-profile.md` before evaluating, drafting or updating facts.
2. Classify the posting into hard gates, critical, core, preferred and optional requirements.
3. Apply the rules in `04-job-evaluation.md`; hard gates always outrank scores.
4. Use `05-cv-templates.md` to select 4-6 truthful current-role bullets, with five as the target and at least three competency areas.
5. Use `07-interview-prep.md` only as an Experience-ID-based interview-preparation index; do not invent STAR details.
6. Compile, visually inspect and ATS-check a CV only after the user has approved a specific application. No template or draft is an independent factual source.
7. If an application filing folder is configured below, export every drafted application there.

## Application filing (optional)

<!-- Optional. Delete this section if you keep finished documents inside the repo. Sources (`.tex`), tracker, fit report and posting archive always stay in this repo. -->

Filing folder for finished, HR-facing documents: `[YOUR_FILING_FOLDER, e.g. a cloud-drive folder]`.

- **Active applications:** `Active/<YYYY-MM>_<Company>_<Role>/`, ASCII only (umlauts transliterated, spaces replaced by `_`, no `(m/w/d)`).
- **Files in that folder** are named for the HR reader, never with repo-internal names like `main_*` or `cover_*`, for example `<First>_<Last>_CV_<Role>.pdf`, `<First>_<Last>_Cover_Letter_<Role>.pdf`, `<First>_<Last>_References_and_Certificates.pdf` (one merged PDF) and a copy of the archived posting.
- Re-export after every redraft so the folder always holds the current version. Once a version has been submitted, never overwrite it; keep a new version beside it with a `_v2` suffix.
- When an application reaches a final tracker status, move its whole folder to `Closed/`.
- **CV photo (only if your market expects one):** keep the photo outside git (the `.gitignore` already excludes image files) and place it with `\applicationheaderphoto`. Leave it out for markets where photos are not customary.

## Verification checklist

- Every claim maps to a current Experience ID or qualification in `01-candidate-profile.md`.
- No claim exceeds its stated formulation boundary, privacy rule or source status.
- The selected CV is exactly two pages, uses one language consistently, and has readable contacts, dates, headings and bullets in the PDF text layer.
- Do not use claims the profile marks `DEFER`, `USER_CONFIRMATION_REQUIRED` or lists as outside the candidate's boundary.
