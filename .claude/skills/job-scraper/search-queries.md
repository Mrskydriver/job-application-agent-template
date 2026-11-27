# Search Queries and Ranking Configuration

All profile facts, work authorization and shared personal constraints are authoritative only in `../job-application-assistant/01-candidate-profile.md`. Role and tool terms below are desired search directions, not claimed experience. Saved filter definitions and `active_profile_id` live only in [search-profiles.json](search-profiles.json); this file is the shared query library, not a second active-filter selector.

## Saved filters and switching

| Filter ID | Saved search breadth |
|---|---|
| `international_original` | Earlier procurement/supplier/commercial-project roles; local CH/LI, worldwide remote with travel, and approved Asia relocation. |
| `local_expanded` | Local CH/LI only; earlier roles plus customer/service projects, technical sales, accounts, business development, products and business-led digital/Low-Code/No-Code/AI automation. |

Inspect the active selection: `python tools/search_profiles.py show` (from repo root). Persistently switch with `python tools/search_profiles.py use local_expanded` or `python tools/search_profiles.py use international_original`. Switching changes only `active_profile_id`; both saved definitions, candidate facts, queries and seen-job history remain intact. A natural-language request to activate a named filter authorizes this local selection change. An explicit `/scrape --profile <id>` is a one-run override and does not persist. State the resolved filter in every run report; never silently widen it. Unknown/malformed filter configuration must be corrected, never guessed or replaced by an unrestricted search.

Only sample role groups listed in the resolved filter. The role-group markers below identify the shared query blocks. Apply `enabled_lanes` before converting query locations; a market name in the library is not permission to use a disabled lane. A focus term or `broad` never reactivates disabled lanes or unselected role groups. The shared personal constraints from the profile, including the requested workload, apply to both filters.

## Search scope and lanes

Read the selected configuration and the Search Lane and Travel Gate in `../job-application-assistant/04-job-evaluation.md` before each run. Fetch the posting before presenting it; every match needs `travel_gate: PASS` with posting-grounded type/note.

| Search lane | Boundary when enabled by the selected filter |
|---|---|
| `LOCAL_SWITZERLAND_TRAVEL` | Local commute lane: the commute rule and any extra eligible places from the profile's "Search and availability constraints". Verify the actual workplace/commute; local hybrid/remote arrangements may qualify. |
| `GLOBAL_REMOTE_WITH_TRAVEL` | Fully remote worldwide with recurring trips and Swiss work-location/residency/timezone checks. Silence remains unverified, explicit prohibitions exclude. |
| `ASIA_RELOCATION_WITH_TRAVEL` | Approved Asian destinations from the canonical profile, excluding Philippines. No general Europe/global relocation. Use the bounded Asia compensation check only when this lane is enabled. |

A disabled lane means no discovery, recommendation or Asia compensation research for it. Historical records remain intact. A local job may have international trips or a global/APAC mandate without becoming a foreign-based job.

## Search routing and bounded coverage

- **Primary:** `linkedin-search` with explicit locations for each enabled lane. In the local lane, search each country or region of your commute zone deliberately; a query for one country is not evidence of coverage of its neighbour.
- **Local fallback/discovery:** employer careers pages and unsupported local portals through WebSearch. Swiss preset: `site:jobs.ch`, `site:ostjob.ch`, `site:jobchannel.li`; for other markets add the national boards of your country with `/add-portal`. Add employer-specific searches. These are search leads, not proof a particular vacancy is open; fetch the actual posting and validate its base.
- **Secondary:** `freehire-search` only with documented live geography/work-model facets appropriate to an enabled lane. Discover facet values first. Missing CH/LI support is a local coverage gap, never permission for an unrelated global query. International/remote ATS discovery is allowed only when selected; it does not prove comprehensive CH/LI coverage.
- Danish demo portals remain `DISABLED_IRRELEVANT` and disabled. Do not modify portal toggles or invent CLI flags.
- **Default role breadth:** sample only the selected `role_groups`. For `local_expanded`, cover the established families plus customer/sales/product and digital/automation so procurement does not consume the whole run. For `international_original`, use the earlier commercial-first families. An explicit focus may narrow the sample; `broad` covers all selected groups within enabled lanes.
- Choose at most three location variants within each enabled lane, two work-model variants and two travel variants per role family per run. Use a bounded sample rather than the full cross-product.

## Reusable bounded query variants

