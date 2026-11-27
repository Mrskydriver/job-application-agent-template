---
framework_version: 1.2.12
---

# Candidate Profile and Master Experience Bank

<!-- SETUP: This file is populated by running /setup -->
<!-- After /setup, every [YOUR_...] token is replaced and the front matter above gains the canonical fact-authority marker. -->

## Authority and usage

This file is the sole canonical source for candidate facts, qualifications, experience, evidence status, claim limits, and external-disclosure rules. When this file conflicts with `CLAUDE.md`, `cv/main_example.tex`, a tailored CV, a cover letter, or a previous application, this file wins.

Derived files may summarize, select, translate, or format these facts. They must never become independent fact sources. Every new fact supplied during setup or an application must be added here with a source status before it is used externally.

### Source-status vocabulary

- `VERIFIED_DOCUMENT`: verified against the named document.
- `USER_CONFIRMED`: confirmed by the user; no contradictory document known.
- `HISTORICAL_REFERENCE`: valid only for the period and context documented.
- `USER_CONFIRMATION_REQUIRED`: safe high-level fact exists, but material detail is open.
- `DEFER`: do not use until evidence or a decision is available.
- `HUMAN_DECISION_GATE`: never infer or decide automatically.

## Identity

- **Name:** [YOUR_NAME]
- **Location:** [YOUR_CITY], [YOUR_COUNTRY]
- **Postal address:** [YOUR_ADDRESS] (for portal address fields only; CV and letter headers may use a shorter form)
- **Email:** [YOUR_EMAIL]
- **Phone:** [YOUR_PHONE]
- **LinkedIn:** [YOUR_LINKEDIN_URL]
- **Status:** [YOUR_EMPLOYMENT_STATUS]
- **Constraints:** [YOUR_COMMUTE_OR_LOCATION_CONSTRAINTS]

## Languages

<!-- Every language you can work in professionally, with your honest level. Used by the Language Gate in 04-job-evaluation.md and by the query-language generation in job-scraper/search-queries.md. An undeclared language is a hard no, not a gap to smooth over. -->

| Language | Level | Notes |
|----------|-------|-------|
| [LANGUAGE] | [LEVEL, e.g. "Native" / "C2" / "B1/B2 (conversational)"] | [optional] |

- **CV language:** [YOUR_CV_LANGUAGE]

## Education

| Degree | Period | Institution | Key topics |
|--------|--------|-------------|------------|
| [DEGREE] | [YEARS] | [INSTITUTION] | [TOPICS] |

## Certifications and training

| ID | Qualification | Issuer | Date | Status |
|----|---------------|--------|------|--------|
| QL-001 | [QUALIFICATION] | [ISSUER] | [DATE] | [SOURCE_STATUS] |

## Professional experience

### [JOB_TITLE] - [COMPANY], [CITY, COUNTRY] ([START] - [END])

- [RESPONSIBILITY_OR_ACHIEVEMENT_1]
- [RESPONSIBILITY_OR_ACHIEVEMENT_2]
- [RESPONSIBILITY_OR_ACHIEVEMENT_3]

<!-- Add one section per role. Details live in the Master Experience Bank below. -->

## Technical skills

- **Methods:** [YOUR_METHODS]
- **Tools:** [YOUR_TOOLS]
- **Boundary:** [WHAT_YOU_DO_NOT_CLAIM, e.g. no certified auditor, no professional software engineering]

## Target profile

### Saved search filters

Saved search filters and the single persistent selection live in `../job-scraper/search-profiles.json`. Read that configuration before every search, ranking or application evaluation; do not infer the selection from old results or prose mentioning a previous search. The filters select geography and role families; this profile remains the sole authority for candidate facts and shared personal constraints. Switch the active filter with `python tools/search_profiles.py use <id>`.

### Priority A roles - search broadly

[ROLE_TITLES_YOU_WANT, separated by semicolons]

### Priority B roles - task-dependent

[ROLE_TITLES_THAT_QUALIFY_ONLY_WHEN_DUTIES_MATCH]

### Priority C roles - selective stretch

[ROLE_TITLES_WORTH_A_LOOK_ONLY_FOR_STRONG_FIT]

