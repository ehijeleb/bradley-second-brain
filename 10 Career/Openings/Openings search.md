---
type: area
area: career
status: active
---
# Openings search

> [!info] What this is
> A scheduled task on **Bradley's own computer** (a local Claude Code session in this vault, not a cloud chat) runs **every 5 hours** and runs the instructions below: find openings at smaller companies and startups, check them, and get a tailored CV ready for each good one. **Claude never applies.** Bradley reviews each opening and applies himself, then tells the Career chat so it can be logged in [[Job Hunt]].
> Set up 02-12-2026 at Bradley's request. Edit this note to change what Claude looks for.

## Openings found
```base
filters:
  and:
    - file.inFolder("10 Career/Openings")
    - opening_status != null
views:
  - type: table
    name: To review
    filters:
      and:
        - opening_status == "to review"
    order:
      - file.name
      - company
      - role
      - fit_score
      - deadline
      - cv_version
    sort:
      - property: deadline
        direction: ASC
  - type: table
    name: All
    order:
      - file.name
      - company
      - role
      - fit_score
      - opening_status
      - deadline
```

## Instructions for Claude (each run)

### 1. Get up to date
- Pull `main`. Read [[Experience bank]] first: it's the full record of everything Bradley has done and the only source for CVs. Then [[Job Hunt]] (including "Rules for Claude", "Considered, not applied" and every note in `Applications/`), [[CV and Interview Prep]] (accuracy checks), [[Target companies]] and [[Outreach]].
- Read the existing notes in this folder so nothing is suggested twice.

### 2. Search
**What to look for**
- **Roles (in order):** junior or graduate data analyst; BI, reporting or MI analyst; trading operations / trading assistant / bet execution; sports, performance or betting analytics; insights or commercial analyst; operations or data quality analyst; junior data scientist; analyst at a sports or betting data company.
- **Employers:** startups and smaller companies, roughly 10 to 250 people, preferably venture-backed or growing, in London or remote-first UK. Bonus for sport, betting and trading, fintech, insurtech, health and sports science, data consultancies. Avoid big household-name graduate schemes.
- **Level:** graduate or 0 to 2 years. Skip roles needing several years' experience or skills he doesn't have (check [[Experience bank]]).

**Where to look, in this order each run**
1. **Job APIs, if set up** on this computer as environment variables (`ADZUNA_APP_ID` + `ADZUNA_APP_KEY`, `REED_API_KEY`): query them for the roles above in London, posted in the last 7 days. Never print, save or commit the keys.
2. **[[Target companies]]:** open each company's careers page and look for suitable roles. Rotate if the list is long: at least 5 companies per run, all of them over a day.
3. **Startup job hosts:** web searches like `site:jobs.ashbyhq.com "data analyst" London`, `site:boards.greenhouse.io "junior analyst" London`, `site:jobs.lever.co "graduate" analyst London`, `site:apply.workable.com "data analyst" London`, `site:teamtailor.com analyst London`.
4. **VC portfolio boards:** Seedcamp talent portal, Balderton careers portal, Venture Capital Careers (London startups).
5. **Startup and graduate boards:** Welcome to the Jungle (Otta), Work In Startups, Wellfound, Escape the City, Built In London, GRB, Milkround, TargetJobs, Gradcracker, Bright Network.
6. **Sports and betting:** BettingJobs (Analytics and BI), company careers pages of sports data firms found along the way.
7. **General search** with phrases like "graduate data analyst startup London", "junior analyst sports data London", "trading assistant graduate London", "entry level analyst fintech startup London".

**Grow the hit list:** any promising small company found along the way (even with no suitable role yet) goes into [[Target companies]] with one line on what it does and a source.

**Verify every opening:** open the live listing, ideally on the company's own page or ATS. Note the URL, posting date if shown, and closing date. Skip anything that looks closed, older than about 6 weeks with no closing date, or a repost by an agency with no employer named. If it can't be verified, leave it out. Cite sources.

