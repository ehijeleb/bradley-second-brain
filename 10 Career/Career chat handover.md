---
type: reference
area: career
---
# Career chat handover

> [!info] What this is
> Written 31-12-2026 at the end of a long Career chat, so a new Career chat can pick up without the history. Read this first, then the notes it links. Update the "Still to do" list as things get done.

## Goal
Land Bradley a graduate or junior analyst job in London (data, BI, trading operations, insights, risk or pricing, sports or betting analytics), honestly: real experience only, honest fit scores, tailored one-page CVs. He's "locked in" on applying from January 2027.

## How Bradley likes to work
- Short replies. He often answers in a few words; act on them.
- Send each upload file as **`Bradley Duke CV.pdf`** (cover letters `Bradley Duke Cover Letter.pdf`), one file per message with the company in the caption. Upload copies go in the scratchpad, not the vault.
- Positive framing, but never false: SQL is "can write queries to filter, join and aggregate (W3Schools course)", no project yet. Power BI: he runs and refreshes his dashboard; Claude Code built it. Don't mention Claude Code on application forms unless it's the AI system project; on CVs it's fine ("designed and directed an AI coding agent").
- **Dashboards on CVs and letters (Bradley, 31-12-2026):** describe them as Power BI dashboards that track his finances, with Python scripts pulling the records from his personal vault. No "sales" or "stock" wording. Keep "designed and directed an AI coding agent" where the AI system is described.
- **Not on CVs:** the automated job search (could read badly), reselling as work experience (people frown on it; keep it out of interests too on new CVs), the internship "2-day" and "15%" figures (false).
- All the usual rules in `CLAUDE.md` and "Rules for Claude" in [[Job Hunt]] apply.

## Where things live
- [[Job Hunt]]: hub, Rules for Claude, Status log, Waiting on. Applications in `10 Career/Applications/` (APP-001 to APP-026 so far; APP-027 expected for S&P Global).
- [[Experience bank]]: the only source of facts for CVs (includes the AI-run operations system, added 21-12-2026).
- [[Openings search]]: search instructions (widened 31-12-2026 to mid-size and larger firms plus graduate schemes, more ATS feeds, Indeed) and its Status log. Openings in `10 Career/Openings/`, CVs in `10 Career/CVs/`, PDFs in `10 Career/Exports/Openings/<Company>/`.
- [[Job search upgrades]]: the improvement plan, with what's done and what's left.
- [[Contacts and Recruiters]], [[Outreach]], [[CV and Interview Prep]] (CV table).

## Applications (31-12-2026)
- **Live:** APP-009 investment data startup (GRB), APP-010 Zable (CCAT done; festive delay), APP-012 Longshot, APP-014 dunnhumby, APP-020 Castle Trust (reviewed from January), APP-021 pharma consultancy (GRB), APP-022 marketing analytics (GRB), APP-023 and APP-024 Rothesay (roles unknown; Bradley isn't sure).
- **Rejected in December** (found in Gmail 31-12-2026): ION after interview, Carnall Farrar, Aon, Validus, Policy Expert, Sainsbury's, Babyzone, Jumpstart; The Connection in November.
- **Not finished:** Palladium (Employment Hero couldn't read the CV: PDF, Word and Word-made PDF all failed). Closes 31-01-2027.

## Openings to review (CVs made, not applied)
Soonest first: WaterAid Junior Analyst (6/10, closes 04-01-2027, cover letter and written answer written 31-12-2026, Bradley to personalise), the7stars Graduate Analyst (7/10, cover letter done, apply fast), Trading 212 Graduate Transfer Operations Analyst (7/10), THE TEAM Junior Data Analyst (7/10, Workday), Moneybox Treasury Associate (6/10), Quantium Graduate Data & AI Analyst (7/10, needs NTU transcript, Sept 2027), Vortexa Graduate Energy Market Analyst (7/10, Sept 2027). A scheduled run was adding Acrisure Broker Analyst (the Career chat scored it about 5/10).

## Still to do
- [ ] WaterAid, closes 12:00 on 04-01-2027: cover letter and written answer written 31-12-2026 ([[Cover letter - Junior Analyst - WaterAid]]). Bradley to add his own reason for WaterAid, then apply; log it once he confirms.
- [ ] 01-01-2027 09:00: a one-off scheduled task ("Send reply to Sanket") sends Bradley's approved LinkedIn reply and S&P Global CV to Sanket Shah (Ascendion) and logs APP-027. Check it ran; if not, Job Hunt Next actions will say why.
- [ ] Fill the "ASK BRADLEY" lines in `.proficiently/application-data.md`: right to work, sponsorship, notice period (also not in the Experience bank).
- [ ] Palladium: find a way to submit (skip the CV parse, enter details by hand, or email the team).
- [ ] Log any application Bradley confirms; check his Gmail for replies now and then (see tools below).
- [ ] From [[Job search upgrades]]: SQL project (Bradley writes the queries), Power BI "How it's built" then PL-300, saved application answers note, LinkedIn refresh, job alerts, monthly results review.

## What's available
- **Claude in Chrome:** Bradley's Chrome. Gmail there is **bradleyduke48@gmail.com** (his; confirm the account in the page title before reading). The Gmail and Calendar connectors are benedict.ibha: never use them. LinkedIn works there too. Sending any message needs Bradley's yes for that message.
- **Scheduled tasks:** "Job openings search" (every 5 hours), "Job openings search (before daily plan)" (06:45), "Daily plan" (08:00), and the one-off Sanket reply.
- **Job APIs:** Reed and Adzuna keys in Windows user environment variables (never print them). Public ATS feeds: Greenhouse (`boards-api.greenhouse.io/v1/boards/<slug>/jobs`), Ashby (`api.ashbyhq.com/posting-api/job-board/<slug>`), Workable and Workday (these rate-limit scripts; use them through Chrome, for example `fetch('/wday/cxs/<tenant>/<site>/jobs')` on the careers page).
- **Indeed:** `python "10 Career/_scripts/jobspy_search.py" 72` (needs `PYTHONIOENCODING=utf-8`).
- **Plugins:** Proficiently (job search on hiring.cafe, apply form-filling; its data folder is `.proficiently/` in this vault, so run it from this folder) and Career Desk (CV review, fit check, interview prep; loads in new chats). Also the resume-cover-letter skill.
- **PDFs:** `python "10 Career/_scripts/render_cv.py" <cv.md> <out.html>` (takes the text from "BRADLEY DUKE" to "Back to [["), `render_cl.py` for cover letters (from "Bradley Duke / London"), then headless Chrome: `chrome --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf="<pdf>" "<html>"`. Check one page with PyMuPDF (bottom of text under about 800 of 842). `cv_docx.py <cv.md> <out.docx> [font size]` makes a plain Word version; Word itself can export a Word-made PDF.

Back to [[Job Hunt]]
