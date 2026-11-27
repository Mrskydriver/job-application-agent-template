# Getting started

This page explains what to prepare before you run `/setup`, where the rules live, and what a filled-in profile looks like. Installation is in [SETUP.md](../SETUP.md).

## 1. What you need to prepare

`/setup` asks for the following. Having it at hand makes the interview much faster. You can answer in your own words; Claude structures it.

| Topic | What to have ready |
|---|---|
| Documents | CV (PDF or Word), employment references, diplomas, certificates. Put them in `documents/` (ignored by git). |
| Identity | Name, address (for portal forms), email, phone, LinkedIn URL. |
| Languages | Every language you can work in, with an honest level. An undeclared language counts as a hard no. |
| Education and certificates | Degrees with period and institution, certificates with issuer and date. |
| Experience | Per position: what you were responsible for, what you personally did, results and numbers if you have them, and what you did **not** do. |
| Target roles | Role titles you want, roles that qualify only if the duties match, and roles worth a look for a strong fit. |
| Hard exclusions | Employers, industries and role types you never want. |
| Place | Home base, how far you will commute, places you accept beyond that, whether you would relocate or work remotely. |
| Travel | Whether recurring business travel is required, preferred or unwanted, and your range (for example 15-50 %). |
| Workload | Percentage you want, and whether adverts at a different percentage are still fine. |
| Money and dates | Salary preference, notice period, earliest start. |
| Work authorization | Which countries you may work in. Nothing is assumed for other countries. |
| Optional | Writing samples for your tone, a portrait photo for Swiss or German CVs, a cloud-drive folder for finished applications. |

## 2. Where the rules live

| Kind of rule | Where | Who edits it |
|---|---|---|
| Your facts, limits and preferences (exclusions, commute, travel range, workload, salary, work authorization) | `.claude/skills/job-application-assistant/01-candidate-profile.md` | You, via `/setup` |
| How postings are judged (hard gates before scores, language gate, travel gate, commute rule, fit levels) | `04-job-evaluation.md`, `.claude/commands/rank.md` | Normally nobody; it reads your profile |
| Which job boards and queries are used | `.claude/skills/job-scraper/search-queries.md`, `search-profiles.json` | `/setup` fills the queries; you switch the filter |
| CV and letter selection and wording rules | `05-cv-templates.md`, `03-writing-style.md` | `/setup`, then you |
| Tone and behaviour | `02-behavioral-profile.md` | `/setup` |
| Interview preparation index | `07-interview-prep.md` | `/setup` |

The framework files contain the **mechanisms**. Your **values** (for example "commute at most 45 minutes" or "never Employer X") exist only in your profile. This is why the profile is the single source of truth: if a CV, a letter and the profile disagree, the profile wins, and every claim must trace back to an Experience ID (`EX-001`, `EX-002`, ...).

Hard gates always beat scores: a role at an excluded employer, with an undeclared language, outside your commute rule or without the required travel is dropped, however well it matches your skills.

## 3. What a filled-in profile looks like (fictional)

```markdown
## Identity
- **Name:** Alex Example
- **Location:** Utrecht, Netherlands

## Languages
| Language | Level | Notes |
|----------|-------|-------|
| Dutch | Native | |
| English | C1 | Daily working language |

## Hard exclusions
- Employers: none
- Roles: pure sales-cold-calling roles, hands-on installation work

## Search and availability constraints
- **Home base and commute rule:** Utrecht; regular on-site work within about 45 minutes by public transport.
- **Travel:** recurring business travel preferred, 15-40 % acceptable.
- **Workload:** 100 %.

### EX-001 - Supplier cost reduction programme
- **Role / employer / period:** Purchaser, Example BV, 2021 - 2024
- **Confirmed facts / personal contribution / result:** Renegotiated contracts with 12 suppliers; owned the savings tracking.
- **Claim boundary:** Savings figure is the team's, not mine alone.
```

Keep the "claim boundary" honest. It is what stops the system from inflating your CV.

## 4. First run

1. Create your private copy (README, Quick start) and open Claude Code in the folder.
2. Run `/setup`, choose Path A if you have documents, Path B for one CV, Path C for a pure interview.
3. Check the profile it wrote. Fix anything wrong **there**, not in the CV.
4. Run `/scrape`, then `/apply <url>` for a posting you like.
5. Nothing is sent anywhere without your explicit approval.

## 5. Keep it private

Your profile contains personal data. Use a **private** repository for your own copy and check `git status` before every push.
