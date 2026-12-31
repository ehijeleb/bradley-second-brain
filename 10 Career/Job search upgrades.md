---
type: reference
area: career
status: active
---
# Job search upgrades

> [!info] What this is
> Ideas to find more jobs, find better-fitting ones, make stronger CVs and apply faster. Researched in the Career chat on 31-12-2026. Nothing here is switched on yet: each item says who does it. Tick items as they're done and add a dated line to the [[Job Hunt]] Status log.

## Where things stand (31-12-2026)
- 22 applications since the start; 1 interview (APP-001 ION, fit 8, trading operations), 1 online test (APP-010 Zable), 7 rejections, 1 dropped, 12 waiting.
- The openings search kept nothing for two weeks (06-12 to 20-12), then 4 on 21-12. It only keeps startups and smaller firms (about 10 to 250 people) and skips big graduate schemes, so the pool is small.
- An upload problem on 21-12-2026: Employment Hero (Palladium) couldn't read the Chrome-made PDF, a Word file or a Word-made PDF.

## 1. Find more jobs
- [x] **Widen the search (done 31-12-2026, Bradley agreed).** Options: also keep junior or graduate analyst roles (not schemes) at mid-size firms of 250 to 5,000 people, and add a short "graduate scheme deadlines" sweep, as many 2027 schemes close January to March. This is the biggest lever on volume.
- [x] **More applicant-tracking systems in the search (added to the search instructions 31-12-2026).** The search reads Ashby, Greenhouse, Lever and Workable. Many UK scale-ups use others with public job feeds: SmartRecruiters, Recruitee, Personio, Teamtailor, Pinpoint, Breezy and Employment Hero; mid-size firms often use Workday, which has an unofficial public job endpoint ([Apify summary](https://apify.com/jobscrawler/workday-jobs-api.md)). Check each feed works before relying on it.
- [x] **Indeed through JobSpy (installed and added to the search 31-12-2026; Google Jobs returned nothing in testing).** [python-jobspy](https://pypi.org/project/python-jobspy) pulls listings from Indeed (the most stable source), Google Jobs and others. Skip LinkedIn (it blocks scraping quickly) and check each site's terms first. Every hit still gets verified on the employer's own page.
- [ ] **Job alerts you set up yourself (Bradley, 20 minutes).** Daily alerts for "graduate data analyst" and "junior analyst", London, entry level, on LinkedIn, [Welcome to the Jungle](https://www.welcometothejungle.com/en) (formerly Otta), [Bright Network](https://www.brightnetwork.co.uk/graduate-jobs/data-science-analytics/), [TargetJobs](https://targetjobs.co.uk/graduate-jobs/it/data) and Wellfound. LinkedIn has the most UK volume but also ghost jobs and reposts ([We Are Founders](https://www.wearefounders.uk/eight-places-to-find-early-stage-startup-jobs-in-the-uk-and-what-each-is-actually-good-for/)). Paste or forward anything interesting to the Career chat for a fit check.

## 2. Find better-fitting jobs
- [ ] **Learn from results (Claude, monthly).** Your one interview so far is the highest-fit role (8/10, trading operations); training-scheme and big-firm applications have been rejected. A monthly look at which sectors, fit scores and company sizes got replies would show where to focus. Needs every outcome logged, so tell the Career chat when you hear back.
- [ ] **Ask rejections for feedback (Bradley).** One short reply to each rejection after an interview or test; feedback goes in the application note.

## 3. Better CVs and applications
- [ ] **A real SQL project (Bradley, with Claude as tutor; a weekend).** SQL comes up in nearly every advert and is your thinnest skill. Load a dataset you know (your reselling data, or a public football dataset) into SQLite, write 10 to 15 queries yourself (joins, GROUP BY, window functions) answering real questions, and put it on GitHub and your portfolio site. Then CVs can say "SQL project" instead of "course completed".
- [ ] **Power BI: finish "How it's built", then consider PL-300 (Bradley).** Work through [[Reselling Dashboard]] first. The PL-300 Power BI Data Analyst exam is about £113 ([Readynez](https://www.readynez.com/uk/blog/a-uk-guide-to-microsoft-pl-300-certification-costs-career-value/)); Microsoft's learning path and practice assessments are free. No free PL-300 vouchers were running as of 2026 ([Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5836998/pl-300-certification-exam-to-get-50-discount-as-of)).
- [ ] **Saved application answers (Claude, now).** One note with your standard answers (right to work, notice period, salary range, "why this company" pattern, and the Python, SQL and Power BI answers written for Castle Trust) so forms take minutes.
- [ ] **Upload-safe CV by default (Claude).** Keep the PDF, and send a plain Word version with each CV in case a site's CV reader fails.
- [ ] **LinkedIn profile (Bradley, with Claude drafting).** Headline aimed at graduate data and trading operations roles, the Tableau dashboards and portfolio in Featured, Open to Work visible to recruiters only.

## 4. Apply faster ("auto-apply")
- **Recommended: assisted apply, not auto-apply.** A tool fills the form, you check it and click Submit. Options:
  - Claude in Chrome in the Career chat, no install needed: open the application, Claude fills the fields from your saved answers, you upload the CV and press Submit.
  - The [Proficiently](https://github.com/proficientlyjobs/proficiently-claude-skills) plugin's Apply command (Greenhouse, Lever, Workday), reviewed 31-12-2026: US defaults, keeps its own copy of your data outside the vault.
- **Not recommended: bots that mass-apply** (for example LinkedIn Easy Apply bots). They send untailored applications, can get an account flagged, and go against the honest, tailored approach in [[Job Hunt]]. Claude also never submits an application without your yes for that one application.

## 5. Interviews and tests
- [ ] **Mock interviews in the Career chat (Bradley asks).** Competency questions from your stories, technical statistics questions, and role-specific ones (trading operations, credit risk).
- [ ] **Practise aptitude tests.** CCAT (Zable), and numerical and situational tests used by graduate schemes; free practice sets exist on most test publishers' sites.

## Sources
- [python-jobspy](https://pypi.org/project/python-jobspy) (read 31-12-2026)
- [Apify: Workday jobs API](https://apify.com/jobscrawler/workday-jobs-api.md) (read 31-12-2026)
- [We Are Founders: eight places to find early-stage startup jobs](https://www.wearefounders.uk/eight-places-to-find-early-stage-startup-jobs-in-the-uk-and-what-each-is-actually-good-for/) (search excerpt, 31-12-2026)
- [Bright Network: data science and analytics](https://www.brightnetwork.co.uk/graduate-jobs/data-science-analytics/), [TargetJobs: data graduate jobs](https://targetjobs.co.uk/graduate-jobs/it/data) (search results, 31-12-2026)
- [Readynez: PL-300 costs](https://www.readynez.com/uk/blog/a-uk-guide-to-microsoft-pl-300-certification-costs-career-value/), [Microsoft Q&A: PL-300 discounts](https://learn.microsoft.com/en-us/answers/questions/5836998/pl-300-certification-exam-to-get-50-discount-as-of) (search results, 31-12-2026)
- [Proficiently Claude skills](https://github.com/proficientlyjobs/proficiently-claude-skills) (read 31-12-2026)

Back to [[Job Hunt]]