### 3. Pick
- Score each with the "Assessing a job advert" rules in [[Job Hunt]]: honest fit score out of 10.
- Keep only **fit 6/10 or higher**. Aim for **up to 5 new openings per run**. Runs are frequent, so most will find only a few, or none: that's fine. Fewer is fine; never pad with weak ones.

### 4. For each opening kept
1. **Opening note** in this folder: `YYYY-MM-DD Company - Role.md` (date found), with these properties:
   `type: reference`, `area: career`, `company`, `role`, `location`, `advert` (URL), `closing_date`, `deadline` (closing date if known, so it shows on [[Home]]), `fit_score`, `cv_version`, `opening_status: to review`, `company_size` (if known), `found: YYYY-MM-DD`.
   Body: what the company does (2 lines, with source), why it fits, requirements he meets (with evidence), gaps (dealbreaker / address / learn), realistic graduate target?, how to apply (portal, email, questions asked), sources.
2. **Tailored CV, named by role and company, not by number:** `CV - Role - Company` (for example `CV - Junior Data Analyst - Acme`). Build it from [[Experience bank]] only, choosing the projects and wording that best match the advert. Follow "Rewriting CVs and cover letters" in [[Job Hunt]]: one page, only real experience, nothing marked **Check** in the bank, mirror the advert's terms where they genuinely match, respect the accuracy checks in [[CV and Interview Prep]]. Save the note as `10 Career/CVs/CV - Role - Company.md` (with an "About this version" callout linking the opening) and a PDF named the same way in `10 Career/Exports/Openings/Company/`. Put the CV name in the opening's `cv_version`. Add the row to the CV versions table in [[CV and Interview Prep]]. Make the PDF with whatever works on the computer (for example Python, or Word); if nothing does, save a .docx and say so.
3. **Cover letter** only if the application asks for one or it would clearly help: one page, each paragraph tied to the advert. Save beside the CV PDF. Otherwise draft 3 short answers to any application questions you can see.
4. Flag judgement calls and anything you couldn't verify in the opening note.

### 5. Outreach (once a day: the first run after 08:00)
- Add up to 3 suggestions to [[Outreach]]: a recruiter worth contacting, or a type of person at a company with a live opening (with the exact LinkedIn search to find them) and a tailored draft message. Use only public information: company, role title, public posts. Don't collect personal contact details.
- If a recruiter or agency turns up that fits (data, analytics, betting, graduate), add it to the recruiters table with a source.

### 6. Finish
- Add a dated line to this note's Status log: how many found, kept and why any were skipped.
- **Do not** log anything in `Applications/` or the Live applications list. Only when Bradley says he's applied: log it with the next `APP-` ID, set the opening's `opening_status` to `applied`, and link the two.
- If he says no to one: set `opening_status: skipped` and move it on.
- Commit and push to `main`.
- Don't send a summary after a scheduled run: end with one short line (for example "Openings run: 2 new, 6 to review"). If nothing new turned up, say so in that line.
- **When Bradley asks for them:** send the CV PDFs (and any cover letters) as files in the Career chat, and give the details of each "to review" opening: company and what it does, role, fit and why, closing date (soonest first), link, how to apply, and anything to check.

## Limits
- Runs need Bradley's computer on and Claude running. A missed run is fine; the next one catches up.
- On his computer Claude can open job sites directly, so verify on the live listing. If an opening can't be verified, leave it out rather than guess.
- Claude can't submit applications or create accounts. Bradley applies.

