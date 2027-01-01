---
type: project
area: career
status: active
deadline: 
waiting_on: 
---
# Job Hunt

> [!info] Snapshot
> **What:** Bradley's search for a graduate role on a finance or technology route. **Primary target: data analyst.** Also open to adjacent roles where maths, data and sport or performance analysis are valued (data science, BI, sports or performance analysis, betting and trading analytics, insurance, actuarial, consultancies with sport or health clients).
> **Background:** 2:1 BSc Mathematics and Sports Science. Currently a sales assistant at [[Bershka]]. Based in London, willing to relocate.
> **Where things live:** one note per application in `10 Career/Applications/` (from the **Application** template). CVs and cover letters in [[CV and Interview Prep]]. People in [[Contacts and Recruiters]]. Skills in [[Skills Roadmap]], evidence in [[Portfolio Projects]].
> **Excel copy:** ask Claude for "an Excel export of my applications". It writes `10 Career/Exports/Application tracker.xlsx` from the notes (the notes are the main copy).

> [!todo] To fill in
> Bradley has already started applying. First time in: add each application so far (see [[Start here]]).

## Live applications
```base
filters:
  and:
    - type == "application"
    - file.inFolder("10 Career/Applications")
views:
  - type: table
    name: Live
    filters:
      and:
        - status != "done"
    order:
      - app_id
      - company
      - role
      - stage
      - date_applied
      - closing_date
      - next_step
      - deadline
      - fit_score
    sort:
      - property: app_id
        direction: ASC
  - type: table
    name: All
    order:
      - app_id
      - company
      - role
      - stage
      - date_applied
      - fit_score
      - cv_version
    sort:
      - property: app_id
        direction: ASC
```

## Next actions
- [ ] **01-01-2027:** send Sanket Shah (Ascendion) the CV and call times on LinkedIn ([[APP-036 S&P Global (via Ascendion) - Quantitative Data Analyst]])
- [ ] Review new openings in [[Openings search]] (searched every 5 hours, each with a tailored CV ready; ask the Career chat to send them)
- [x] **Today (13-11-2026):** Betway's 2-week window ends. If no contact, mark [[APP-003 Betway - Junior Data Scientist]] Rejected
- [x] **By 14-11-2026:** play the Equalture games for [[APP-006 Sigma Labs - Data Tech Graduate Training Programme]] (30 to 40 mins, one attempt)
- [ ] Fix module grades across CVs, and change "five seasons" to three in CV-v2, v3 and v4 (see "Accuracy checks" in [[CV and Interview Prep]])
- [x] Log every application made so far (APP-001 onwards)
- [x] **16-11-2026:** call Olivia Ross with availability for ION's 30-minute screening call ([[APP-001 ION Asset Architecture - Trading Operations Assistant]]). Done 17-11-2026.
- [x] **17-11-2026 (tonight):** numerical pop quiz in [[ION interview prep]], as Olivia suggested
- [x] **18-11-2026 09:15:** Teams briefing with Olivia Ross (15 minutes).
- [x] **19-11-2026 11:00:** ION online interview, Google Meet, about 30 minutes. Phone on silent, test connection and camera first ([[ION interview prep]])
- [ ] Excel gaps from the ION interview: IF, filtering, pivot tables (practice workbooks in `10 Career/Exports/ION/`). Needed for the on-site Excel task
- [ ] Draft a target list of 10 to 15 less saturated employers (see "Suggesting companies")

## Waiting on
- [[APP-037 Ki - Portfolio Analyst]] and [[APP-038 Grayce - Graduate Data Consultant]]: applied 01-01-2027. Grayce's next stage is a technical skills assessment (practise SQL).
- APP-030 to APP-035 (THE TEAM, Moneybox, Quantium, Vortexa, Acrisure, Palladium): applied, reported 01-01-2027. Quantium and Vortexa start September 2027; Palladium screens in February.
- [[APP-028 the7stars - Graduate Analyst]] and [[APP-029 Trading 212 - Graduate Transfer Operations Analyst]]: applied 31-12-2026.
- [[APP-027 WaterAid - Junior Analyst]]: applied 31-12-2026; interviews expected week of 11-01-2027.
- [[APP-010 Zable - Graduate Analyst]]: CCAT done; Zable said on 23-12-2026 the process is slower over the festive period and they'll be back in touch.
- [[APP-020 Castle Trust Bank - Credit Risk Analyst]]: they review applications from January.
- [[APP-009 Investment Data Startup (via GRB) - Junior Data Analyst]]: applied via GRB (date not known), messaged Jake Sparshott 07-09-2026, no reply. Bradley isn't chasing.

