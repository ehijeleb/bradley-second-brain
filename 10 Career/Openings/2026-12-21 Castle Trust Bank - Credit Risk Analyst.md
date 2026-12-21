---
type: reference
area: career
company: Castle Trust Bank
role: Credit Risk Analyst
location: City of London (near Bank and Liverpool Street), hybrid, 3 days in the office
advert: https://apply.workable.com/castle-trust/j/35A003314C/
closing_date:
deadline:
fit_score: 7
cv_version: CV - Credit Risk Analyst - Castle Trust Bank
opening_status: applied
company_size: just over 200 staff
found: 2026-12-21
---
# Castle Trust Bank - Credit Risk Analyst

## The company
Specialist UK bank, founded 2012 and licensed as a bank in 2020: savings accounts, specialist property finance (buy-to-let, bridging) and point-of-sale retail finance through Omni Capital Retail Finance. Just over 200 staff in Basingstoke and the City; the Risk team is at the London head office. Acquired by Sixth Street and Bayview affiliates on 31-07-2026. ([Workable board](https://apply.workable.com/castle-trust/), [careers page](https://www.castletrust.co.uk/careers/))

## Why it fits (7/10)
The advert is written for "a numerically minded graduate or early-career analyst". Essentials are a 2:1 in a quantitative subject, statistics or data analysis shown through "a relevant module, project or dissertation", "some practical exposure to Python, SQL, R or another analytical language", good Excel for "organising, reconciling, manipulating and analysing data", and a structured approach to testing with clear evidence. That matches your degree, the dissertation, R and Python, and the internship reconciliations closely. Held back from 8 because credit risk, IFRS 9 and Databricks are new to you, and the application asks about Power BI and retail finance credit risk, neither of which you have yet.

## Requirements you meet
- **2:1 in maths, statistics or similar:** BSc Mathematics and Sports Science, High 2:1, Firsts in Applied Statistics and Statistical Modelling.
- **Academic data analysis through a module, project or dissertation:** dissertation neural network (six configurations x 50 runs, AUC 0.98), energy model selection, ARIMA time series.
- **Analysing data and turning it into conclusions:** Jigsaw24 report, energy project recommendations for a non-specialist client.
- **Some Python, SQL or R:** Python and R strong; SQL course completed.
- **Excel for reconciling and manipulating data:** 200+ transactions a week reconciled in the internship, ledger checks with pivot tables and VLOOKUP.
- **Structured testing with evidence of method:** dissertation configurations; model assumptions checked in Design of Experiments.
- **Investigating results rather than accepting them:** dissertation dataset found corrupted and rebuilt; Money Buys Points rebuilt after finding 6 wrong figures.
- **Desirable, repeatable reports or dashboards:** two Tableau dashboards; internship management reporting packs.

## Gaps
- **Credit risk principles and IFRS 9:** address. Read up on expected credit loss (PD, LGD, EAD), the three IFRS 9 stages and what model monitoring looks for before writing the application answer. Don't claim experience.
- **Retail finance point-of-sale credit risk (application question):** address. Look at Omni Capital Retail Finance's site first; frame the answer around what drives default risk in short-term consumer loans and how you'd monitor it.
- **Power BI (application question):** address honestly: you use Tableau (two published dashboards); Power BI not used yet. Worth starting Microsoft's free Power BI learning path ([[Skills Roadmap]]).
- **Databricks, SQL in practice:** learn. SQL is at course level only.
- **Banking experience:** desirable only.

## Realistic graduate target?
Yes. The advert names graduates directly and the essentials are all academic. Pay is up to £37,000 (stated in the application form). Note: "applications will not be reviewed until January after the festive period", so there's time to write good answers, but apply before early January.

## How to apply
**Applied 21-12-2026:** see [[APP-020 Castle Trust Bank - Credit Risk Analyst]].

Workable form ([apply page](https://apply.workable.com/castle-trust/j/35A003314C/apply/)): CV (required), cover letter optional,
(cover letter drafted 21-12-2026: [[Cover letter - Credit Risk Analyst - Castle Trust Bank]], PDF beside the CV) and these required questions:
1. Salary expectations (max £37,000) and annual salary expectations in GBP.
2. Right to work in the UK; no sponsorship.
3. Commutable to London at least 3 days a week? (Yes, from Rainham.)
4. Notice period / availability (Bershka notice period: check your contract).
5. Your understanding of credit risk in retail finance point of sale, with any experience, concepts or examples.
6. Which qualities make you a strong candidate? Examples.
7. Your experience with Python and/or SQL (or similar) in data analysis or reporting.
8. Your experience and understanding of Power BI for reporting.

### Draft answers (edit before using)
**5. Credit risk in retail finance point of sale (redrafted 21-12-2026 in plainer words, using the credit risk video Bradley watched):**
> I haven't worked in credit risk yet, but I've been reading up on it and it connects closely to my statistics degree. Point-of-sale finance lets a customer spread the cost of a purchase, with the lending decision made quickly at checkout. The two numbers that matter most are the probability of default (PD), how likely the customer is to stop paying, and the loss given default (LGD), how much is lost if they do. With a secured loan the lender can recover part of the money from the security, but point-of-sale loans are usually unsecured, so LGD is high and the decision depends on judging PD well up front, using credit file data and affordability checks. After lending, the job is to keep checking the loans: how many fall into arrears, whether newer batches perform worse than older ones, and whether the scoring model still separates good and bad borrowers. I also understand that banks look at risk across the whole portfolio rather than loan by loan, because defaults are correlated: in a downturn many customers struggle at once. My closest experience is building and testing probability models. For my dissertation I built a model that gave outcome probabilities, judged it by AUC and compared it with bookmaker odds, a similar idea to checking a credit scorecard against real outcomes, and I've used logistic regression, the standard method behind scorecards.

**Learning notes from the video (21-12-2026):**
- Pillar 1: risk-weighted assets = exposure x risk weight, summed over every loan; the IRB risk weight uses PD, LGD and maturity. Simple and comparable between banks.
- Pillar 2: model the loss distribution of the whole portfolio (with correlations between borrowers, and between borrower and security, plus simulation) and take the 99.9% worst case: economic capital. More accurate, harder, less comparable.
- **Two slips in the video, don't repeat them:** a £100m loan secured on an £80m building has LGD about 20% (0.2), not 0.8; 80% is the recovery rate. And the worst-case tail at 99.9% is 0.1% (0.001), not 0.01.

**6. Qualities:**
> I don't accept a result until I've checked it. For my dissertation I was about to train a neural network on three seasons of Premier League data when I found the dataset had been corrupted while it was compiled, with statistics overlapping and some missing. I rebuilt it from several sources before modelling, then tested six model configurations with 50 runs each so the comparison was fair. In a finance internship I reconciled 200+ payable and receivable transactions a week, chasing or escalating every discrepancy. I also write results up clearly for non-specialists, as I did for an industry client on my energy modelling project.

**7. Python and SQL:**
> I use Python (pandas, NumPy, scikit-learn, Matplotlib) and R for analysis. In Python I built and evaluated a multi-layer perceptron for my dissertation, comparing configurations by AUC and comparing its probabilities with bookmaker odds. In R I fitted and compared regression models (LASSO, ridge, PCR, PLS) by validation error, fitted ARIMA models and ran regression for an industry partner, Jigsaw24. I've completed the W3Schools SQL course but haven't used SQL in a project yet, and I'd expect to build that up quickly working in Databricks.

**8. Power BI:**
> I haven't used Power BI yet. My reporting experience is in Tableau, where I've published two dashboards using calculated fields, LOD expressions, highlight actions and KPI tiles, and in Excel, where I built management reporting packs and a one-page match dashboard with pivot tables. The ideas carry over directly, and I'm happy to learn Power BI before starting.

Questions 5 and the salary answer need your own research and judgement; don't send 5 without reading up first.

## Judgement calls and unverified
- Larger than a startup but within the 10 to 250 range; a bank rather than sport or data, kept because the role is a strong graduate statistics match.
- Found through the Adzuna API, verified on Castle Trust's own Workable board (published 18-12-2026, live 21-12-2026). No closing date.
- Salary taken from the form's question, not the advert.

## Sources
- [Castle Trust Bank: Credit Risk Analyst (Workable)](https://apply.workable.com/castle-trust/j/35A003314C/) (read 21-12-2026)
- [Adzuna listing](https://www.adzuna.co.uk/jobs/details/6009884903) (read 21-12-2026)
- [Castle Trust careers page](https://www.castletrust.co.uk/careers/) (read 21-12-2026)

Back to [[Openings search]]
