---
type: area
area: personal
status: active
currency: "£"
locale: en-GB
hourly_wage: 14.96
---
# Finance

> [!info] How this works
> One note per month in this folder (`2026-10 Budget`, `2026-11 Budget`, ...). Log one line per purchase and per payment in, and each month's summary works itself out from the settings below. For a new month, create a note here named `YYYY-MM Budget` and insert the **Finance month** template.
> Needs the **Dataview** community plugin with **Enable JavaScript queries** turned on. The calculations live in `_scripts/finance.js`.
> Amounts are fine here (the vault's GitHub repository is private), but never put account numbers, sort codes, card numbers or logins in the vault.

> [!info] Snapshot (13-11-2026)
> **Pay:** [[Bershka]] (employer ITX UK Limited), £14.96 an hour from September 2026 (payslips; Bradley rounds it to £15), plus £1.50 at weekends. 40 hours a week. Pay period is the calendar month, paid on the 10th of the next month into NatWest.
> **Take-home:** gross has been £2,450 to £3,230 a month (August to October). Net was £2,060 to £2,620 on the old Month 1 tax code; it should be slightly higher from December on the correct code 1257L. Year-to-date 2026-27 gross £9,415.64, tax £1,090.40, NI £435.96.
> **No deductions yet** for student loan or workplace pension (see Tax). Student loan repayments start April 2027: 9% of pay above £2,168 a month (SLC, 17-11-2026).
> **LISA (24-11-2026):** £790, now £50 a week plus £500 each payday.
> **Balances (13-11-2026):** NatWest current £4,270.00. Moneybox LISA £689.46. NatWest credit card £95.90 in credit (limit £3,704.10).
> **Owe:** £2,800 to university accommodation. **Owed to me:** £35 Dart Charge from Bershka; possible £800 tax refund.

## Year overview
```dataviewjs
await dv.view("30 Personal/Finance/_scripts/finance", { view: "year" })
```

## How to log
A purchase, under **Expenses** in the month note. The category must match one below exactly; `from` (optional) is the account it came out of:
```
- 25-10-2026 Supermarket [cat:: Groceries] [amt:: 23.49] [from:: Current account]
```
Money in, under **Income**. Use `Wages` or `Other` (or add your own type); `amt` is the amount that arrived:
```
- 25-10-2026 Employer [income:: Wages] [amt:: 1500.00]
```
- `hours`, `gross` and `deductions` are optional on wages. Leave `amt` out and it's worked out as hours × hourly wage − deductions (set `hourly_wage` at the top).
- **Don't log transfers** between your own accounts. They aren't spending.
- A mistyped line (unknown category, missing amount) shows up under "Check these lines" in that month's summary.

## Settings
Edit these and every month updates. Keep the `[key:: value]` parts as they are; anything after them is a note.

### Accounts and where your wages go
Give an account a `pct` to split your wages between accounts; the percentages must add up to 100. Accounts without a `pct` are just places money is paid from.
- [account:: NatWest current] [pct:: 100]
- [account:: NatWest credit card] reselling stock only from 28-11-2026 (petrol and fast food moved to the Amex). Paid off in full every statement from NatWest current.
- [account:: HSBC] may become the reselling account once buying picks up (15-11-2026)
- [account:: Amex] credit card, arrived 17-11-2026. Limit £2,300. From 28-11-2026: petrol and fast food (everyday spending), no reselling. Paid off in full every statement.
- [account:: Revolut] card used by a friend's checkout bot for reselling drops. Topped up with £1,000 on 19-11-2026 (a transfer, so not logged as spending). The £1,000 came back to NatWest current by 20-11-2026, so it's about empty; top it up again before a bot drop. Keep a spending limit on it.
- [account:: Moneybox LISA] savings only: £50 a week plus £500 every payday go in automatically (transfers, so not logged as spending)

### Categories and monthly budgets
A budget of 0 means no monthly budget yet (or one-off costs).
- [category:: Rent & Bills] [group:: Essentials] [budget:: 150] rent to parents
- [category:: Groceries] [group:: Essentials] [budget:: 20] occasional top-ups only
- [category:: Transport] [group:: Essentials] [budget:: 120] petrol about twice a month, on the credit card
- [category:: Phone & Subscriptions] [group:: Essentials] [budget:: 39] phone
- [category:: Health & Fitness] [group:: Health] [budget:: 50] gym, rising to £50; cancelling and switching
- [category:: Eating Out] [group:: Lifestyle] [budget:: 130] food at work when not meal prepping (about £10 a day) and fast food, mostly on the credit card
- [category:: Going Out] [group:: Lifestyle] [budget:: 50] estimate, adjust
- [category:: Shopping] [group:: Lifestyle] [budget:: 30] barely shops
- [category:: Holiday & Travel] [group:: Goals] [budget:: 0] one-off; see Goals
- [category:: Gifts] [group:: Goals] [budget:: 0] one-off; Christmas in December
- [category:: Debt repayment] [group:: Goals] [budget:: 0] university accommodation instalments
- [category:: Other] [group:: Other] [budget:: 0]

## Recurring
- 10th of each month: wages in from [[Bershka]] for the previous calendar month.
- Weekly: £50 NatWest to Moneybox LISA (transfer, don't log).
- 10th of each month, from 24-11-2026: £500 NatWest to Moneybox LISA (transfer, don't log). The LISA limit is £4,000 a tax year, so at this pace it fills by about early September each year; anything over needs another home.
- Monthly: rent to parents £150 (day not recorded).
- Monthly: phone £39 (day not recorded).
- Monthly: gym, rising to £50 (cancelling; find a new membership).
- Reselling stock is paid from NatWest current for now (sherpa jacket £120, 15-11-2026) and logged in [[Stock]], not here. From 18-11-2026 some reselling stock goes on the Amex.
- Monthly from 13-11-2026: [[House of Resell]] £35. Logged in [[Reselling expenses]], so not logged here too.
- Monthly: credit card spending about £250 (petrol and fast food). Log each purchase with `[from:: NatWest credit card]`; paying the card off is a transfer, don't log it.

## Debts and money owed
- **University accommodation: £2,800 owed.** Plan: pay in instalments on the Amex card (arrived 17-11-2026, limit £2,300, so it can't take the full £2,800 in one go). Things to weigh before deciding: interest if the Amex isn't cleared in full each month, and how much of the limit it uses (high use can lower a credit score). The NatWest balance could cover it outright. Not financial advice: check the terms of the Amex and the accommodation's payment options.
- **Owed to me: £35** Dart Charge from Bershka (Bluewater trip). Claim it through the Inet app (Bradley heard this 17-11-2026). Chase if not in the next payslip.
- **Tax refund: done.** £642.40 refunded on the 10-12-2026 payslip; year-to-date tax is now correct.

## Tax
Imported 13-11-2026 from Bradley's tax refund chat. Sensitive details (NI number, bank details, HMRC login) stay on payslips and in the HMRC app, not here.
- **Tax year 2026-27.** Only employment: ITX UK Limited (Bershka), started 20-07-2026. No other taxable income since 06-04-2026.
- **Why overpaid:** HMRC put Bradley on 1255L Month 1 (non-cumulative) from 11-08-2026, so the allowance for April to July was never used. The September, October and November payslips were taxed on it.
- **Fixed:** estimated 2026-27 income updated to £21,000 on 11-11-2026. HMRC changed the code to **1257L cumulative from 11-11-2026**, the correct code.
- **Refund:** about £884.60 overpaid to 10-11-2026 (£1,090.40 paid against about £205.80 due). Expected on the December payslip as a negative tax line of roughly £500, so December take-home is about £885 higher than under the old code. Exact figure depends on November pay, including holiday 23-11-2026 to 27-11-2026.
- **If payroll doesn't refund it:** contact ITX payroll to apply the 11-11-2026 code notice. Failing that, HMRC reconciles after 05-04-2027 and sends a P800. HMRC: 0300 200 3300 or Help in the HMRC app.
- **National Insurance:** category A, correct on every payslip.
- **Student loan:** repayments start April 2027, taken by Bershka through payroll ([[2026-11-17 Student Loans Company - Repaying your student loan]]). From 06-04-2027 the threshold is £26,025 a year (£2,168 a month), and he repays 9% of pay above it, worked out each payslip. On a £2,600 gross month that's about £39; on £3,000 about £75. Interest is RPI-based; anything left 40 years after repayments start is written off. The email doesn't say which plan.
- **Pay history:** £13.50 an hour (July), £14.85 (August), £14.96 (September on).

| Pay date | Period | Code | Gross | Tax | NI | Net |
| --- | --- | --- | --- | --- | --- | --- |
| 10-08-2026 | July | 1257L | £822.00 | £0.00 | £0.00 | £822.00 |
| 10-09-2026 | August | 1255L M1 | £3,231.51 | £436.80 | £174.68 | £2,620.03 |
| 10-10-2026 | September | 1255L M1 | £2,454.69 | £281.60 | £112.53 | £2,060.56 |
| 10-11-2026 | October | 1255L M1 | £2,907.44 | £372.00 | £148.75 | £2,386.69 |
| 10-12-2026 | November | 1257L | £2,259.01 | −£642.40 (refund) | £96.88 | £2,804.53 |

### Tax to-do
- [x] Check the December payslip (about 10-12-2026): code 1257L with no M1 or X, and the refund shown. Done 10-12-2026: 1257L, refund £642.40, year-to-date tax now £448.00, which matches what's due on £11,674.65
- [x] If no refund on the December payslip, contact ITX payroll. Not needed: refunded 10-12-2026
- [x] Check the HMRC account shows estimated income of £21,000 (confirmed 17-11-2026)
- [ ] Check whether untaxed savings interest is over £1,000 a year (if so, about £3.60 tax may be due)
- [ ] Student loan: repayments start April 2027, confirmed by SLC on 17-11-2026 ([[2026-11-17 Student Loans Company - Repaying your student loan]]). Still to check in the SLC account: which plan, the balance, and that the email on the account is personal, not a university one
- [ ] From the April 2027 payslip, check a student loan deduction appears. Before then, none should be taken; if one is, ask SLC for a refund
- [ ] Ask Bershka whether workplace pension auto-enrolment applies (none deducted so far)
- [ ] Keep all 2026-27 payslips, and check the P60 when it arrives (after 05-04-2027)
- [ ] Optional: delete the 13-11-2026 "Check HMRC app" calendar event

## Credit cards
Rule: pay each statement balance **in full** by the due date, so no interest. Best set up a direct debit for the full statement balance on both cards.

### NatWest credit card (limit £3,800, updated 01-12-2026)
- Last statement balance £3,355.34, pay IN FULL by 01-01-2027 (minimum £33.56). Direct debit set to the full statement balance, so it comes out of NatWest current on 01-01: the money must be there that day (checked 09-12-2026).
- Reselling charges: 24-11-2026 PS5 Pro 2TB £750.49 (PS Direct); 24-11-2026 PS5 Pro 2TB £789.99 (PS Direct, 19:31); 26-11-2026 PS5 Pro 2TB £789.99 (PS Direct, cancelled, refunded to the card 01-12-2026); 27-11-2026 PS5 Slim £519.99 (PS Direct, sold); 28-11-2026 PS5 standard £519.99 (PS Direct). Total £2,850.46 (plus the 27-11 standard PS5 £519.99 if that was on this card too).
- Plus everyday petrol and fast food.
- 26-11-2026: card no longer shows in the NatWest app. NatWest had asked whether recent payments were fraudulent (Bradley said no, they were his reselling buys), then sent a notification about the card. To do: contact NatWest through the app chat or the number on the back of the card, and ask whether the card is blocked, replaced or closed, whether both PS5 payments went through, the balance, and the payment due date.
- 26-11-2026: NatWest said they'll remove the blocks and reinstate the card (same card, so saved details should still work). Still to check: the card is back in the app, both PS5 payments went through, the balance and the payment due date.

### Amex (limit £2,300)
- Statement 08-11 to 07-12-2026: balance due £2,206.80, pay IN FULL by 01-01-2027 (minimum £44.14; paying only the minimum means interest). Direct debit for full balance: ?
- Reselling charges: 18-11-2026 Red Bull calendars £150.00 (refunded 25-11-2026); 24-11-2026 Switch 2 Zelda £461.98 (GAME); 25-11-2026 GTA VI controller £74.99 (Smyths).
- Smyths Beckton order UK304590537 (£149.98) cancelled 24-11-2026: no charge on the Amex statement (checked 26-11-2026).
- Red Bull refunds (£50 + £100) showed on the Amex 25-11-2026. Current statement: £686.97 spent, £536.97 owed after refunds (Switch £461.98, controller £74.99).

### Credit card to-do
- [x] Find the statement and payment due dates for both cards (NatWest app, Amex app) and fill them in above (both due 01-01-2027, checked 09-12-2026)
- [ ] Set up a direct debit for the full statement balance on both cards
- [ ] Pay both in full each month; sell or return the stock on them before the due date

## Goals
Proposed by Claude on 13-11-2026 from the figures above. Change or delete any of them.
- [ ] **Clear the £2,800 accommodation debt by 28-02-2027.** About £935 a month for three months fits within take-home after costs.
- [ ] **Keep a £2,000 emergency fund** in NatWest that isn't touched for spending, debt or stock. About 2 to 3 months of essential costs.
- [ ] **Christmas gifts: £150** in December. Placeholder, set your own figure.
- [ ] **February holiday: £600 set aside by 31-01-2027.** Placeholder until the trip is priced.
- [ ] **Reselling float: £300** kept separate for stock, so buying doesn't eat into living money. Profit goes back in until the float grows.
- [ ] **House deposit in about 5 years (around 2031).** Bradley's aim, 24-11-2026. Current pace is about £717 a month (£50 a week plus £500 a payday), about 31% of £2,300 take-home.
- [ ] **LISA: fill the £4,000 allowance each tax year** (6 April to 5 April) for the full £1,000 bonus. Paying in £50 a week plus £500 a payday (about £8,600 a year) is more than the limit, so from April 2027 the extra needs to go to an ordinary ISA or savings instead. Balance £790 on 24-11-2026. Moneybox projects about £31,000 after 5 years. LISA money is for a first home (up to £450,000, at least 12 months after opening) or age 60; withdrawing for anything else costs a 25% charge.
- [ ] **New gym membership at or under £30 a month.**
## Savings balances
One line per balance check, for the spending dashboard's savings page. Take the figure from the Moneybox app now and then (after a payday is ideal). Balances only, never account numbers.
- 13-11-2026 [saving:: Moneybox LISA] [balance:: 689.46]
- 24-11-2026 [saving:: Moneybox LISA] [balance:: 790.00]

## Status log
- 09-12-2026: NatWest credit card statement £3,355.34 due 01-01-2027 by full-balance direct debit. With the Amex (£2,206.80) that's £5,562.14 due on 01-01-2027. Nothing due before then. Plan: keep December pay in NatWest, return or sell stock by about 20-12 so refunds and sales cover it.
- 08-12-2026: Amex statement closed 07-12-2026: £2,206.80 due by 01-01-2027 (pay in full), only £193 credit left. GAME Switch refund (up to £461.98) will come back onto it.
- 03-12-2026: three Argos PS5s went on the Amex (£519.99 delivery + £1,079.98 click and collect = £1,599.97), so the Amex is about £2,207 of roughly £2,400 before the GAME Switch refund (about £450). Breaks the NatWest-credit-card-only rule for reselling. Amex statement closes 07-12-2026: pay in full when due.
- 01-12-2026: NatWest credit card balance £2,785.35 (limit £3,800, so £1,014.65 available), plus two M&S £90 holds pending. Amex balance £606.83 (£1,793 available, so the limit looks like about £2,400), current statement closes 07-12-2026 (£756.83 of transactions this period).
- 01-12-2026: NatWest credit card shows both PS5 Slims (£519.99 x2) and the PS5 #4 refund (-£789.99) already credited. Two M&S £90 payments pending on this card (one cancelled order refunding). Reselling balance on the card about £2,580.46 before the second Slim is sold or returned.
- 28-11-2026 (Bradley): rule from now: reselling stock goes only on the NatWest credit card (limit £3,704.10 on file, Bradley says about £3.8k). When the limit's used up, no more buying until sales pay it down. Pay the statement balance in full every month.
- 28-11-2026 (Bradley): LISA stays at £50 a week + £500 a payday until 05-04-2027 (about £3,740 this tax year, under the £4,000 limit). From 06-04-2027, cut to about £333 a month so the year lands on £4,000.
- 28-11-2026 (Bradley): plan to pay £1,500 off the accommodation debt once December pay and reselling money are in, after both credit cards are cleared.
- 13-11-2026: Finance set up, blank
- 13-11-2026: filled in with Bradley: pay, accounts, balances, budgets, recurring payments, debts and proposed goals.
- 13-11-2026: tax refund details imported (about £884.60 due back on the December payslip). Hourly rate corrected to £14.96 from payslips.
- 17-11-2026: Student Loans Company email: repayments start April 2027. HMRC estimated income of £21,000 confirmed. Dart Charge to be claimed in the Inet app. Bradley will log expenses as they happen from now on.
- 24-11-2026: LISA now £50 a week plus £500 each payday; balance £790. Over the £4,000 yearly limit from April 2027.
- 24-11-2026: goal added, house deposit in about 5 years.
- 25-11-2026: Savings balances log added for the Power BI [[Spending Dashboard]]. Export: `python "30 Personal/Finance/_scripts/export_spending.py"`.
- 26-11-2026: NatWest credit card missing from the app after a fraud check; contacting NatWest.
- 26-11-2026: NatWest removing the blocks and reinstating the credit card.
- 10-12-2026: November payslip: gross £2,259.01, tax refund £642.40, NI £96.88, net £2,804.53. Tax now correct. Gross about £278 below the estimate: see [[Bershka]].