## Considered, not applied
- Ascendion (agency) for an unnamed global financial client: Quantitative Data Analyst, about 8-month contract, London hybrid 2 to 3 days, ingesting and cleaning financial time series data (18-12-2026). Fit 6/10. Advert asks for an undergraduate student; pay not stated. Bradley replied by 21-12-2026. 21-12-2026: client is S&P Global; graduates OK; £100 a day via umbrella; start about week 2 of January 2027. Rate concern raised. Log as an application once his CV is submitted.
- British Airways, Data Science Apprentice, Heathrow (Level 6 BSc Data Science degree apprenticeship, £27,611, 3 years, start 01-09-2027, closes 19-11-2026). Fit 5/10: strong on skills, but a second bachelor's, and existing degree holders may not be eligible for apprenticeship funding. Not applied: dropped by Bradley (02-12-2026).
- Betway, Sports Trader (Esports), Gzira, Malta (hybrid, req JR13815). Fit 3/10.
- Graduate Sports Data Scientist, Exeter (aggregator listing, thought to be ATASS Sports). The role turned out not to exist.
- Suggested in the old project but no advert seen (Bradley confirmed 13-11-2026 he hasn't applied to any): Civil Service GSS Fast Stream, Sky, Lloyds, Revolut, Aon Catastrophe Modelling, Zurich, Babcock, Experian, Swiss Re, Hiscox.

## Decisions
- 13-11-2026: kept the vault's APP-001 (ION) and APP-002 (Data School). The old tracker's APP-001 Betway and APP-002 WTW became APP-003 and APP-004, so no ID is reused.
- 13-11-2026: tracker kept as notes in this vault, with an Excel export on request, so it syncs and shows on [[Home]].

## Status log
- 01-01-2027: APP-036 S&P Global: Sanket Shah replied asking for the CV and a time to talk.
- 01-01-2027: logged APP-037 Ki Portfolio Analyst (fit 6/10, tailored CV and two written answers) and APP-038 Grayce Graduate Data Consultant (fit 7/10, tailored CV), both applied 01-01-2027.
- 01-01-2027: logged APP-036 S&P Global (via Ascendion) Quantitative Data Analyst (Bradley sent Sanket Shah the go-ahead on LinkedIn himself, fit 6/10). Scheduled task "Send reply to Sanket" paused so it doesn't send twice.
- 01-01-2027: logged APP-030 THE TEAM Junior Data Analyst (fit 7), APP-031 Moneybox Treasury Associate (6), APP-032 Quantium Graduate Data & AI Analyst (7), APP-033 Vortexa Graduate Energy Market Analyst (7), APP-034 Acrisure Broker Analyst (6) and APP-035 Palladium Group Graduate Analyst (6). Bradley reported them applied on 01-01-2027 (about 01:00); tailored CVs, no cover letters.
- 31-12-2026: logged APP-028 the7stars Graduate Analyst (applied 31-12-2026, fit 7/10, tailored CV and cover letter) and APP-029 Trading 212 Graduate Transfer Operations Analyst (applied 31-12-2026, fit 7/10, tailored CV, no cover letter).
- 31-12-2026: logged APP-027 WaterAid Junior Analyst (applied 31-12-2026, fit 6/10, tailored CV, cover letter and written answer). Interviews expected week of 11-01-2027.
- 31-12-2026: logged from Gmail (Bradley asked): APP-023 Rothesay (received 05-12-2026, role assumed Graduate Quantitative Credit Risk Trader, to confirm), APP-024 Rothesay second application (received 16-12-2026, role to confirm), APP-025 Jumpstart Generalist (applied 21-12-2026, rejected 22-12-2026), APP-026 The Connection at St Martins Database & Insights Officer (rejected 17-11-2026, date applied not known).
- 31-12-2026: checked Bradley's Gmail (Bradley asked). Rejected: APP-001 ION via Datatech (17-12, after interview), APP-011 Carnall Farrar (11-12), APP-013 Aon (09-12), APP-016 Validus (10-12), APP-017 Policy Expert (16-12), APP-018 Sainsbury's (29-12), APP-019 Babyzone (11-12). APP-010 Zable: festive delay (23-12). Also in Gmail but not logged, pending Bradley: Rothesay Graduates applications (05-12 and 16-12, received), Jumpstart rejection (22-12), The Connection at St Martins, Database & Insights Officer rejection (17-11). Palladium application not finished (Employment Hero reminders 21-12 and 22-12).
- 31-12-2026: ideas to find more and better-fitting jobs, strengthen CVs and apply faster written up in [[Job search upgrades]] (nothing switched on yet).
- 21-12-2026: logged APP-022 Marketing Analytics Consultancy (via GRB) Graduate Data Analyst (applied 21-12-2026, fit 6/10, tailored CV with Power BI, no cover letter).
- 21-12-2026: logged APP-021 Pharma Consultancy (via GRB) Graduate Quantitative Research Associate (applied 21-12-2026, fit 7/10, tailored CV, no cover letter).
- 21-12-2026: logged APP-020 Castle Trust Bank Credit Risk Analyst (applied 21-12-2026, fit 7/10, tailored CV and cover letter).
- 07-12-2026: logged APP-019 Babyzone Economics & Research Analyst (applied 07-12-2026, fit 7/10, tailored CV and cover letter).
- 05-12-2026: APP-010 Zable CCAT test completed about 21:40, after the 48-hour window (link still open). Waiting for the result.
- 05-12-2026: logged APP-018 Sainsbury's Metadata & Data Quality Analyst (applied 05-12-2026, fit 4/10, tailored CV and cover letter).
- 05-12-2026: logged APP-017 Policy Expert Pricing Analyst (applied 05-12-2026, fit 7/10, tailored CV and cover letter).
- 05-12-2026: logged APP-016 Validus Risk Management Trading Operations Analyst (applied 04-12-2026, fit 7/10, tailored CV and cover letter).
- 03-12-2026: logged APP-014 dunnhumby Shopper Insights Client Associate (applied 03-12-2026, fit 6/10) and APP-015 TfL Data Analyst ref 4355 (rejected 01-12-2026; date applied not known), both found in Bradley's Gmail.
- 03-12-2026: APP-010 Zable moved to Online test: CCAT invite 03-12-2026, due within 48 hours (by about 09:40 on 05-12-2026). Found by checking Bradley's Gmail.
- 03-12-2026: logged APP-013 Aon Graduate Programme 2027, Actuarial Consulting, Pensions (Regional), applied 03-12-2026, fit 6/10, CV - Graduate Actuarial Consulting Pensions - Aon.
- 03-12-2026: Aon reminder email filed: Actuarial Pensions (Regional) application started, not submitted, closes 07-12-2026. Not logged as an application.
- 03-12-2026: APP-001 ION back to awaiting outcome: Olivia says ION's contact has been off unwell, feedback to follow.
- 02-12-2026: logged APP-012 Longshot Systems, Sports Betting Trading Analyst (applied 02-12-2026, fit 6/10, CV and cover letter). Next: 30-minute intro call if shortlisted.
- 02-12-2026: logged APP-011 Carnall Farrar, Analyst Graduate Programme, Technical Consulting (applied 02-12-2026, fit 7/10, CV and cover letter). Next: numerical test if shortlisted; assessment centre 15 or 16 December 2026.
- 02-12-2026: logged APP-010 Zable, Graduate Analyst (applied 02-12-2026, fit 7/10, CV - Graduate Analyst - Zable). Found by the openings search; advert first published 28-08-2026.
- 02-12-2026: logged APP-009, Junior Data Analyst at an unnamed investment data startup via GRB (fit 8/10). Bradley had already applied; date applied and CV used not known.
- 02-12-2026: APP-001 ION counted as rejected by Bradley (Olivia had no feedback; no formal outcome). APP-007 G MASS dropped (no reply). BA apprenticeship and bet365 dropped, not logged. Internship figures (2-day reduction, 15% cost saving) removed from CVs and the Experience bank: not accurate.
- 02-12-2026: added [[Experience bank]] (all experience in one place), [[Target companies]] and [[Outreach]] (recruiters, people to contact, message templates); openings search instructions expanded.
- 02-12-2026: set up [[Openings search]]: a scheduled search (every 5 hours from 02-12-2026) for startup and smaller-company openings, each with a tailored CV. Claude never applies; Bradley does, then it's logged here.
- 13-11-2026: hub created
- 13-11-2026: logged APP-001 ION Asset Architecture (via Datatech), Trading Operations Assistant, stage Recruiter screening. More applications still to add.
- 13-11-2026: logged APP-002 The Data School, stage Applied. Date applied not known yet.
- 13-11-2026: logged APP-003 Betway (applied 30-10-2026) and APP-004 WTW (applied 01-11-2026). Updated APP-001 ION with screening call, fit 8/10 and CV-v7. Added considered roles.
- 13-11-2026: logged APP-005 GHD and APP-006 Sigma Labs (dates not known). CV-v7 sent to Olivia Ross for APP-001.
- 13-11-2026: all applications so far logged (APP-001 to APP-006). None of the suggested schemes applied to.
- 13-11-2026: APP-001 ION moved to stage Submitted to ION. Olivia Ross sent the application and is waiting on ION's feedback.
- 13-11-2026: APP-006 Sigma Labs moved to stage Online test (Equalture games, invited 10-11-2026, due 14-11-2026).

- 13-11-2026: APP-006 Sigma Labs Equalture games completed. Waiting on results.
- 15-11-2026: APP-006 Sigma Labs: saved the GRB advert email (Graduate Technical Consultant, £30,000, cohort 08-02-2027). Chase to Jamie Bird drafted for 18-11-2026.
- 15-11-2026: logged APP-007 G MASS, Graduate Underwriting Assistant Consultant (applied 15-11-2026, fit 6/10, CV-v8 and cover letter).
- 16-11-2026: APP-001 ION moved to stage ION screening call (30 minutes, to be booked through Olivia Ross).
- 16-11-2026: Bradley confirmed APP-002 Data School, APP-003 Betway, APP-004 WTW and APP-005 GHD all rejected. Status done.
- 16-11-2026: APP-006 Sigma Labs rejected after the Equalture games (cognitive flexibility the weak area). Status done; can reapply from 16-11-2027.
- 23-11-2026: APP-008 Hamilton Barnes pay confirmed by Oliver: £26,000 basic, year 1 OTE £32,000 to £35,000, 5% commission per side.
- 23-11-2026: APP-008 Hamilton Barnes Teams interview done. Oliver to reply by 24-11-2026; likely start early January 2027.
- 24-11-2026: APP-008 Hamilton Barnes rejected by email; details kept on file. Status done.
- 24-11-2026: Olivia Ross rang about APP-001 ION (missed). Bradley calling back 25-11-2026.
- 22-11-2026: logged APP-008 Hamilton Barnes, trainee recruitment consultant (title to confirm), stage Interview (Teams, 23-11-2026 11:00), fit 5/10.
- 19-11-2026: APP-001 ION Round 1 interview done with Drish. Outcome by early next week; next stage on site.
- 18-11-2026: APP-001 ION briefing with Olivia done. Interviewer Drish (Talent Acquisition), 30 minutes; Excel task only at the face-to-face round.
- 17-11-2026: APP-001 ION moved to stage Interview: online interview Thu 19-11-2026 11:00 (Google Meet, about 30 minutes), briefing with Olivia Ross Wed 18-11-2026 09:15.
- 15-11-2026: APP-006 Sigma Labs Equalture results in (problem solving High, learning ability Average). Waiting on Sigma's decision.
---

## Rules for Claude

### Tone
Concise and direct. Plain, efficient answers. Short lists and headings where they help scanning, prose for reasoning. Flag tradeoffs and uncertainty rather than making silent choices. No flattery: honest assessment is more useful than encouragement. No em dashes.

### Assessing a job advert
When Bradley pastes an advert, give:
1. **Fit score out of 10**, with a one-line reason. Don't inflate scores.
2. **Requirements he clearly meets**, each with the evidence from his degree or experience.
3. **Gaps**, stated honestly, each marked as a dealbreaker, something to address in the application, or something to learn (link to [[Skills Roadmap]]).
4. **Realistic graduate target?** Or does it want experience he doesn't have yet.
5. **Two or three tailoring suggestions** for his CV or cover letter.

If a role is a poor fit, say so and explain why.

### Suggesting companies
Prioritise employers that are:
- hiring graduates or early-career staff in data, analytics, finance or technology;
- less saturated than the big household-name schemes, but big enough to have structured graduate progression;
- plausibly relevant to maths and sports science (sports analytics, performance data, betting and trading analytics, insurance, actuarial, consultancies with sport or health clients).

For each: the likely role type, why it could suit him, and how competitive it's likely to be. Flag anything you're not confident in and tell him to check the company's careers page.

**Accuracy:** schemes, deadlines and hiring change often. Search the web for current openings, deadlines and company details before recommending, and cite sources. Never present a role as open unless you've confirmed it.

### Rewriting CVs and cover letters
- Start from [[Experience bank]], the full record of everything Bradley has done. Add anything new he tells you there first.
- Base every change on his real experience. Never invent achievements, skills, qualifications or metrics. If a requirement isn't evidenced, say so rather than writing it in.
- Mirror the advert's key terms where they genuinely match.
- Lead with the most relevant evidence; cut or shorten what doesn't support the role.
- CV: one page for graduate roles unless he says otherwise. Plain, specific wording; quantified outcomes only where he's given the figures.
- Sending CVs to Bradley: also send an upload-ready copy named `Bradley Duke CV.pdf` (cover letters: `Bradley Duke Cover Letter.pdf`), one file per message with the company in the caption, so the employer never sees the role or company in the file name. Copies go in the scratchpad, not the vault (Bradley asked for this on 21-12-2026).
- Cover letter: one page, each paragraph tied to a specific requirement in the advert. No generic phrases ("passionate about", "team player").
- Missing information (for example a project result): ask, don't estimate.
- Show the rewritten version in full, then brief bullets on the main changes and why.
- Flag judgement calls (for example reframing a sports science project as data work) so he can decide.
- Save versions in [[CV and Interview Prep]] with a version name so applications can record which was used. From 02-12-2026, new CVs are named by role and company, `CV - Role - Company` (in `10 Career/CVs/`), not numbered. Older ones keep `CV-v1` to `CV-v8`.

### Tracking applications
- **Only log a role once Bradley confirms he's applied.** Don't log roles he's considering.
- Each application gets a unique ID, `APP-001`, `APP-002`..., continuing from the highest existing number. Never reuse one.
- Create a note in `10 Career/Applications/` named `APP-001 Company - Role`, from `Templates/Application.md`, with these fields: ID, date applied, company, role title, location, advert link, closing date, fit score (from the assessment), stage (default "Applied"), CV version used, cover letter (yes or no), next step, notes.
- Closing date from the advert. If it isn't stated, leave it blank and ask.
- `stage` is one of Applied, Interview, Rejected, Offer, Withdrawn (or a more specific step like "Online test" or "Final interview"). Ask him for the stage when he updates you; never guess.
- Put the date of the next step or follow-up in `deadline` so it shows on [[Home]]. When an application ends (Rejected, Withdrawn, or an offer accepted or declined), set `status: done`.
- Before adding, check for a duplicate company and role and flag it.
- After adding or changing an application, add a dated line to this hub's Status log, and offer an updated Excel export (see Snapshot).