- **Local discovery areas:** [YOUR_HOME_BASE and the towns within your commute rule, filled in from the profile by /setup]. Every workplace still needs evidence for the commute rule. No town is pre-approved solely by this list.
- **Extra eligible places:** also search any places the profile lists under "Extra eligible places"; they are eligible beyond the commute rule.
- **Preferred-direction roles (optional):** if the profile names a preferred direction such as business-led AI work, also search its queries below; any office-presence or travel relaxations apply only when the profile lists them.
- **Work-model signals:** `80%`, `Teilzeit`, `part-time`, `hybrid`, `100%`, `full-time`. Search without a part-time-only filter as well: roles advertised at a different workload than the profile requests are normal candidates for the profile's requested arrangement, not an exclusion or decision gate. Employer acceptance remains unconfirmed. For an enabled genuine Asia relocation, 100% follows the separate canonical availability rule.
- **Travel signals:** `international travel`, `travel required`, `regular travel`, `Reisetätigkeit`, `Reisebereitschaft`, `Geschäftsreisen`, `Kundenbesuche`, `customer visits`, `supplier visits`, `site visits`, `Lieferantenbesuche`, `on-site workshops`, `Kundenworkshops vor Ort`, `supplier audits`, `FAI onsite`, `manufacturing transfer`.
- Travel willingness, international customers/global suppliers, an international company, a global responsibility or a tool keyword alone never proves recurring trips. Do not loosen the Travel Gate for digital or commercial roles; a purely remote automation job without physical visits fails it.

The Switzerland/Schweiz suffixes below are the Swiss preset and act as templates: replace them with your own country or region. For an enabled local lane use your country, neighbouring country or an appropriate local place through the documented location filter; for enabled worldwide remote use explicit fully-remote and work-location terms; for an enabled relocation lane substitute an approved destination. Do not carry a local suffix into a relocation query. A country-level query does not permit a distant on-site match; the same commute rule applies in every country.

<!-- role-group: procurement_supplier -->

## Priority 1 - Strategic sourcing, procurement and supplier management (Priority A)

```text
"Strategic Sourcing Manager" Switzerland
"Global Sourcing Manager" Switzerland
"Emerging Markets Sourcing Manager" Switzerland
"Regional Sourcing Manager" Switzerland
"Project Procurement Manager" Switzerland
"Procurement Project Manager" Switzerland
"Projekt-Einkaufsleiter" Schweiz
"Strategischer Einkäufer" [YOUR_REGION]
"Supplier Relationship Manager" Switzerland
"Regional Supplier Manager" Switzerland
"Vendor Manager" Switzerland
"Vendor Development Manager" Switzerland
"Supplier Development Manager" Switzerland
"Supplier Performance Manager" Switzerland
"Supplier Recovery Manager" Switzerland
"Global Commodity Manager" Switzerland
"Commodity Manager" Switzerland
"Category Manager" Switzerland
```

## Priority 2 - Projects, customer-facing business and digital roles (Priority A)

### Commercial projects and expediting

<!-- role-group: commercial_projects -->

```text
"Commercial Manager" Switzerland
"Commercial Project Manager" Switzerland
"Commercial Program Manager" Switzerland
"International Project Manager" Switzerland
"International Customer Project Manager" Switzerland
"Supply Chain Project Manager" Switzerland
"International Project Supply Chain Manager" Switzerland
"Supplier Expediting Manager" Switzerland
"Expediting Manager" Switzerland
"Lead Expeditor" Switzerland
"Vendor Expeditor" Switzerland
"Supplier Industrialization Project Manager" Switzerland
"Manufacturing Transfer Project Manager" Switzerland
"APAC Procurement Manager" Singapore
"Asia Supplier Manager" Singapore
```

<!-- role-group: customer_service_projects -->

### Customer and service project coordination

```text
"Service Project Manager" Switzerland
"Service Projektleiter" [YOUR_REGION]
"Customer Project Manager" Switzerland
"Implementation Project Manager" Switzerland
```

Service/implementation titles qualify only for commercial, customer-facing or project coordination. Exclude role types the profile lists under "Hard exclusions" (for example hands-on field service, commissioning, installation, repair or deep technical troubleshooting).

<!-- role-group: sales_accounts_products -->

### Technical/commercial sales, Key Account Management, Business Development and Product Management

```text
"Technischer Vertrieb" Reisetätigkeit [YOUR_REGION]
"Technical Sales Manager" Switzerland
"Sales Project Manager" Switzerland
"Key Account Manager" [YOUR_REGION]
"Business Development Manager" Switzerland
"Product Manager" Switzerland
"Produktmanager" Reisetätigkeit Schweiz
"Customer Success Manager" Switzerland
"Customer Adoption Manager" Switzerland
"Solution Consultant" Kundenbesuche Schweiz
```

These are normal development options, not automatically low function fit or an aspirational exception. Inspect sales targets, acquisition/closing responsibility, product ownership, industry knowledge and implementation depth as honest gaps. Sales/solution consulting must be predominantly customer/business work; do not infer engineering expertise from the candidate's technical apprenticeship.

