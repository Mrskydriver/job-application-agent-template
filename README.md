<p align="center">
  <img src="assets/mascot/pip_flight_loop.gif" alt="Pip, the courier bird" width="160">
</p>

# Job Application Agent (template)

A job-search workspace for [Claude Code](https://claude.com/claude-code): it searches job boards, rates postings against **your** profile, and drafts a tailored CV and cover letter (LaTeX) for each application you approve. It also prepares interviews and tracks outcomes.

**It never applies on its own.** Searching, rating and drafting are automatic. Every external step (sending a document, filling in a portal) needs your explicit approval.

This is a template. It contains no personal data: you fill in your own profile with `/setup`.

## What you get

| Command | What it does |
|---|---|
| `/setup` | Interview that fills in your profile, search wishes and CV facts |
| `/scrape` | Searches the installed job boards and de-duplicates results |
| `/rank` | Optional: sorts scraped jobs into a shortlist by fit |
| `/apply <url>` | Rates one posting, drafts CV and cover letter, runs a reviewer pass |
| `/interview` | Interview preparation for a tracked application |
| `/outcome` | Records the result of an application |
| `/upskill`, `/html-report`, `/gmail-sync`, `/notion-sync` | Skill gaps, tracker dashboard, mail and Notion sync |

Features added on top of the original framework:

- **Saved search filters** (`.claude/skills/job-scraper/search-profiles.json`): `local_expanded` (commute lane, broad role families) and `international_original` (adds worldwide remote and an optional relocation lane). Switch with `python tools/search_profiles.py use <id>`.
- **Hard gates before scores:** excluded employers and roles, language gate, commute rule, recurring-travel gate and requested workload, all read from your profile.
- **Single fact source:** every claim in a CV or letter must trace back to an Experience ID in `01-candidate-profile.md`. Nothing is invented.
- **Swiss/DACH preset** in `search-queries.md`: German and English query variants, `site:jobs.ch`, `site:ostjob.ch` and `site:jobchannel.li` as discovery leads, and a stock CV and letter design in Lato for Swiss and German applications. Use it as is, or replace the suffixes with your own region.
- Optional filing of finished documents into a cloud-drive folder (see `CLAUDE.md`).

## Quick start

1. Click **Use this template -> Create a new repository** and choose **Private**. Do not fork it publicly: `/setup` writes your personal data into tracked files, and a public repository would publish them. Receiving later updates privately is described in SETUP.md, section 8.
2. Install the prerequisites (details in [SETUP.md](SETUP.md)):
   - [Claude Code](https://claude.com/claude-code)
   - Python 3.10+
   - [Bun](https://bun.sh) for the job-board CLIs
   - A LaTeX distribution with `lualatex` (TeX Live, MiKTeX or TinyTeX)
   - Optional: `pdftotext` (poppler) for the ATS check
3. Clone your private copy, install the CLI dependencies (SETUP.md, section 3) and start Claude Code in the folder.
4. Run `/setup` and answer the questions. Put your own documents (CV, certificates, references) in `documents/`: that folder is ignored by git.
5. Run `/scrape`, pick a posting, then `/apply <url>`.

What to prepare, where the rules live and an example profile: [docs/GETTING_STARTED.md](docs/GETTING_STARTED.md).

## Kurzanleitung (Deutsch)

1. Auf GitHub **Use this template -> Create a new repository**, Sichtbarkeit **Private** wählen.
2. Claude Code, Python, Bun und LaTeX installieren (siehe [SETUP.md](SETUP.md)).
3. Repository klonen, in dem Ordner Claude Code starten und `/setup` ausführen. Das System befragt dich zu Lebenslauf, Wunschrollen, Pendelstrecke, Reisebereitschaft, Pensum und Ausschlüssen und trägt alles in dein Profil ein.
4. Eigene Unterlagen (Lebenslauf, Zeugnisse, Diplome) nur in `documents/` ablegen. Dieser Ordner, PDFs, Bilder, Tracker und Suchergebnisse sind per `.gitignore` von Git ausgeschlossen.
5. `/scrape` sucht Stellen, `/apply <Link>` bewertet eine Stelle und entwirft Lebenslauf und Anschreiben. Abgeschickt wird nichts ohne deine Freigabe.

## Privacy

- Personal data lives in `01-candidate-profile.md`, `02-behavioral-profile.md`, `03-writing-style.md`, `07-interview-prep.md`, `CLAUDE.md`, `cv/` and `cover_letters/` after `/setup`. Keep the repository private.
- Never commit your photo, certificates or application PDFs. The `.gitignore` already excludes PDFs, images, `documents/`, `job_search_tracker.csv`, `company_research/` and scrape reports. Check `git status` before every push.
- Job-board queries and posting text go to the portals and to Claude. Your profile is read by Claude Code locally; see Anthropic's data policies for what is sent to the model.

## Tests

```bash
python -m unittest discover -s tests -t . -v
```

## Credits and license

Derived from [MadsLorentzen/ai-job-search](https://github.com/MadsLorentzen/ai-job-search) (MIT, copyright Mads Lorentzen). Large parts of the evaluation rules, search profiles, LaTeX design and the Swiss preset were adapted afterwards. The original README is kept in [docs/UPSTREAM_README.md](docs/UPSTREAM_README.md). Not affiliated with or endorsed by Anthropic. See [LICENSE](LICENSE).
