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
- Pull `main`. Read [[Job Hunt]] (including "Rules for Claude", "Considered, not applied" and every note in `Applications/`), [[CV and Interview Prep]] (evidence bank, accuracy checks), the latest CV notes, [[Skills Roadmap]] and [[Portfolio Projects]].
- Read the existing notes in this folder so nothing is suggested twice.

### 2. Search
- **Target roles (in order):** junior or graduate data analyst; BI or reporting analyst; trading operations or trading assistant; sports, performance or betting analytics; insights or commercial analyst; junior data scientist; operations analyst at a data-heavy company.
- **Target employers:** startups and smaller companies, roughly 10 to 250 people, preferably venture-backed or fast-growing, in London or remote-first UK. Bonus for sport, betting and trading, fintech, insurtech, health and sports science. Avoid big household-name graduate schemes.
- **Level:** graduate or 0 to 2 years' experience. Skip anything needing several years' experience, a specific certification he doesn't have, or a visa he doesn't need to worry about (he's UK-based).
- **Where to look:** web search across startup job boards (for example Welcome to the Jungle/Otta, Work In Startups, Wellfound, Escape the City, Built In London), company careers pages, LinkedIn and Indeed listings, sports and betting tech companies.
- **Verify every opening:** confirm it's currently open from at least one live listing (ideally the company's own page), with the URL. Note the closing date if stated. If you can't confirm it's open, don't include it. Cite sources.

### 3. Pick
- Score each with the "Assessing a job advert" rules in [[Job Hunt]]: honest fit score out of 10.
- Keep only **fit 6/10 or higher**. Aim for **up to 5 new openings per run**. Runs are frequent, so most will find only a few, or none: that's fine. Fewer is fine; never pad with weak ones.

### 4. For each opening kept
1. **Opening note** in this folder: `YYYY-MM-DD Company - Role.md` (date found), with these properties:
   `type: reference`, `area: career`, `company`, `role`, `location`, `advert` (URL), `closing_date`, `deadline` (closing date if known, so it shows on [[Home]]), `fit_score`, `cv_version`, `opening_status: to review`, `company_size` (if known), `found: YYYY-MM-DD`.
   Body: what the company does (2 lines, with source), why it fits, requirements he meets (with evidence), gaps (dealbreaker / address / learn), realistic graduate target?, how to apply (portal, email, questions asked), sources.
2. **Tailored CV, named by role and company, not by number:** `CV - Role - Company` (for example `CV - Junior Data Analyst - Acme`). Follow "Rewriting CVs and cover letters" in [[Job Hunt]]: one page, only real experience, mirror the advert's terms where they genuinely match, respect the accuracy checks in [[CV and Interview Prep]]. Save the note as `10 Career/CVs/CV - Role - Company.md` (with an "About this version" callout linking the opening) and a PDF named the same way in `10 Career/Exports/Openings/Company/`. Put the CV name in the opening's `cv_version`. Add the row to the CV versions table in [[CV and Interview Prep]]. Make the PDF with whatever works on the computer (for example Python, or Word); if nothing does, save a .docx and say so.
3. **Cover letter** only if the application asks for one or it would clearly help: one page, each paragraph tied to the advert. Save beside the CV PDF. Otherwise draft 3 short answers to any application questions you can see.
4. Flag judgement calls and anything you couldn't verify in the opening note.

### 5. Finish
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
- 02-12-2026 run: 3 kept: investment data startup via GRB (8/10, closes 04-12-2026), Zable Graduate Analyst (7/10, larger than target size), Longshot Systems Sports Betting Trading Analyst (6/10). Skipped: ARQ Junior Data Analyst (needs 1 to 3 years, strong SQL and dbt, says US visa only), Mustard Systems Cricket Trader (needs deep cricket following and value betting, not evidenced), LiveScore Graduate Insights Analyst (closed 28-10-2026), Mustard graduate quant roles and Spotlight Sports Associate Data Analyst (no longer listed), Smartodds junior quant (needs an MSc).
- 02-12-2026: moved to Bradley's own computer (local session), so the cloud Career chat isn't interrupted; cloud scheduled task switched off. CVs now named `CV - Role - Company`, not numbered.
- 02-12-2026: changed to every 5 hours, every day, at Bradley's request. No summary after each run; openings and CVs sent when he asks.
- 02-12-2026: set up. Runs Monday and Thursday 07:40 via a scheduled task into the Career chat.