<!-- role-group: digital_automation -->

### Digital transformation, Low-Code/No-Code and AI automation

```text
"Digital Project Manager" Switzerland
"Projektleiter Digitalisierung" [YOUR_REGION]
"Digital Transformation Consultant" Switzerland
"Business Analyst" Kundenworkshops Schweiz
"Process Manager" Reisetätigkeit Schweiz
"Prozessmanager" [YOUR_REGION]
"Low Code Consultant" Switzerland
"No Code Consultant" Switzerland
"Power Platform Consultant" Switzerland
"Power Automate" Kundenbesuche Schweiz
"Workflow Automation" Switzerland
"AI Automation Consultant" Switzerland
"KI Automatisierung" Schweiz
"Vibe Coding" Switzerland
"AI Consultant" Switzerland
"KI Berater" Schweiz
"AI Project Manager" Switzerland
"KI Projektleiter" Schweiz
"AI Transformation Manager" Switzerland
"AI Adoption Manager" Switzerland
"AI Enablement" Switzerland
"Generative AI" Business Consultant Schweiz
"Copilot" Adoption Consultant Schweiz
"AI Product Manager" Switzerland
"AI Solutions" Sales Manager Switzerland
"AI Business Development" Switzerland
"Customer Success Manager" AI Switzerland
"AI Consultant" [YOUR_REGION] hybrid
"KI Berater" [YOUR_REGION] Homeoffice
"AI Project Manager" [YOUR_REGION] remote
"AI Consultant" [YOUR_HOME_BASE]
"KI" Projektleiter [TOWN_1] OR [TOWN_2] OR [TOWN_3]
```

Optional preferred direction (enable by describing it in the profile): when the profile names working with AI as a preferred direction, run every AI query in this block on each search and list gate-passing AI-work roles first. Workload, exclusion and qualification gates are unchanged; travel or office-presence relaxations apply only when the profile lists them.

Use `low-code`, `no-code`, `Power Apps`, `Power Automate`, `Microsoft 365`, `n8n`, `Make`, `Zapier`, AI/KI workflows, prototyping and AI-assisted application building as discovery variants, not as verified candidate skills. Business-process analysis, customer workshops, requirements, rollout, adoption, workflow implementation and project delivery can qualify. Production software engineering, architecture, DevOps, advanced programming, or mandatory unheld technical degrees/certifications remain material gaps or genuine hard gates as defined in the framework. Tool terms do not supply travel evidence.

<!-- role-group: mixed_supplier_quality -->

## Priority 3 - Mixed supplier and project roles (Priority B; inspect duties)

```text
"Supplier Development" Switzerland
"Supplier Quality Management" Switzerland
"Supplier Performance" Switzerland
"Supplier Recovery" Switzerland
"Vendor Development" Switzerland
"Supplier Industrialization" Switzerland
"Manufacturing Transfer" Switzerland
"Project Quality Management" Switzerland
"Supplier Expediting" Switzerland
```

<!-- role-group: selective_engineer -->

## Priority 4 - Selective Engineer-title stretch (Priority C)

```text
"Supplier Development Engineer" Switzerland
"Supplier Quality Engineer" Switzerland
"Project Quality Engineer" Switzerland
```

Engineer titles alone are not exclusions; the actual work and mandatory qualifications decide. Do not search role types the profile excludes, including under a different title. Search Priority C sparingly; show LOW function fit only as a rare separate `ASPIRATIONAL_STRETCH` after every current gate, and only for employers the profile names.

## Industry modifiers

Technical employers remain welcome: energy, grids, renewables, industrial plants, machinery, automation, aerospace, defence, marine, semiconductor equipment, manufacturing, medtech and technology. Include software, IT services and digital consulting for customer/business/digital roles. Rail remains below otherwise equal non-rail opportunities. Industry and tool labels never outrank actual duties.

## Query hygiene

- Search German and English variants; use the portal's own documented flags and recency filters (normally last 14 days). Only include recent postings or a verified open deadline; flag undated ads.
- Read the employer identity; exclude employers and role types listed under the profile's "Hard exclusions".
- Keep recurring business travel mandatory for every role family. One annual meeting, occasional theoretical travel and international context without physical duties fail the Travel Gate.
- Check the local workplace, evidenced commute, languages, work authorization and workload before recommendation. A work permit for one country does not establish cross-border permission for another.
- Do not infer China/APAC experience, Mandarin business proficiency, supplier auditing, direct sourcing, sales, product ownership or professional automation/platform expertise from search terms. International travel destinations are distinct from the local job base.
- Old Asia/remote matches stay in the history and are eligible only when their lane is enabled by the selected filter. Do not rewrite their status as expired merely because the user's preferences changed.