### Hard exclusions

<!-- Hard gates always outrank scores. Examples: excluded employers, role types, industries. -->

- Employers: [EXCLUDED_EMPLOYERS or "none"]
- Roles: [EXCLUDED_ROLE_TYPES or "none"]

## Search and availability constraints

- **Home base and commute rule:** [YOUR_HOME_BASE]; regular on-site work must be within [YOUR_COMMUTE_RULE, e.g. "about 30 minutes by car or 45 minutes by public transport"]. Never invent a drive time; mark unverified commutes as unverified.
- **Extra eligible places:** [OPTIONAL_PLACES_OUTSIDE_THE_COMMUTE_RULE or "none"]
- **Relocation and abroad:** [WHETHER_YOU_WOULD_RELOCATE_AND_WHERE or "no"]
- **Remote work:** [REMOTE_POLICY, e.g. "fully remote from home country only"]
- **Travel:** [TRAVEL_REQUIREMENT_OR_PREFERENCE, e.g. "recurring business travel mandatory, 15-50% acceptable" or "no travel requirement"]. The Travel Gate in `04-job-evaluation.md` applies this setting.
- **Workload:** [YOUR_WORKLOAD_REQUEST, e.g. "80% requested, advertised 100% roles are normal candidates"]
- **Notice period and earliest start:** [YOUR_NOTICE_PERIOD]
- **Salary preference:** [YOUR_SALARY_PREFERENCE] (flexible preference, not an automatic statement in application documents)
- **Work authorization:** [YOUR_WORK_AUTHORIZATION]. Do not infer rights for other countries.
- **Industry priorities:** [PRIORITY_A_INDUSTRIES]; lower priority: [LOWER_PRIORITY_INDUSTRIES]
- **Development gaps:** a trainable knowledge, domain, method, industry or tool gap is visible but is not an automatic reason against applying. Never invent experience, certification or competence; only a mandatory requirement that the evaluation framework classifies as a `HARD_GATE` can exclude a role.

## Master Experience Bank

Each entry below is a complete factual record. `Result/benefit: not quantified` is a known limit, not a weaker external formulation. Confidential internal details remain in this bank and are not automatically visible in a CV.

### EX-001 - [SHORT_EXPERIENCE_TITLE]

- **Role / employer / period:** [JOB_TITLE], [COMPANY], [START] - [END]
- **Confirmed facts / personal contribution / result:** [WHAT_YOU_DID_AND_ACHIEVED]
- **Status / source / temporal relevance:** [SOURCE_STATUS]; [SRC-ID]; [current or historical]
- **Role families / industries / ATS DE / ATS EN:** [ROLE_FAMILIES]; [INDUSTRIES]; [GERMAN_KEYWORDS]; [ENGLISH_KEYWORDS]
- **Metrics / open metrics:** [KNOWN_NUMBERS or "not quantified"]
- **Claim boundary / prohibited exaggerations:** [WHAT_MUST_NOT_BE_CLAIMED]
- **Use / external visibility / confidentiality:** [CV / cover letter / STAR / confidential parts]

<!-- Add one EX-NNN entry per distinct responsibility or achievement. /apply and /interview refer to these IDs. -->

## Independent and private projects

<!-- Projects outside of employment. Never present them as professional employment. -->

| ID | Project | Period | Facts | Status | Claim boundary |
|----|---------|--------|-------|--------|----------------|
| PR-001 | [PROJECT_NAME] | [PERIOD] | [FACTS] | [SOURCE_STATUS] | [BOUNDARY] |

## Personal interests

- [OPTIONAL_INTERESTS_FOR_A_SHORT_CV_LINE]

## Source and evidence register

| Source ID | Source | Scope | Status | Privacy |
|-----------|--------|-------|--------|---------|
| SRC-001 | `documents/cv/[YOUR_CV].pdf` | baseline CV facts | VERIFIED_DOCUMENT | ignored, untracked personal PDF |
| SRC-002 | User interview in the setup session | architecture, restrictions, search and availability rules | USER_CONFIRMED | internal profile fact source |

## Deferred or open facts

- [FACTS_YOU_HAVE_NOT_CONFIRMED_YET]
