---
type: reference
area: career
---
# Experience bank

> [!info] What this is
> **Everything Bradley has done, in one place.** Every CV, cover letter, application answer and interview prep starts here. Built on 02-12-2026 from CV-v1 to CV-v8, the project notes, [[About me]], [[Skills Roadmap]] and what Bradley said in interviews.
> **Rules:** only real experience goes here. Anything marked **Check** needs confirming before it goes on a CV. When Bradley tells Claude something new (a project, a result, a course), add it here the same day with the date.
> **Missing something?** See "Still to add" at the bottom.

**Contents:** [[#Profile and links]] · [[#Education]] · [[#University projects]] · [[#Personal projects]] · [[#Work experience]] · [[#Other experience]] · [[#Skills and tools]] · [[#Stories for interviews]] · [[#Careful with]] · [[#Still to add]]

---

## Profile and links
- Bradley Duke. London (Rainham), willing to relocate. Graduated July 2026.
- Email and phone: on the CVs. LinkedIn: linkedin.com/in/bradley-duke26
- Portfolio website: [bradleyduke48-creator.github.io](https://bradleyduke48-creator.github.io/): both Tableau dashboards, then 8 university projects (Beating the Bookies, Post-Match Report, Commercial Business Analysis, Jigsaw24, Energy Consumption, NatWest vs the FTSE, Clinical Trial, Design of Experiments). Checked 02-12-2026.
- Tableau Public: public.tableau.com/app/profile/bradley.duke
- Target: graduate role on a data, finance or technology route. Data analyst first; also trading operations, sports and betting analytics, BI, insights, junior data science, insurance.

---

## Education

### Nottingham Trent University, 2023 to 2026
**BSc Mathematics and Sports Science, High 2:1.**

| Module | Result | Source |
| --- | --- | --- |
| Performance Analysis | First | CV-v7 (matches transcript) |
| Applied Statistics | First | CV-v7 |
| Statistical Modelling | First | CV-v7 |
| Applied Sport and Exercise Physiology | First | CV-v7 |
| Probability and Statistical Inference | 2:1 | CV-v7 |
| Mathematical Enterprise | 2:1 (one individual mark was 93%) | Accuracy checks |
| Project and Professional Skills (Dissertation) | 2:1 | CV-v7 |
| Differential Equations and Modelling | 2:2 overall (one exam was 75%) | Accuracy checks |
| Medical Statistics | **Check:** not on the transcript, so don't list it as a module | Accuracy checks |

### The Campion School, 2016 to 2023
- A levels: Mathematics (B), Biology (B), Physical Education (B). 120 UCAS points.
- 11 GCSEs at grades 6 to 8, including Grade 8 in Mathematics.

---

## University projects

### Dissertation: Beating the Bookies (2025 to 2026)
*A neural network approach to football prediction.* Tools: Statistica, Python.
- Built a multi-layer perceptron (MLP) classifier giving win, draw and loss probabilities for Premier League matches.
- Data: **three seasons** of Premier League match data, **52 statistics per match** (attacking stats like shots and shots on target, possession, defensive and play stats).
- Ran **six experimental configurations, 50 runs each**. Best-run mean **AUC 0.9844** on a three-outcome problem.
- Derived the backpropagation algorithm and perceptron convergence theorem from first principles.
- Compared the model's probabilities with bookmaker odds (Bet365 and others).
- **Live test:** placed real bets on its predictions over **two live matchweeks**. Result about **£85 profit** at £10 a game (Bradley, ION interview, 19-11-2026).
- **Data problem solved:** the dataset was corrupted while being compiled (statistics overlapping, some missing). Spotted when checking the data before modelling. FBref had just lost its Opta data, so the dataset was rebuilt from several sources.
- **Settled 02-12-2026:** the data story is the corruption and rebuild above. Don't use the older CV line "found and documented a previously unreported data quality issue".
- **Check:** whether the 52 statistics were pre-match or from the match itself (it matters for how "predictive" the model is).

### Jigsaw24 work-like experience (2024 to 2026)
Tool: R.
- Analysed commercially sensitive business data from a real industry partner, under a confidentiality agreement.
- Regression modelling in R to answer the partner's business questions.
- Structured report plus a one-minute video reflection.

### Energy consumption modelling (2024 to 2026)
Tool: R.
- Modelled industrial energy consumption with multiple linear regression, LASSO, ridge, PCR and PLS.
- Chose the best model by validation-set MSE.
- Turned results into plain-language operational recommendations for a non-specialist client, within a page limit.

### NatWest vs the FTSE (time series, 2025 to 2026)
*Website title: "NatWest vs the FTSE".* Tools: Excel, R (and Minitab per older CVs). One project, confirmed 02-12-2026.
- Built test data in Excel with functions such as RAND and SIN; used charts to check shape and trend; wrote five rules for spotting patterns in time series.
- Collected around 60 NatWest and FTSE prices at 30-second, daily and monthly scales, leaving out non-trading days so they wouldn't distort results.
- Analysed NatWest's trends and volatility to assess it as a pension investment.
- ARIMA modelling with model selection rules from ACF and PACF diagnostics; cross-correlation with external variables; formal technical report.

### Performance Analysis post-match report (Performance Analysis, First)
Tools: Dartfish, Excel.
- Tagged over 1,000 events from a full football match in Dartfish.
- Corrected the pitch-zone data after the teams swapped ends at half-time.
- Built a one-page dashboard of team and player performance with pivot tables and Excel charts.

### Commercial Business Analysis: business simulation (2024)
*Website title: "Commercial Business Analysis".* Tools: R, Excel.
Tools: RStudio, Excel.
- Data Analyst in a group business simulation; multivariate analysis of public databases to find market opportunities.
- Designed a survey with 150+ responses; hypothesis testing and error bounds found three significant consumer behaviour trends.
- Structured reports, Excel visualisations, group video pitch and A1 poster.

### Design of Experiments
Tools: R (Minitab per older CVs).
- ANOVA, factorial design, GLMs and logistic regression on real experimental data, with every model's assumptions checked.
- Explained the results for a non-specialist audience.

### Clinical Trial (2025)
*Website heading: "Medical statistics".* Tool: Minitab. On CVs, call it the clinical trial project rather than listing "Medical Statistics" as a module (it isn't on the transcript).
- Planned and evaluated a clinical trial for a family of experimental drugs: Kaplan-Meier plots, log-rank test, randomisation, ethics.
- Two-page referenced essay on a specialist medical statistics topic.

---

## Personal projects

### Money Buys Points (Tableau Public, 2026)
*Can money buy points? Yes, a season late.* See [[Money Buys Points]].
- 100 club-seasons (20 clubs x 5 seasons, 2018-19 to 2022-23). Spend from Transfermarkt (EUR), points from league tables, collected by hand.
- Checked v1 row by row: found 6 wrong and 13 doubtful figures and a skewed sample, so rebuilt from scratch and reconciled the big six to Transfermarkt totals.
- Findings: same-season spend explains about 5% of points (r = 0.23); top spender won 0 of 5 titles; about +6 points per EUR 100m the following season after controlling for this season's points (p = 0.001).
- Tableau: calculated fields, FIXED LODs, WINDOW_CORR, sets, highlight actions, KPI tiles, scatter, heatmap, bump chart.
- **Careful:** the Python statistics were done with Claude's help. Explain the findings in plain English and be ready to explain each test, or leave the stats out.

### What Gets International Graduates Hired (Tableau Public, 2026)
See [[What Gets International Graduates Hired]].
- 300,000 synthetic records. Three factors (advanced degree, strong language, an "edge") took employment from 4% to 100%; subject and home country made no difference.
- **Careful:** the data is synthetic. Say so.

### Portfolio website (2026)
- [bradleyduke48-creator.github.io](https://bradleyduke48-creator.github.io/): both dashboards and 8 university projects, redesigned 16-11-2026.

### AI-run personal operations system (Claude Code, Nov 2026 to now)
Added 21-12-2026 (Bradley: "i use claude to set up this vault... the obsidian stuff, the reselling dashboard and basically anything ive done"). Bradley directed it and Claude Code (an AI coding agent) built it.
- Set up an Obsidian "second brain" vault, synced through a private GitHub repository to laptop and iPhone (started 13-11-2026; 480+ commits by 21-12-2026).
- Separate Claude Code chats for each area (career, learning, reselling, money, personal, world affairs) working from shared rules and note formats.
- Scheduled AI tasks: a daily plan written at 8am from the vault's own dates, and a phone push notification with the top three tasks; a recurring job openings search using the Reed and Adzuna APIs and startup job boards, scoring each role for fit.
- Reselling: stock, costs, sales and return windows tracked in the vault; Python export scripts feed a Power BI reselling dashboard. Same for a personal spending dashboard.
- Job hunt: applications tracked with IDs and statuses, Excel export by Python script; tailored CVs and cover letters built as PDFs from an experience bank.
- **Careful:** say plainly that Claude Code wrote the code and you designed, directed and checked it. Be ready to explain how a scheduled task or an export script works in plain words.

---

## Work experience

### Sales Assistant, Bershka Lakeside (20-07-2026 to now)
- Full time, about 40 hours a week on a changing rota: weekends, late finishes up to 22:00, split shifts.
- Customer-facing sales in a busy store.
- Helped at another store (Bluewater) when needed.
- **Trains new starters** (Bradley, 02-12-2026).
- **Stock replenishment ("picking 25s"):** picks the items the stock app lists from the stockroom into crates, ready to be hung, priced and put on the shop floor.
- **Does a bit of everything** across the shop floor, stockroom and tills.
- **Till discrepancies at close:** when the till totals don't match at closing, he flags it to a manager to resolve.
- **Unhappy customers:** deals with angry customers regularly and escalates to a manager when needed.
- **Asked whether he'd like to become Visual Commercial Manager;** he said no because it isn't the direction he wants (Bradley, 02-12-2026). If asked why in an interview: he's focused on a career in data and analysis, not retail management.

### Finance Intern, USP College Finance Office (June to August 2023)
- Reconciled **200+ accounts payable and receivable transactions a week** in line with internal controls and audit standards; found and fixed discrepancies or escalated them to his line manager.
- Supported month-end close (journal entries, balance sheet reconciliations, accruals).
- Checked general ledger data in Excel with pivot tables and VLOOKUP to find discrepancies; recommended process improvements.
- Budget variance analyses, cash flow forecasts and management reporting packs.
- **Removed 02-12-2026:** the "2-day reduction in reporting turnaround" and "15% cost reduction" on older CVs aren't accurate (Bradley). Never use them. Confirmed accurate (Bradley, 02-12-2026): 200+ a week, recommending process improvements, and the budget variance, forecast and reporting-pack work.

---

## Other experience
- **Reselling** (about 2021 to 2023; restarted November 2026 with House of Resell): buys limited items, checks sold prices, decides what to buy and at what price, lists on eBay and Vinted, tracks stock, margins and return windows. See [[Reselling]]. Good for sales, negotiation, decisions with money on the line.
- **Football:** captain of a local football team. West Ham supporter.
- **Basketball:** NBA fan, plays recreationally.
- **Cricket:** youth cricket coach.
- **Driving licence:** yes (Bradley, 02-12-2026).
- **Availability:** can start immediately (Bradley, 02-12-2026).

---

## Skills and tools
Levels set with Bradley on 13-11-2026 ([[Skills Roadmap]]).

| Skill | Level | Evidence |
| --- | --- | --- |
| SQL course | complete (02-12-2026) | W3Schools SQL tutorial |
| CS50 | in progress | Harvard CS50 (**Check:** which course; list it once finished) |
| Excel | strong for reconciliation and analysis | Internship, match dashboard, share price project. **Gaps found at ION (19-11-2026):** IF, filtering, explaining pivot tables. Practice workbooks in `10 Career/Exports/ION/` |
| Python (pandas, NumPy, scikit-learn, Matplotlib) | strong | Degree, dissertation |
| R / RStudio | strong | Jigsaw24, energy, time series, DoE |
| SQL | basics | W3Schools SQL course completed 02-12-2026 (Bradley); no project using it yet |
| Tableau | working | Two published dashboards, self-taught |
| Statistica, Minitab, MATLAB, LaTeX, Dartfish | used at university | Projects above |
| Statistics | strong | Regression (incl. LASSO, ridge, PCR, PLS), GLM, ANOVA, ARIMA, survival analysis, hypothesis testing, neural networks |
| Probability and odds | strong | Dissertation; ION quick-fire questions |
| Communication | strong | Client reports, presentations, plain-English findings |

---

## Stories for interviews
| Theme | Best story |
| --- | --- |
| Attention to detail / spotting errors | Dissertation data rebuild; half-time pitch-zone fix; Money Buys Points rebuild; internship discrepancies |
| Problem solving under pressure | Dissertation dataset corrupted, FBref lost Opta data, rebuilt from several sources |
| Numbers and probability | Dissertation odds comparison and live bets |
| Trends in data | Share price rules; business simulation trends; Money Buys Points |
| Initiative | Two self-taught dashboards; portfolio website; reselling |
| Working with clients | Jigsaw24; energy project |
| Teamwork and leadership | Football captain; cricket coaching; business simulation |
| Leadership and trust at work | Bershka: trains new starters; asked to consider Visual Commercial Manager |
| Resilience | The 2026 job hunt: final rounds, rejections, kept improving |
| Shifts and flexibility | Bershka rota |

---

## Careful with
- **Grades:** use the table above. Older CVs (v1 to v6) overstate Mathematical Enterprise and Differential Equations, and list Medical Statistics.
- **Made-up figures:** never use the internship's 2-day reduction or 15% saving.
- **Seasons:** the dissertation used three seasons, not five (CV-v2 to v4 are wrong).
- **SQL:** on CVs write "SQL (W3Schools SQL course completed)", not "basics" (Bradley, 02-12-2026). Don't claim more than the course: no commercial or project SQL yet.
- **Power BI dashboards:** on CVs and letters, say they track his finances (income, spending against budget, savings) and that Python scripts pull the records from his personal vault. Don't mention reselling, sales or stock (Bradley, 31-12-2026).
- **Money Buys Points stats** were done with Claude's help.
- **Graduates dashboard** uses synthetic data.

---

## Still to add (Bradley)
Tell the Career chat and it'll be added here:
- [x] Website projects checked (02-12-2026): all 8 university projects and both dashboards are in this bank
- [x] Bershka examples (02-12-2026): training new starters, replenishment, till discrepancies, customers, Visual Commercial Manager offer
- [x] Bershka details (02-12-2026): picking 25s explained; Visual Commercial Manager offer declined
- [x] Finance internship (02-12-2026): 200+ a week, process improvements, budget and forecast work are accurate
- [x] Dissertation data story (02-12-2026): corrupted dataset rebuilt after FBref lost Opta data
- [ ] Dissertation: were the 52 statistics from before each match or from the match itself?
- [ ] Anything else: volunteering, societies, part-time jobs, awards, courses, languages, driving licence, other sports