## Status log
- 05-12-2026 21:40 run (the early scheduled run, started late): nothing new kept. Reed and Adzuna (27 role phrases, London, last day, 1,053 results, 349 after filtering; about 50 postings dated today, mostly banks, large firms, agencies or roles already seen; Reed had nothing new today), Ashby, Greenhouse, Lever and Workable feeds for 288 startups and sports firms (54 boards with jobs, no junior-looking role since 05-12-2026) and web searches (startup ATS boards, graduate sports trading). Skipped: Ogilvy Junior Commercial Analyst, Sainsbury's Associate Analyst and Autotrader Performance Analyst (large household-name employers), Babyzone Economics and Research Analyst (aggregator repost, looks US-based), Foresters Financial Transformation Analyst (business analysis and change, not data; large insurer), Kroo Junior Data Protection Analyst (privacy compliance, not data analysis), STEM Solutions Graduate Football and Rugby Trader (agency, employer not named), Ivee Junior Data Analyst (posted 06-2026, too old), Marshmallow Junior Pricing Data Scientist, Validus, Sainsbury's Metadata and Spotify (seen before). Outreach not due (early run).
- 05-12-2026 00:05 run: nothing new kept. Reed and Adzuna (27 role phrases, London, last day, 976 results, 308 after filtering; about 30 non-agency postings since 04-12-2026, all banks, large firms, finance roles or ones already seen) and Ashby, Greenhouse, Lever and Workable feeds for 288 startups and sports firms (54 boards with jobs, 1 junior-looking role since 04-12-2026). Web searches not rerun, as the 23:50 run had just checked them. Skipped: Faculty Data Scientist, Zable Operations Analyst, Ebury Commercial Analyst, Rothesay Graduate Quantitative Credit Risk Trader and Sainsbury's Metadata and Data Quality Analyst (all seen before), PPL Risk and Assurance Analyst (risk and audit, not data analysis), Flight Centre Revenue Management Analyst (large company, experienced). Outreach not due (before 08:00).
- 04-12-2026 11:10 run (the early scheduled run, started late): nothing new kept. Reed and Adzuna (27 role phrases, London, last day, 1,098 results, 357 after filtering, 26 non-agency ones posted today; all banks, large firms, experienced roles or ones already seen). ATS feeds and board searches not rerun, as the 10:55 manual run had just checked them. Skipped: Ebury Commercial Analyst, Rothesay Graduate Quantitative Credit Risk Trader and Zable Operations Analyst (seen before), Sainsbury's Metadata and Data Quality Analyst (large company), Starling Data Privacy Analyst (not data analysis, experienced), NatWest Markets Compliance Data Analyst (bank). Outreach skipped (already added today).
- 04-12-2026 23:50 run: nothing new kept. Reed and Adzuna (27 role phrases, London, last day, 1,098 results, 357 after filtering; today's non-agency postings were mostly banks, large retailers and roles already seen), Ashby, Greenhouse, Lever and Workable feeds for about 290 startups and sports firms (54 boards with jobs, 5 junior-looking roles since 03-12-2026) and web searches (junior data analyst startups, graduate sports trading). Skipped: Faculty Data Scientist (client-facing delivery role, may need SC clearance, not graduate level), Stellar Select Product Analyst Mortgages (agency, employer not named, mortgage sourcing focus), Sainsbury's Metadata and Data Quality Analyst (household-name employer), Marshmallow Junior Pricing Data Scientist and Spotify Data Scientist Audiobooks (seen before), Zable Operations Analyst and Ebury Commercial Analyst (seen before), Gousto Junior Data Analyst (no longer accepting applications), Monica Vinader Junior Data Analyst (listing removed). Outreach already added today.
- 04-12-2026 10:55 manual run (Bradley asked): nothing new kept. Reed and Adzuna (27 role phrases, London, last day, 373 results, 158 after filtering; mostly banks, agencies and roles already seen at 10:15), Ashby, Greenhouse, Lever and Workable feeds for about 330 startups, fintechs, insurers and sports firms (61 boards with jobs, nothing new and junior in London since 02-12-2026), and web searches (startup ATS boards, sports trading). Skipped: Rothesay 2027 Graduate Programme Quantitative Credit Risk Trader (published 02-12-2026, closes 10-01-2027, starts 13-09-2027; wants a 2:1 "from a leading university" and a clear interest in trading or structured finance, pricing credit and illiquid fixed income; fit about 5/10, a stretch if Bradley wants it, [Greenhouse](https://job-boards.greenhouse.io/rothesaygraduates/jobs/8811239002)), Ebury Commercial Analyst (2 to 4 years), Spotify Data Scientist Audiobooks (large, experienced), White Swan Data Junior Data Analyst (removed 13-11-2026), Spreadex Junior Rugby Trader (listing gone), ATP Challenger intern (internship), Profectus "Data Analyst" (agency, actually Analytics Engineer). Outreach already added today.
- 04-12-2026 10:15 run: 2 kept, with CVs: Validus Risk Management Trading Operations Analyst (7/10, published 03-12-2026 on Validus's Workable board, for recent graduates, reconciliation-heavy; no closing date) and Policy Expert Pricing Analyst (7/10, first published 23-11-2026 on its Greenhouse board, essentials are a numerate degree, some SQL or Python and Excel; no closing date). Both larger than target size; no cover letters (optional on both). Reed and Adzuna (27 role phrases, London, last 2 days, 468 results, 208 after filtering; mostly banks, agencies, construction and roles needing experience). Not rerun this time: the startup ATS feeds and board searches (checked at 00:05). Skipped: Policy Expert Risk Pricing Analyst (1+ years in insurance pricing), Validus Client Operations Associate (fund operations analyst or senior analyst), Vitality R&D Actuarial Analyst (advanced SQL), Bruin Trading Systems Analyst (£70,000 to £80,000, experienced), Engelhart internships (sandwich placement students), GRB Graduate Research Analyst (executive search, not data), McGregor Boyall Data Quality Analyst (bank contract via agency). Outreach: 3 suggestions added.
- 04-12-2026 00:05 run: nothing new kept. Reed and Adzuna (26 role phrases, London, since 03-12-2026, 176 results after filtering; mostly banks, agencies, retail buying and roles needing experience), Ashby, Greenhouse, Lever and Workable feeds for about 290 startups and sports firms (54 boards with jobs, 12 new junior-looking roles since 30-11-2026), and web searches (Workable, Ashby, sports trading, sports data). Skipped: Beamery Data Scientist (junior, £55,000 to £65,000, hybrid, posted 01-12-2026; wants an AI, ML or CS degree plus NLP, Transformers, LLMs and Git, so fit about 5/10; a stretch if Bradley wants to try, [Ashby](https://jobs.ashbyhq.com/beamery/5ce07b84-9eff-40a1-98c9-19bec35dd95e)), Pleo Fraud Analyst (needs fraud decisioning experience), Zable Associate CEO Office (1 to 3 years), Upward Trend Execution Trader (agency, 2 to 10 years), Augment Risk Analyst (removed 15-06-2026), Two Circles (no early careers role listed now), GWI and Moneyfarm (no junior roles). Outreach not due (before 08:00).
- 03-12-2026 20:30 run: nothing new kept. Reed and Adzuna (25 role phrases, London, last 2 days, 325 results after filtering; mostly agency trainee schemes, banks, senior roles or ones already seen), Greenhouse, Lever and Ashby feeds for about 200 startups, Workable boards for sports and betting firms (Spotlight Sports, Mustard, Longshot, Starlizard: no new junior roles), TargetJobs and Workable searches. Skipped: Global Expat Pay Junior Global Compensation Analyst (payroll operations and customer success, not data; fit 5/10), Alexander Lloyd Pension Data Analyst (agency, needs pensions migration experience), Lendable Graduate Analyst (same scheme as Zable, already applied, [[APP-010 Zable - Graduate Analyst]]; posted 28-08-2026), Lendable Operations Analyst (seen before), Monzo Credit Analyst (experienced), LiveScore Graduate Insights Analyst and Quantum Graduate Business Analyst (closed), FE fundinfo Graduate (listing gone). Outreach already added today.
- 03-12-2026 manual run (Bradley asked): 1 kept: dunnhumby Shopper Insights Client Associate (6/10, Waitrose team, first published 24-11-2026, no closing date; large company, kept as a genuine entry-level insights role), with CV. Reed and Adzuna (25 role phrases, London, since 02-12-2026, about 400 results, 188 after filtering), Greenhouse, Lever, Ashby and Workable job feeds for about 170 fintech, insurtech, health, sports and betting companies, Escape the City and startup.jobs searches. Skipped: Marshmallow Junior Pricing Data Scientist (posted today, but needs a research Masters or PhD), ATG Entertainment Data Scientist (pricing experience and causal inference), Zable Operations Investigations Graduate (complaints handling), Moneybox Commercial Associate (2 to 4 years), Q5 Research Analyst (12-week contract from 09-2027), Pion Junior Data Analyst (closed), Lewisham and Greenwich NHS Population Health Data Analyst (experienced level), Pareto and ITOL "graduate schemes" (sales and training-provider ads).
- 03-12-2026: FDJ United Junior Quantitative Analyst listing gone by the time Bradley went to apply; marked closed. Tip: apply to good fits the same day.
- 03-12-2026 19:00 run: nothing new kept. Reed and Adzuna (25 role phrases, London, last 3 days, 412 results after filtering; mostly agency trainee schemes, banks or roles needing experience), Ashby, Greenhouse, Lever and Workable searches, sports trading searches, and the boards of Spotlight Sports, Mustard, Hudl, Fospha and Intropic. Skipped: Intropic Quantitative Analyst, Client Solutions (junior, Python and pandas, fit about 6/10, but no longer on Intropic's job feed and no posting date, so couldn't verify it's current), Fospha Junior Data Scientist and Graduate Customer Intelligence Executive (first published 20-08-2026 and 06-07-2026, older than 6 weeks), Trustpilot Data Analyst Trust (FTSE 250, not graduate level), Wunderman Thompson Junior Commercial Analyst (finance modelling, large agency), Two Circles Analyst Early Careers and YouGov Graduate Analyst Sport (listings gone), Aiviq Junior Data Analyst, Metric Gaming Junior Sports Trader, Sporting Index Junior Trader, Dabble Junior Sports Trader and Uncapped Junior Commercial Strategy Analyst (all closed), GRB Junior Data Analyst 37791 (already applied, [[APP-009 Investment Data Startup (via GRB) - Junior Data Analyst]]). Outreach already added today.
- 03-12-2026 10:00 run: 1 kept: FDJ United Junior Quantitative Analyst (7/10, sportsbook Quant Research team, verified on FDJ United's careers page, first listed 26-11-2026, no closing date; large group, kept for the strong fit), with CV. Reed and Adzuna (24 role phrases, London, last 7 days, 1,211 results, 245 after filtering), ATS and sports trading searches, Spreadex careers. Skipped: Capital on Tap Sales Analyst (2+ years, strong SQL), Zable Growth Analyst (3+ years, SQL, dbt), CFO Insights Growth Strategy Analyst (marketing and copywriting, not data), Arcas Technology Data Analyst (2 to 3 years, Power BI), McGregor Boyall Cricket Data Scientist (agency, mid to senior), Superbet Junior Sports Quantitative Analyst (board closed), Venture Up graduate sports quant (agency, no employer), Spreadex (only customer support listed), Mustard Graduate Programme US Sports (posted 17-07-2026, too old). Outreach already added today.
- 03-12-2026 morning run: nothing new kept. Reed and Adzuna (20 role phrases, London, last 7 days, 949 results, about 240 after filtering; mostly agencies, banks or roles needing experience), ATS boards (Ashby, Greenhouse, Lever, Workable for about 70 startups and sports firms), startup.jobs, Built In London, Welcome to the Jungle and TargetJobs. Skipped: White Swan Data Sports Trader (entry level, fit about 6/10, but the live ATS postings date from 03-07-2026 and 29-09-2026, older than 6 weeks; suggested in [[Outreach]] instead), Zable Analyst and Operations Analyst (1 to 2 years, strong SQL; Graduate Analyst already applied), DV Trading Trading Operations Analyst (5+ years), Veremark Data Analyst (3+ years, strong SQL), The Gym Group Commercial Analyst (1 to 2 years, practical SQL and A/B testing; large company), Plum Trading and Settlement Specialist (needs trading and settlement experience), Apex Football Data Analyst (agency network, no employer), Quantum Graduate Commercial Insights Analyst (closed 23-11-2026), White Swan Football Trader (removed 23-07-2026). Outreach: 3 suggestions added.
- 02-12-2026 evening run: nothing new kept. Reed and Adzuna (17 role phrases, London, last 7 days, about 1,150 results, mostly agency trainee schemes or senior roles), then ATS and board searches, Built In London entry level, BettingJobs, and careers pages for Football Radar (no jobs), Starlizard (nothing listed on Gradcracker) and Twenty First Group (no current role found). Skipped: Atom Learning Data Analyst (wants SQL data models others rely on, BigQuery and dbt; fit 4/10), Ursus Capital Trading Analyst (family office, suits someone already in operations or trade support, top-tier academics, IMC and CFA; fit 5/10), Immersive Associate Data Analyst (says 3 to 4 years, solid SQL), Harnham "Analyst" (agency, no employer, actually Leicestershire, strong SQL), Native Graduate Data Analyst, Dabble Junior Sports Trader, Smarkets Compliance Operations Analyst and an Immediate Media junior data analyst listing (all closed), LiveScore Graduate Insights Analyst (closed 28-10-2026). Outreach already added today.
- 02-12-2026 full run: Reed and Adzuna APIs used first (about 270 London results from the last 14 days, mostly irrelevant), then target companies (Longshot, Spotlight Sports, Starlizard, Smartodds, Mustard, Twenty First Group), ATS and board searches. 1 kept: Carnall Farrar Analyst Graduate Programme (7/10, closes 06-12-2026), with CV, cover letter and draft answers. Skipped: DV Trading Junior Trading Operations Analyst (good fit, but posted 22-09-2026, older than 6 weeks; still live), Crystal Palace Assistant First Team Analyst (needs professional football analysis experience and Hudl Sportscode), Kpler Junior Data Quality Analyst (1 to 2 years and solid SQL, 850+ people), Longshot Graduate ML Researcher and Smartodds Quant Analyst (need a PhD or Masters), White Swan Data Junior Data Analyst and Levels Data Migration Analyst (removed), GRB graduate data analyst 37425 (closed, same startup as before). Scheduled task "Job openings search" not found on this computer.
- 02-12-2026: Adzuna and Reed API keys saved as Windows environment variables on Bradley's laptop (values not stored anywhere in the vault). Runs can use them after the Claude app restarts.
- 02-12-2026: instructions expanded: sources in order, ATS and VC board searches, [[Target companies]] hit list, [[Experience bank]] as the only CV source, daily outreach suggestions into [[Outreach]].
- 02-12-2026 run: 3 kept: investment data startup via GRB (8/10, closes 04-12-2026), Zable Graduate Analyst (7/10, larger than target size), Longshot Systems Sports Betting Trading Analyst (6/10). Skipped: ARQ Junior Data Analyst (needs 1 to 3 years, strong SQL and dbt, says US visa only), Mustard Systems Cricket Trader (needs deep cricket following and value betting, not evidenced), LiveScore Graduate Insights Analyst (closed 28-10-2026), Mustard graduate quant roles and Spotlight Sports Associate Data Analyst (no longer listed), Smartodds junior quant (needs an MSc).
- 02-12-2026: moved to Bradley's own computer (local session), so the cloud Career chat isn't interrupted; cloud scheduled task switched off. CVs now named `CV - Role - Company`, not numbered.
- 02-12-2026: changed to every 5 hours, every day, at Bradley's request. No summary after each run; openings and CVs sent when he asks.
- 02-12-2026: set up. Runs Monday and Thursday 07:40 via a scheduled task into the Career chat.
