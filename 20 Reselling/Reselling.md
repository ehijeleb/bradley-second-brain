---
type: area
area: reselling
status: active
---
# Reselling

> [!info] Snapshot
> **What:** buying items and reselling them for profit. Tracks stock, sales, fees, expenses and profit.
> **Where things live:** every item in [[Stock]] (one line each, updated when it sells). Costs that aren't items (postage bags, listing upgrades, travel to pick up) in [[Reselling expenses]]. The tables below work themselves out.
> **Platforms:** sells across several; resold shoes from about 2021 to 2023. Restarting November 2026.
> **Community:** [[House of Resell]] (Discord), joined 13-11-2026.
> Needs the **Dataview** plugin with **Enable JavaScript queries** turned on.

## Profit by month
```dataviewjs
dv.view("20 Reselling/_scripts/reselling", { view: "summary" })
```

## In stock
```dataviewjs
dv.view("20 Reselling/_scripts/reselling", { view: "stock" })
```

## How to log
**Bought something**, add a line in [[Stock]]:
```
- Nike Air Max 90, size 9 [bought:: 02-11-2026] [cost:: 25.00] [from:: Vinted] [state:: listed]
```
`state` is `in stock`, `listed`, `sold`, `kept`, `returning` or `returned`. Kept, returning and returned items drop out of stock and profit.

**Sending it back**, change the state to `returning`. It moves to "Going back" under In stock, and its cost shows as a refund to come. When the refund lands:
```
[state:: returned] [refunded:: 28-11-2026]
```
If the shop keeps a return fee or the delivery charge, log that in [[Reselling expenses]] as `[exp:: Returns]`.
Optional `[paid:: NatWest current]` records which account or card paid for it.

**Sold it**, add to the same line:
```
[sold:: 10-11-2026] [price:: 45.00] [fees:: 2.50] [postage:: 3.20] [platform:: eBay]
```
`fees` and `postage` are what you paid (leave them out if the buyer paid). Profit = price − cost − fees − postage.

**Other costs**, in [[Reselling expenses]]:
```
- 05-11-2026 Postage bags [exp:: Supplies] [amt:: 6.99]
```

Reselling money also counts as income: when profit is taken out, log it in that month's budget under [[Finance]] as `[income:: Reselling]`.

## Next actions
- [x] Log the first purchase in [[Stock]] when it happens
- [ ] Note which platforms I have accounts on
- [x] Enter the Riftbound raffle (both bundles) by 16-11-2026 5pm. Done 15-11-2026. Register at playriftbound.com first. See [[House of Resell]].
- [x] **16-11-2026 13:00:** Topps Premier League Gold Hobby Box drop. Missed: the captcha wouldn't load at checkout. See [[House of Resell]].
- [x] House of Resell setup done 15-11-2026: Request Invites 1, 2 and 3, channel notifications, shop accounts (Topps, Argos, Asda, GAME, Very, Pokémon Center UK).
- [x] Set up Currys and Sony PlayStation Direct accounts with payment saved. 24-11-2026: Sony account working on my own email, NatWest credit card saved; first PS Direct order placed. Currys still to do. Sony: the existing account uses Mum's email and was playing up on 16-11-2026. Either get her to approve moving it to my own email (Account settings, Sign-in ID) or make a fresh account with my own email. Check the Pokémon Center UK newsletter is on.
- [x] **18-11-2026 21:00:** second LEGO X-Mansion (76294), Smyths click and collect at **Salford** (order UK302606348, ordered 16-11-2026, Apple Pay on NatWest current). Not in [[Stock]] yet: Smyths only take payment on collection. A friend in Manchester may collect, but Smyths ask for the ready-for-collection email, the payment method used and possibly photo ID of the person who ordered, so a friend may be refused. If nobody can collect, leave it: the order is cancelled automatically, £2 non-collection fee, the rest of the hold released within up to 5 working days. Or ask cshelpdesk@smythstoys.com to cancel it to try to avoid the fee. 17-11-2026: the box was opened, so the friend was told not to take it. Not collected; check whether the £2 non-collection fee is charged. 18-11-2026: Smyths sent a 'ready to collect by 21:00' reminder; it lapses tonight. 18-11-2026 20:35: Smyths Salford left a voicemail. A staff member marked the order as collected by mistake, so the £289.99 may come out of NatWest; they'll hold the set until it's collected with ID. Check NatWest, and ask Smyths to cancel and refund (not collecting, box was opened). 19-11-2026: Smyths issued a refund, due in 1 to 5 working days, so by 26-11-2026 ([[2026-11-19 Smyths Toys - Refund issued (UK302606348)]]). Check NatWest for £289.99 back and no £2 fee.
- [x] **17-11-2026:** last day to collect the LEGO X-Mansion from Smyths Thurrock (held 2 days from order). Ready for collection email arrived 16-11-2026 04:05 (order UK302470704). Bring the email and NatWest card. Collected 17-11-2026.
- [x] **17-11-2026 19:30:** X-Mansion handover to the eBay buyer at home (agreed 16-11-2026, he's coming from Brentwood). Home from the shift about 19:30. Collect the set from Smyths Thurrock before work. Send the address once the time is agreed. Scan his collection code to get paid. Done 17-11-2026.
- [x] LEGO X-Mansion sold 16-11-2026 (eBay, £300 to Bradley, local collection). Agree a collection time with the buyer in eBay messages, then scan or enter his collection code at handover to get paid. Delete the 08-12 and 13-12 return calendar events. Handed over 17-11-2026.
- [x] Lover rhinestone earbud case (order #TS1334668, £35.25 on NatWest, bought 16-11-2026): cancellation refused 16-11-2026, already being processed for shipment. Back in [[Stock]]. Listed on eBay 16-11-2026 at £50 (presale) to clear it. If unsold, return it within 14 days of delivery for a refund via the Royal Mail returns portal linked in support's reply (unopened, same condition). When it arrives: Bradley gives the delivery date, then send an .ics for the last return day at delivery + 14 days, with a check 4 days before. 18-11-2026: dispatched. Decided to return it as soon as it arrives: end the eBay listing now, then send it back unopened via the Royal Mail portal. Refund £35.25 landed on NatWest 01-12-2026 (confirmed 03-12-2026).
- [x] Topps Super Tin 3 (order #UK-1324768-S, £24.99 on NatWest): cancelled by Topps support 16-11-2026, full refund issued. Check the £24.99 lands on NatWest by 30-11-2026 (up to 10 business days). Refund landed 17-11-2026. Removed from [[Stock]]. Lesson: check eBay sold prices before buying from a scraper ping.
- [ ] Acoustic Piano sweatpants L (£65 + £5.25, confirmation 0PMWR02UZ) and Acoustic Piano notebook (£25 + £5.25, released 16-11-2026, confirmation EDK48FMJZ), both bought 16-11-2026 from the Taylor Swift UK Store. eBay sold 16-11-2026: sweatpants £90.81 to £136.22 (L sold £136.22 + delivery on 30-10-2026); notebook has no sales yet, but other Acoustic Piano items sell £52 to £107. List both. Return window 14 days from delivery (cannot cancel once processing). Paid from NatWest current. 17-11-2026: sweatpants listed; holding the notebook for now (listing has watchers) while checking stock levels. 18-11-2026: all dispatched. Decided to return the sweatpants as soon as they arrive: end the eBay listing now, send them back unopened. Sweatpants and slippers delivered 19-11-2026; last return day 03-12-2026 for both (slippers check 29-11-2026).
- [ ] Acoustic Piano Cozy Slippers, size 36 (£50 + £5.25 on NatWest, confirmation 8INK0407E, bought 16-11-2026). HOR #general-chat 16-11-2026 18:16 to 18:19: sold out in the USA, 3 UK sizes out of stock, "may be worth picking up a couple pairs", good Christmas gift. No eBay sales yet. List once a few sell, or as a presale. Return window 14 days from delivery. 17-11-2026: holding for now while checking stock levels.
- [ ] Topps NOW Ronaldo Final Farewell Pack (£18, confirmation M0CNZ0WRH, bought 16-11-2026): Topps NOW is printed to order, sale open until 23-11-2026 19:00, so the print run (and resale) depends on how many are ordered. Check eBay sold prices after 23-11-2026; sell sealed once prices settle.
- [x] H&M x Elie Saab wedding dress, size 4 (£549.99 + £3.99 delivery = £553.98, Apple Pay, bought 17-11-2026 00:38 on the HOR #hm-online restock ping, delivery 2 to 3 working days): eBay UK **sold** 24-10 to 11-11: £832.90 (UK 8, 11 bids), £858.40 (UK 10, 14 bids), £839.98 (UK 8), then £561 and £486 from an Australian seller. Asking prices (£820 to £1,400) aren't sales. Size 4 is the smallest size. The restock sold out again by 00:41 (every size), so it was a small one and won't flood eBay much. Expect about £700 to £850 rather than £1,000. List as soon as it arrives, BNWT, auction or BIN around £799 with offers. Return fallback: Elie Saab collection items go back online only, within 14 days of delivery, not in store (checked 18-11-2026). List it the day it arrives. Paid with NatWest (confirmed). Returned 22-11-2026; refund £550.99 landed 01-12-2026 (£2.99 fee kept, confirmed 03-12-2026).
- [x] **18-11-2026 07:00 (Tesco, back before the 09:15 Olivia briefing; shift 10:00):** Red Bull Advent Calendar, HOR #instore-flips 17-11. Tesco about £25 on Clubcard (£45 without) in select stores, 30-day returns; resell about £50. Barcode 9002490299781 (check stock with the HOR bot). Also Costco £21.80 (90-day returns) and some NISA £25. His local Tesco said no Clubcard price planned; HOR will confirm tomorrow. Check eBay sold prices before buying several. Bought 6, all returned and refunded 25-11-2026.
- [ ] Sherpa jacket (order #TS1334188): return window is 14 days from the day after delivery (store terms), not 30 days from purchase. When it arrives: Bradley gives the delivery date, then send a new .ics with a return check 4 days before and the last return day at delivery + 14 days, and he deletes the old 10-12 and 15-12 events. If unsold by the check, take down the eBay listing and return it. 18-11-2026: dispatched. Delivered 18-11-2026 (tracking FY508640105GB). Return check 28-11-2026, last return day 02-12-2026. New .ics sent; delete the old 10-12 and 15-12 events.
- [x] **18-11-2026 onwards:** Red Bull Advent Calendar at Tesco stores, £25 with Clubcard (was £45), until 09-12-2026. Check eBay sold prices first (the ping only showed a £53.99 + £6.65 asking price), then pick some up if the margin holds after postage. See [[House of Resell]]. 18-11-2026: bought 2 on the Amex (the store limited it to 2), aiming for about £50 each. Then 4 more on the Amex, 6 in total. Keep the receipts for returns. All 6 returned 25-11-2026, £150 refunded to the Amex (confirmed 03-12-2026).
- [x] **By 23-11-2026:** Smyths delivery, order UK303047392 (GTA VI DualSense, white, ordered 18-11-2026 on Apple Pay). 1 controller, £74.99 on NatWest, added to [[Stock]]. Change its state to listed if you list it as a presale. eBay sold £94 to £100 + postage on 18-11-2026. See [[House of Resell]].
- [ ] **19-11-2026 14:00:** Topps Finest F1 Hobby Box EQL raffle (£265, resale £330 to £350, free returns). Entered via a friend's bot on the Revolut card. Watch for the win email and any card holds; if won, log in [[Stock]] with [paid:: Revolut]. See [[House of Resell]].
- [ ] **On arrival:** return all 6 Taylor Swift snow globes (3 Opalite Rock and Cactus, 3 The Fate of Ophelia; orders #05IY0LN5X, #WVXAQ6LN0, #WFA2EPUHA, £318.45 on NatWest). Decided 20-11-2026. End the eBay Opalite listing now. Keep them sealed, return via the Taylor Swift UK Store returns process, then remove from [[Stock]] once refunded.
  - 27-11-2026 Royal Mail tracking (Tracked 24), checked from the dispatch emails: TS1341036 (#05IY0LN5X or #WVXAQ6LN0, 1 Opalite, FY508848290GB): "We're expecting your parcel", not yet handed to Royal Mail. TS1343164 (1 Ophelia, FY508868688GB): "being returned to sender", not collected from Rainham RM delivery office; no date shown. TS1344044 (#WFA2EPUHA, 2 Opalite + 2 Ophelia, FY508872529GB): delivery attempted 27-11-2026, held at Rainham RM delivery office; book a redelivery or collect with the card and ID, or let it go back.
- [x] **By 26-11-2026:** eBay seller verification. Can't list despite verifying (ID and selfie sent 16-11-2026, NI number added 23-11-2026). eBay chat 23-11-2026 escalated it to a specialist team, reply by email within 72 hours. If nothing by 26-11-2026, contact eBay again and quote the 23-11 chat. Meanwhile sell on Vinted and Facebook Marketplace.
- [x] **Collect 2 GTA VI DualSense controllers from Smyths Beckton** (click and collect, ordered 24-11-2026 on the Amex). Wait for the ready-for-collection email; Smyths hold it about 2 days. Bring the email, the Amex and photo ID. £74.99 each. Cancelled by Smyths (order UK304590537) about half an hour after the ready-to-collect email; removed from [[Stock]]. Check no Amex charge or hold remains.
- [x] **Return all Taylor Swift items** (decided 24-11-2026, not selling): sherpa jacket (last day 02-12-2026), sweatpants, slippers and notebook (last day 03-12-2026), earbud case and 6 snow globes (on arrival). End their eBay and Vinted listings first. About £629.70 back to NatWest current, less any delivery charges not refunded. Remove each from [[Stock]] once refunded.
- [x] **Return all 6 Red Bull Advent Calendars to Tesco** (decided 24-11-2026). Take them with the receipt to a Tesco Extra or Superstore (not an Express), ideally the store they came from. Refund £150 to the Amex. Remove from [[Stock]] once refunded.
- [x] **30-11-2026:** PS5 Pro #4 (order 787097730580327) has SOLD but hasn't arrived. Invoice came, no DPD email yet. Check PlayStation Direct order lookup or account order history for tracking; if nothing, contact PS Direct support. Tell the buyer the expected date. Sold on Vinted for £999 (29-11-2026, logged): Vinted gives 5 working days to post, so it must arrive and go out by about 04-12-2026. Cancelled by PS Direct 30-11-2026; £789.99 refunded to the NatWest credit card 01-12-2026 (confirmed 03-12-2026). The Vinted buyer got the friend's PS5 instead.
- [ ] **30-11-2026:** eBay restrictions (payouts £2,029.20 on hold, listings hidden). Both PS5s delivered 28-11-2026. If still restricted, contact eBay via ebay.co.uk/help (browser) or @AskeBay, with the drafted message (orders 07-15490-17813 and 06-15492-34433).
- [x] **30-11-2026:** send the sherpa jacket pictures to the buyer who asked. Check first: the sherpa was marked for return (last day 16-12-2026), so decide sell or return.
- [ ] **X-Mansion to clairsatch again (Vinted, £300):** first parcel was posted but couldn't be delivered and is coming back (02-12-2026). She's going to buy it again (Bradley, 03-12-2026). When it's back: mark it received on Vinted so her first payment is refunded, check the box is undamaged, then she rebuys. Pick a service that takes a large parcel (not an InPost locker). Smyths return fallback by 15-12-2026.
- [x] **30-11-2026:** Taylor Swift returns via the Royal Mail returns portal (free): sherpa (TS1334188) by 16-12-2026, sweatpants, slippers, notebook by 17-12-2026. Need the TS order numbers for the last three.
- [x] **By 05-12-2026:** GAME Zelda Switch: return if unsold (last day 09-12-2026). Argos Zelda Switch and PS5 Slim Digital: list on Vinted, check sold prices first. Superseded 03-12-2026: GAME Switch is being returned (by 23-12-2026), listings are under "Listings to do".
- [ ] **Post the Clickeez sold for £45** (26-12-2026). Confirm the card and bought dates for the new Clickeez in [[Stock]]; 2 more on the way from Smyths.
- [ ] **Mum still owes about £580 for the PS5 Slim** (statement 31-12-2026: she sent £630 for the Disc on 29-12, plus £15, £30 and £40, but nothing for the Slim yet). Original note: **Mum owes me for 2 PS5s sold on her eBay**, each less her eBay fees: Disc Edition £630 (20-12-2026) and Digital Slim about £580 (26-12-2026; Bradley said 'around 580', check the exact price). Mark it paid here when it arrives.
- [x] **Reuben to send the money from his eBay sales** once he withdraws it: Zelda Switch £460 (20-12-2026) and PS5 bundle £580 (collection, 23-12-2026), each less his eBay fees. Update the fees in [[Stock]] when known.
- [ ] **02-01-2027: pay Benedict (the friend) £999** for his PS5 Pro (sold through my Vinted, buyer adeprakasa81). He's agreed to wait; credit cards come first (10-12-2026). Rule: pay him in full once NatWest current holds £7,061 (both cards £5,562.14 + £500 living buffer + £999). Target about 20-12-2026 if the bundle and Slim sale (hania.zoe) goes through; latest 10-01-2027 (January pay). If stock is slow, £500 by 01-01-2027 once the cards are covered and the rest on 10-01-2027.
- [ ] **When the bundle arrives:** list the PS5 Digital Edition two-controller bundle (order 787097862122784, £559.99) as its own listing with your own photos. Aim about £635 (about £75 profit). Don't list before it's in hand.
- [ ] **03-12-2026:** eBay block still on (£2,029.20 held, listings hidden) past the 5 days after delivery. Contact eBay (Help & Contact in a browser, or request a call), quote the 30-11-2026 call and both orders (07-15490-17813, 06-15492-34433, delivered 28-11-2026). Ask for a reference number.
- [ ] **Listings to do (Vinted, own photos, only items in hand):** PS5 Digital Slim (unsold one at home, £599), Argos Zelda Switch 2, GAME Zelda Switch 2 (or return by 09-12-2026). When they arrive: two-controller bundle (about £635), Disc Edition (about £750, check sold prices), Argos Digital Slim (06-12-2026). X-Mansion once it's back.
- [x] **From Sun 06-12-2026 10:00:** collect the Argos order (£1,079.98: PS5 two-controller bundle + PS5 Digital Slim) from Dagenham Merrielands Retail Park Argos. Wait for the ready email; bring it and the card used. Separate from the Argos Slim being home-delivered the same day. 06-12-2026: working today, so collecting later. Check the collect-by date in the ready email (Argos usually holds about 7 days).
- [ ] **Collect 2 Clickeez Bubble Pops keyboards** from Smyths Beckton and Thurrock (separate orders, £29.99 each, NatWest current) once the ready emails arrive. Bring the email and card. Check eBay sold prices (said £50+).
- [ ] **By 01-01-2027:** pay the Amex statement IN FULL, £2,206.80 (minimum £44.14 would mean interest). Use the eBay/Vinted payouts or the 10-12-2026 pay.
- [ ] **eBay complaint (sent 08-12-2026 22:41 via Contact us, account restrictions):** reply promised within 48 hours (by 10-12-2026). Formal final response due within 15 business days (by 31-12-2026). If no proper answer or still refused, go to the Financial Ombudsman (financial-ombudsman.org.uk). £2,659.88 held. Subject access request due within one month (by 08-01-2027).

## Returns
Return windows for everything in [[Stock]], checked 18-11-2026. "Verified" means it comes from the shop's own terms or support; "unconfirmed" means third-party guides only, so check the receipt or order email. Update the last day once delivery dates are known. Keep every receipt and order email, and keep items unopened with tags on.

18-11-2026: no online orders delivered yet (Taylor Swift items, H&M dress, Smyths controller). When each arrives, log the delivery date here and send an .ics for its last return day with a check 4 days before.

| Item | Shop | Window | Last day | Conditions | Confidence |
| --- | --- | --- | --- | --- | --- |
| Red Bull Advent Calendar x6 | Tesco (Rainham Extra 2, Hornchurch Superstore 4; 18-11-2026, Amex) | Returned 25-11-2026 | Refunded £150 to the Amex | n/a | Done |
| H&M x Elie Saab dress | H&M online | Returned 22-11-2026 | Refunded £550.99 to NatWest 01-12-2026 (£2.99 kept) | n/a | Done |
| Sherpa jacket | Taylor Swift UK Store (delivered 18-11-2026) | 28 days from receipt (store support, 28-11-2026), free Royal Mail returns | 16-12-2026 (check 12-12-2026) | Unworn, tags on | Verified (store support email) |
| Sweatpants | Taylor Swift UK Store (delivered 19-11-2026) | 28 days from receipt, free Royal Mail returns | 17-12-2026 (check 13-12-2026) | Sealed, same condition | Verified (store support email) |
| Slippers | Taylor Swift UK Store (delivered 19-11-2026) | 28 days from receipt, free Royal Mail returns | 17-12-2026 (check 13-12-2026) | Unworn, tags on | Verified (store support email) |
| Notebook | Taylor Swift UK Store (delivered 19-11-2026) | 28 days from receipt, free Royal Mail returns | 17-12-2026 (check 13-12-2026) | Sealed | Verified (store support email) |
| Snow globes x6 | Taylor Swift UK Store | TS1343164 (1): refunded 28-11-2026. TS1344044 (4): full refund once returned to sender. TS1341036 (1): arriving by 03-12-2026, then 28 days | TS1341036: about 31-12-2026 | Unopened | Verified (store support email) |
| Switch 2 Zelda 40th console | Argos online (1562154254, delivered 28-11-2026 by InPost) | Argos usually 30 days if unopened | About 28-12-2026 (check 24-12-2026) | Sealed, order email | Unconfirmed: check Argos terms in the order email |
| Switch 2 Zelda 40th console (2nd) | GAME online (GAME40000135877536, delivered 25-11-2026) | 28 days from delivery (GAME help centre), returns portal by post only, not in store | 23-12-2026 | Unused, all parts, original condition; keep proof of postage | Verified (GAME help centre) |
| PS5 Disc Edition | PlayStation Direct (787097916368249, delivered 06-12-2026) | PS Direct terms: 30 days after delivery, free returns | 05-01-2027 (check 01-01-2027) | Sealed | Verified (PS Direct order email) |
| PS5 Digital Slim (Argos) | Argos online (delivery Sun 06-12-2026, 7am to 2pm) | Argos usually 30 days if unopened | About 05-01-2027 | Sealed, order email | Unconfirmed: check Argos terms |
| PS5 bundle (Argos delivery, 2nd) | Argos online (delivery Wed 09-12-2026) | Argos usually 30 days if unopened | About 08-01-2027 | Sealed, order email | Unconfirmed: check Argos terms |
| Earbud case | Taylor Swift UK Store | Returned to sender, refunded 28-11-2026 | Done | n/a | Verified (store support email) |
| Topps NOW Ronaldo pack | Topps UK | Printed to order; Topps' store policy says sales are final | No return | n/a | Unconfirmed for the UK site |
| PS5 bundle + Digital Slim (Argos Dagenham collection) | Argos (collected 07-12-2026) | Argos usually 30 days if unopened | About 06-01-2027 | Sealed, receipt | Unconfirmed: check Argos terms |
| Clickeez Bubble Pops Keyboard x2 | Smyths click and collect (Beckton, Thurrock), bought 08-12-2026 | 28 days from purchase, unopened | 05-01-2027 | Unopened, receipt | Verified (Smyths returns page via search) |

## Notes
- 13-11-2026: no stock yet. Previous experience reselling shoes, about 2021 to 2023.
- 15-11-2026: reselling is paid from NatWest current for now. 16-11-2026: the Amex card hasn't arrived yet, so NatWest stays the reselling card until it does. Once buying picks up, plan to move reselling to HSBC or the Amex, depending on the size of the purchase. 17-11-2026: the Amex arrived; first reselling buy on it 18-11-2026 (2 Red Bull advent calendars).
- 15-11-2026: sherpa jacket cost is £115 plus £5 delivery. Listed on eBay at £217.95, the cheapest price these jackets were going for.

## Check these lines
```dataviewjs
dv.view("20 Reselling/_scripts/reselling", { view: "check" })
```

## Status log
- 13-11-2026: hub created
- 13-11-2026: joined [[House of Resell]]. Starting from zero stock.
- 15-11-2026: first buy, Taylor Swift Take Me to the Lakes sherpa jacket (3XL) for £115 from the UK store, off a House of Resell monitor ping.
- 15-11-2026: sherpa jacket listed on eBay at £217.95.
- 15-11-2026: LEGO X-Mansion 76294 bought for £289.99 from Smyths (#smythstoys-instore ping), for collection at Smyths Thurrock. Paid from NatWest current. Both listed on eBay 16-11-2026.Listed on eBay at £310.
- 16-11-2026: X-Mansion sold on eBay, £300 to Bradley (buyer paid the Buyer Protection fee on top, collection so no postage). Profit £10.01 once collected and handed over.
- 15-11-2026: entered the Riftbound raffle (both bundles), winner emails 17-11-2026. Request Invites 1 done.
- 17-11-2026: X-Mansion collected from Smyths Thurrock and handed over to the eBay buyer. Topps Super Tin refund (£24.99) landed. Bought 2 more X-Mansions (£289.99 each, Smyths Romford click and collect, NatWest), listed on eBay at £320 payout each, messages already in. Holding the Acoustic Piano notebook and slippers for now (watchers on the listings).
- 18-11-2026: return windows for all stock added under Returns.
- 18-11-2026: all Taylor Swift Store orders dispatched. Returning the sweatpants and earbud case as soon as they arrive. Remove them from [[Stock]] once refunded.
- 18-11-2026: both X-Mansions also listed on Vinted at £320. Take the other listing down when one sells on either site.
- 18-11-2026: H&M x Elie Saab dress listed on Vinted (about £825, offers to about £780).
- 18-11-2026: sherpa jacket listed on Vinted (£195, offers to about £175).
- 18-11-2026: Acoustic Piano notebook listed on Vinted (about £45 to £55).
- 18-11-2026: Acoustic Piano slippers listed on Vinted (£80, offers to about £70).
- 18-11-2026: Vinted listings went up with stock photos. Vinted requires your own photos of the actual item, and items in hand, so swap in real photos (X-Mansions now, the rest on arrival).
- 18-11-2026: Vinted removed the dress listing for using stock photos (flagged as a duplicate) and warned that another breach could restrict listing ([[2026-11-18 Vinted Support - Listing removed (duplicate)]]). Re-list only with fresh photos of my own once it arrives. Dress back to in stock.
- 18-11-2026: X-Mansions, sherpa, notebook and slippers are all live on Vinted with stock photos, at risk after the warning. Plan: own photos on the X-Mansions now; delete the sherpa, notebook and slippers listings until they arrive.
- 18-11-2026: slippers are also listed on eBay. Bradley is keeping the Vinted stock-photo listings up for now (only the dress was removed).
- 18-11-2026: GTA VI controller listed on Vinted (stock photos). Controller and slippers listings are under Vinted review and can't be edited. To do at home: own photos on the X-Mansion listings.
- 18-11-2026: eBay removed the GTA VI controller listing under its Counterfeit items policy (presale, stock photos). Bradley is appealing with the Smyths order (UK303047392) as proof. Re-list with own photos once it arrives.
- 18-11-2026: second Vinted warning: listings hidden for copyrighted (stock) photos ([[2026-11-18 Vinted - Listings hidden (copyrighted images)]]). Hidden until own photos are added. Next breach may restrict listing. Rule from now: Vinted only with own photos of items in hand.
- 18-11-2026: all Vinted listings removed except the controller and slippers, still under Vinted review. Delete those two as soon as the review ends. eBay listings unchanged (controller removed, appeal pending).
- 18-11-2026: sherpa jacket delivered. Last return day 02-12-2026. Take own photos and re-list on Vinted.
- 18-11-2026: sherpa jacket re-listed on Vinted with own photos (sealed bag, tag, SKU sticker), about £195. Also on eBay at £217.95. End the other listing when one sells.
- 19-11-2026: sweatpants and slippers delivered. Sweatpants going back now. Slippers: re-list on Vinted with own photos; last return day 03-12-2026.
- 19-11-2026: notebook delivered too (sealed). Slippers label confirms US 5 / UK 3 / EU 36. Own photos taken for slippers and notebook.
- 19-11-2026: Revolut card set up for a friend's checkout bot, £1,000 loaded. Log bot buys in [[Stock]] with [paid:: Revolut].
- 19-11-2026: notebook, slippers and sweatpants listed on Vinted with own photos (£45, £80, £110). Sweatpants plan changed: sell, or return if unsold by 29-11-2026.
- 19-11-2026: Smyths refunded the Salford X-Mansion order (UK302606348), due on NatWest by 26-11-2026.
- 19-11-2026: 6 Taylor Swift snow globes from the UK store on NatWest current: 3 Opalite Rock and Cactus, 3 The Fate of Ophelia. Singles £55.25 each (#05IY0LN5X, #WVXAQ6LN0); 2 of each in one order for £207.95 (#WFA2EPUHA, cost split across 4). Resale not checked yet. Return window 14 days from the day after delivery.
- 20-11-2026: HOR (#online-flips, 19-11): the snow globes stayed in stock unusually long; Manny is holding (free returns) and says cancelling via live chat or email is quick. Check eBay sold prices before they arrive. HOR flip update 19-11: Riftbound T1 Player Bundle (£70) and Worlds 2026 Edition (£80) both resell about £130 to £140; Bradley's raffle result not logged yet.
- 19-11-2026: dress and GTA VI controller delivered. Controller listed on Vinted with own photos. Dress last return day 03-12-2026 (online only). All return dates sent as one .ics.
- 20-11-2026: decided to return all 6 snow globes as soon as they arrive.
- 21-11-2026: GTA VI controller held at £90 for a Vinted buyer until Wed 25-11-2026 (not marked reserved; sell to anyone who pays first). If unpaid, back on sale; last return day 17-12-2026.
- 22-11-2026: GTA VI controller sold on Vinted for £90 (£15.01 profit). Post with the Vinted label; film the packing.
- 22-11-2026: H&M x Elie Saab dress returned to H&M online. Watch for the refund on NatWest, then remove it from [[Stock]]. LEGO X-Mansion offers at £305 and £300; notebook offer £35.
- 23-11-2026: Switch 2 Zelda 40th Anniversary console from Argos, £429.99 on NatWest current (order 1562154254). Home delivery, someone must be in. HOR resale £530 to £550 (mid-November): check eBay sold prices before listing.
- 23-11-2026: eBay listing blocked pending seller verification; escalated by eBay chat, email reply due by 26-11-2026.
- 24-11-2026: decided to return all 6 Red Bull calendars to Tesco (refund £150 to the Amex).
- 24-11-2026: Smyths cancelled the Beckton GTA controller order UK304590537 after saying it was ready. Removed from [[Stock]].
- 24-11-2026: went to Smyths Beckton about the cancelled controllers; store said nothing they can do. Check the Amex for any charge or hold.
- 24-11-2026: PS5 Pro 2TB from PlayStation Direct, £750.49 with the PS Plus 5% discount, on the NatWest credit card. Express delivery. HOR resale about £950 (16-11-2026): check eBay sold prices before listing. Pay the credit card off in full.
- 24-11-2026: second Switch 2 Zelda 40th console from GAME, £449.99 + £11.99 delivery = £461.98 on the Amex.
- 24-11-2026: second PS5 Pro 2TB from PlayStation Direct, £789.99 (no discount) on NatWest current, on a second PlayStation account. PS Direct limits 1 per account and has cancelled some orders before, so watch for a cancellation email.
- 24-11-2026: Smyths refund received on NatWest for the Salford LEGO X-Mansion order (UK302606348). Still to check: no charge or hold left on the Amex from the cancelled Beckton controller order (UK304590537).
- 24-11-2026 19:31: third PS5 Pro 2TB from PlayStation Direct, £789.99 on the NatWest credit card, on a third PlayStation account. All three go to the same address and #1 and #3 share a card, so cancellations are possible: watch the emails. Three PS5 Pros and two Zelda Switches bought today (about £3,222).
- 24-11-2026: eBay confirmed by email that seller verification is complete; listing and withdrawals unblocked. LEGO X-Mansion: Vinted buyer jennashort asked to hold one until after 01-12-2026; offered to hold to 03-12-2026, listing stays live.
- 24-11-2026: all eBay drafts published now verification is done. Red Bull calendars not returned yet, still to do.
- 24-11-2026: decided to return every Taylor Swift item (sherpa, sweatpants, slippers, notebook, earbud case, 6 snow globes). Refunds due: Taylor Swift items about £629.70 and the dress £553.98 to NatWest current, Red Bull £150 to the Amex. Left to sell: 3 PS5 Pros, 2 Switch 2 Zelda consoles, 2 LEGO X-Mansions, Topps pack.
- 24-11-2026: export script for the Power BI [[Reselling Dashboard]] added: `python "20 Reselling/_scripts/export_reselling.py"` writes `20 Reselling/Exports/`. Returned and returning items aren't marked in [[Stock]] yet, so they count as stock on the dashboard.
- 24-11-2026: added `returning` and `returned` states to [[Stock]] and the dashboard. Dress, snow globes, earbud case and Red Bull marked returning.
- 25-11-2026: Smyths replied: Beckton order UK304590537 cancelled because the GTA VI controller was limited to 1 per customer and the order had 2. They won't reinstate it and warn further bulk orders may be cancelled ([[2026-11-25 Smyths Toys - Order UK304590537 cancelled (bulk buying)]]). Lesson: on limited Smyths items, order 1 per customer.
- 25-11-2026: another GTA VI controller from Smyths, £74.99 on the Amex, collected same day.
- 25-11-2026: Zelda Switch 2 from GAME and PS5 Pro #1 (£750.49) delivered, both sealed. Own photos taken. Last return day 09-12-2026 for both.
- 25-11-2026: all 6 Red Bull calendars returned at Tesco Rainham Extra (change of mind), £150 refunded to the Amex (£50 + £100). Receipts kept.
- 25-11-2026: X-Mansion (UK302836624) sold on Vinted for £305 (£15.01 profit) to a Southend buyer after receipt, label, barcode and seal photos. Other X-Mansion still held for jennashort until 03-12-2026, last return day 15-12-2026.
- 26-11-2026: PS5 Pro sold on Vinted for £999 (logged against #1, £750.49: £248.51 profit). Goes via Vinted Electronics Verification: post with Vinted's label to the verification hub within 5 business days, sealed, not opened. Payment pending in Vinted balance until verified and delivered. kmas4060 backed out on eBay.
- 26-11-2026: confirmed the £150 Red Bull refund (£50 + £100, 25-11-2026) has landed on the Amex statement. All 6 calendars returned and refunded in [[Stock]].
- 26-11-2026: third PS5 Pro delivered (all three now in). Two unsold: #2 (last return 09-12-2026) and #3 (10-12-2026).
- 26-11-2026: X-Mansion Vinted sale (£305, Southend buyer) cancelled: wrapped parcel wouldn't fit the InPost locker. Buyer plans to repurchase once his refund lands; pick a courier that takes large parcels (not a locker) this time. Set back to listed in [[Stock]].
- 26-11-2026: Lover earbud case (order #TS1334668, £35.25) returned to sender before delivery. Ask Taylor Swift UK Store support for a full refund once it reaches their warehouse (not a reshipment). Mention the cancellation request from 16-11-2026.
- 26-11-2026: decided to return all remaining Taylor Swift items: sherpa (last day 02-12-2026), slippers, sweatpants and notebook (last day 03-12-2026), plus the 6 snow globes and earbud case already going back. All marked returning in [[Stock]]. End the eBay and Vinted listings.
- 26-11-2026: fahim2912 rebought the X-Mansion on Vinted (£305), shipping Royal Mail. Parcel is 52 x 48 cm before wrapping, over Royal Mail's usual 61 x 46 x 46 cm limit: check at the counter, contact Vinted support if refused.
- 26-11-2026 19:31: fourth PS5 Pro from PlayStation Direct, £789.99 on NatWest, on a fourth PlayStation account to the same address. Cancellation risk: PS Direct limits 1 per account. Now 3 unsold PS5 Pros.
- 26-11-2026: fourth PS5 was on the NatWest credit card. Bradley: no more buying for now.
- 26-11-2026: GTA VI controller (Smyths, 25-11-2026, Amex) sold on Vinted for £94.50 (£19.51 profit).
- 27-11-2026: the PS5 going to the eBay buyer (serial S01-F26701KAY10729236, DPD 15505382510661, delivered 25-11-2026) is very likely #3 (order …391813, placed 19:32 on 24-11, DPD label printed 20:08). Receipt for #3 sent with personal details covered. So #3's last return day is 09-12-2026, not 10-12. The other two deliveries: 25-11 12:02 (DPD …2380234) and 26-11 14:20 (DPD …2484331), orders still to match.
- 27-11-2026: PS5 Pro #3 (…391813, serial S01-F26701KAY10729236) sold on eBay at the £1,025 Buy It Now (£235.01 profit). Post tracked and signed for to the eBay order address only, add tracking to the order.
- 27-11-2026: PS5 Pro #3 posted to the eBay buyer by Royal Mail Tracked 24 with signature, £10.60 (profit after postage £224.41).
- 27-11-2026: PS5 Pro #2 (…104973, last one in hand) sold at the £1,025 Buy It Now (£235.01 profit before postage). Post tracked and signed for. Only PS5 #4 (…580327) left, not delivered yet.
- 27-11-2026: both eBay PS5 Pro sales (#2 and #3) paid out £1,025 each (after eBay's fees), each with a £10.40 postage label (Bradley). #3 corrected from £10.60. Profit £224.61 each.
- 27-11-2026: standard PS5 from PlayStation Direct, £519.99 (order 787097746608108, the 'Dio' account). Resale unchecked: check eBay sold prices before listing. PS Direct allows returns up to 30 days after delivery.
- 27-11-2026: GTA VI controller (Vinted sale, £94.50) dropped off at a Relay point. Keep the receipt until the buyer confirms.
- 27-11-2026: X-Mansion posted to fahim2912 (Southend SS2) at Cherry Tree Post Office, Rainham: Royal Mail Tracked 48, tracking TN108994685GB. Proof of posting kept.
- 27-11-2026: both eBay PS5 Pros posted at Cherry Tree Post Office, Rainham, Royal Mail Tracked 24 with signature. Mike (ME2, Rochester): MV110844755GB. Asher (DA1, Dartford): MV110843499GB. Proof of posting kept.
- 27-11-2026: H&M emailed that the Elie Saab dress refund is on its way (order 93045719970), to the original payment method (Apple Pay, NatWest) within 3 to 5 working days, so by about 04-12-2026. Amount not shown: check it's £553.98 (or £549.99 if delivery isn't refunded). Mark returned in [[Stock]] when it lands.
- 27-11-2026: emailed Taylor Swift UK Store support (taylorswift@umgstores.com, subject 'UK store: returns and refunds...') asking for: return labels for sherpa, sweatpants, slippers and notebook; refunds for the returned-to-sender earbud case (TS1334668) and snow globe TS1343164; whether letting TS1344044 (held at Rainham delivery office until about 15-12-2026) go back gets a full refund; cancellation of TS1341036 if not dispatched. Chase if no reply by 30-11-2026: the sherpa's last return day is 02-12-2026.
- 28-11-2026: taylorswift@umgstores.com (uMusic Customer Care, US) auto-replied that the orders aren't with their store. Resend to the UK team by replying to the UMUK eCommerce Store Support thread (earbud case, 16-11-2026) or to an order confirmation email.
- 28-11-2026: resent the Taylor Swift returns and refunds request to support@umusicstoresupport.zendesk.com (UK store). Chase or post the sherpa back by 30-11-2026 if no reply (last day 02-12-2026).
- 28-11-2026: VAT invoice arrived for order 787097746608108, the standard PS5 (£519.99), not Pro #4, so the standard PS5 has been dispatched. Pro #4 (787097730580327) not yet invoiced.
- 28-11-2026: cashed out so far: only the first X-Mansion (eBay, £300). Still to come: Vinted £1,488.50 (PS5 #1 £999, X-Mansion £305, controllers £90 and £94.50) and eBay £2,050 (PS5 #2 and #3). Vinted balance has to be withdrawn manually.
- 28-11-2026: balances: eBay £2,029.20 (£2,050 less two £10.40 labels, matches), Vinted £1,520 (£31.50 more than the £1,488.50 logged; source to confirm). Withdraw both once available, to clear the NatWest credit card (£2,330.47) and Amex (£536.97).
- 28-11-2026: sold a free standard PS5 controller on Vinted for £36 (dates approximate). About £7 spent on Vinted bumps this month, logged in [[Reselling expenses]]. Explains most of the extra £31.50 in the Vinted balance.
- 28-11-2026: correction: the £1,000 on Revolut went back to NatWest current on 20-11-2026 (see November budget), so Revolut is empty. Plan: once the cards are cleared, move a fixed reselling float to Revolut and only buy from that.
- 28-11-2026: rule: reselling stock only on the NatWest credit card. Stop buying when its limit is used up. Log [paid:: NatWest credit card] in [[Stock]].
- 28-11-2026: second standard PS5 from PlayStation Direct, £519.99 on the NatWest credit card (order 787097779087745). Resale of the standard model still unchecked.
- 28-11-2026: last X-Mansion sold on Vinted to clairsatch for £300 (£10.01 profit). Post before 07-12-2026 09:00. Tell jennashort the held set has gone.
- 28-11-2026: Taylor Swift UK Store replied ([[2026-11-28 UMUK Store Support - Refunds and returns]]): refunds processed for TS1343164 (1 Ophelia snow globe, £55.25) and TS1334668 (earbud case, £35.25), 3-5 working days to NatWest. TS1344044 (4 snow globes, £207.95) fully refunded incl. delivery once it's back with them, so leave it at the delivery office. TS1341036 (1 Opalite) arriving by 03-12-2026. Returns window is 28 days from receipt (not 14), free via the Royal Mail returns portal: sherpa by 16-12-2026, sweatpants, slippers, notebook by 17-12-2026. Portal needs the TS order number for each.
- 28-11-2026: first standard PS5 arrived: PS5 Digital Edition (slim), 825GB, model CFI-2116, sealed. Last return day 28-12-2026.
- 28-11-2026: Zelda Switch 2 from Argos (order 1562154254, £429.99) delivered. Return by about 28-12-2026 if unsold (Argos, unopened).
- 28-11-2026: both eBay PS5s delivered (Mike, order 06-15492-34433, whitewinchester1963; Asher, order 07-15490-17813). eBay releases the funds on 05-12-2026 if no issues are raised (normal new-seller hold after delivery), then payout to NatWest.
- 29-11-2026: PS5 Pro #4 sold on Vinted for £999 (£209.01 profit) before it's arrived. Sherpa pictures sent to the interested buyer.
- 30-11-2026: called eBay; the agent is passing it to a specialist to lift the account block (payouts on hold, listings hidden) within 24 hours. Check by 01-12-2026; if not lifted, call back and reference this call.
- 30-11-2026: PlayStation Direct cancelled PS5 Pro #4 (order 787097730580327, the 4th account to the same address), so the £999 Vinted sale has to be cancelled. Refund £789.99 to the NatWest credit card, 8 to 10 business days (about 14-12-2026). Lesson: don't sell a PS5 before it's in hand.
- 01-12-2026: H&M dress refund £550.99 landed on NatWest current (£2.99 return fee kept, logged in [[Reselling expenses]]). Dress marked returned in [[Stock]].
- 01-12-2026: PS5 Digital Edition two-controller bundle from PlayStation Direct, £559.99 (order 787097862122784, 'Simba' account, same address). Cancellation risk after PS5 Pro #4 was cancelled. Don't sell until it's in hand.
- 01-12-2026: friend posted his PS5 Pro to fill the £999 Vinted sale (adeprakasa81) on 30-11-2026 18:52, Royal Mail Tracked 48 with signature, TN109205273GB (to CH66). Vinted still shows 'Pack and send' the next morning: check whether he used the Vinted QR code. Pay the friend only once Vinted releases the £999. Amount owed to friend: to confirm, then log as a stock line. PS5 Digital bundle (787097862122784) was on NatWest current.
- 01-12-2026: Vinted balance: £427.50 available (withdraw now), £2,392.50 pending = PS5 #1 £999 + friend's PS5 £999 + X-Mansion (clairsatch) £300 + GTA controller £94.50, so the friend's parcel is registered. eBay: £2,029.20 still on hold; eBay says the block lifts 5 days after delivery (delivered 28-11-2026), so about 03 to 05-12-2026.
- 01-12-2026: friend's PS5 Pro sold through my Vinted for £999, all passed on to him (logged in [[Stock]] at £0 profit). Pay him when Vinted releases it.
- 01-12-2026: Royal Mail confirms TN109205273GB (friend's PS5, Vinted label) received at Quorn Way Post Office, Coventry, on 30-11-2026. Vinted still shows only 'tracking code created'; contact Vinted support with the receipt if not updated by 03-12-2026.
- 01-12-2026: PS5 Slim Digital (787097746608108) sold on Vinted to dunkydoo999 for £585 (£65.01 profit), with Electronics Verification: post to the Vinted verification hub with Vinted's label, sealed, within 5 working days.
- 01-12-2026: Taylor Swift refunds landed on NatWest: £35.25 (earbud case, TS1334668) and £55.25 (Fate of Ophelia snow globe, TS1343164). Both marked returned in [[Stock]]. H&M £550.99 also in.
- 01-12-2026: M&S order (£90, resells about £300) on the NatWest credit card, cancelled by M&S's security check. Two £90 holds pending on the card; both should drop off within about 3 to 7 working days. Not logged in [[Stock]] since it never went through. Check the M&S account for any live order.
- 01-12-2026: 4 Royal Mail Tracked returns labels created (QR codes in Gmail, 23:22 to 23:30) for the sherpa, sweatpants, slippers and notebook. Post them at the Post Office (sherpa by 16-12-2026, others by 17-12-2026), with a note of each TS number inside, keep proof of postage. Last snow globe (TS1341036) still to do once it arrives (by 03-12-2026).
- 01-12-2026: second PS5 Slim (787097779087745) has arrived, so 2 Slims at home: one sold to dunkydoo999 (post to Vinted verification), one unsold.
- 02-12-2026: Vinted: the X-Mansion parcel to clairsatch couldn't be delivered and is being returned to me; the £300 sale falls through (buyer refunded once I mark it received). Back in stock. Check the box when it's back, then resell or return to Smyths by 15-12-2026.
- 03-12-2026: PS5 Disc Edition from PlayStation Direct, £569.99 (order 787097916368249, 'Simba' account, same address). A friend sold one for £750, so about £180 profit if it arrives. Cancellation risk: PS5 #4 was cancelled on the 'Lelouch' account, not Simba; Simba now has the bundle and this order. Don't sell until it's in hand.
- 03-12-2026: PS5 Digital Slim from Argos, £519.99, delivery Sun 06-12-2026. Unsold stock now: 1 Slim at home, 2 Zelda Switches, X-Mansion (returning), plus on order: bundle, Disc Edition, Argos Slim, Topps pack.
- 03-12-2026: returning the GAME Zelda Switch (£461.98 on the Amex). GAME online orders go back by post through GAME's returns portal only (not in store), 28 days from delivery (so by 23-12-2026, not 09-12). Refund within 14 working days of them receiving it; the £11.99 delivery may not be refunded.
- 03-12-2026: confirmed refunds landed: earbud case, Elie Saab dress, Red Bull calendars, PS5 Pro #4. clairsatch will rebuy the X-Mansion once the returned parcel is back.
- 03-12-2026: PS5 two-controller bundle arrived. GAME Switch return postage costs £5 (logged in [[Reselling expenses]]).
- 03-12-2026: Argos click and collect, £1,079.98 (PS5 bundle £559.99 + Digital Slim £519.99), Dagenham, from 06-12-2026. Bradley: done buying after this. Unsold stock now about £3,800 (5 Digital PS5s, Disc Edition, Argos Zelda Switch, X-Mansion).
- 03-12-2026: X-Mansion back home from the failed clairsatch sale. Mark as received on Vinted (releases her refund), then relist with Large parcel size. Smyths return deadline 15-12-2026 if it doesn't sell. Both Argos orders (£1,599.97) on the Amex.
- 03-12-2026 (Gmail check): last snow globe TS1341036 (1 Opalite, £55.25) delivered 03-12-2026 09:44, but Bradley says it went back to the sender (the "delivered" email was most likely the return reaching the store). No return needed: expect a £55.25 refund to NatWest, as with TS1343164. If nothing by about 10-12-2026, email taylorswift@umgstores.com with the order number and tracking FY508848290GB. Vinted cancelled the clairsatch X-Mansion order 18:31 (her refund) and she messaged at 18:49. Vinted PS5 Pro 2TB parcel passed verification 09:12, going to the buyer within 2 business days. GTA controller Vinted sale completed 02-12-2026. eBay tried to call back 03-12-2026 about the account but couldn't get through. Amex alerts 20:05 and 20:07: £194 left of the £2,400 limit after the Argos £1,079.98, future transactions may be declined. Sherpa still favourited on Vinted (jasminecunnix) while it's being returned: end that listing.
- 03-12-2026: PS5 two-controller bundle (PS Direct 787097862122784) sold to kristian0044 for £630, collected in person, paid by bank transfer (£70.01 profit). Vinted bundle listing kept up for the Argos bundle collecting 06-12-2026.
- 04-12-2026: Argos Zelda Switch 2 listed at £485 (about £55 profit) but not looking likely to sell. Fallback: return it unopened to Argos by about 28-12-2026 for the £429.99. If every unsold item sold at its listing price (Slims £599, Disc £750, Argos bundle £630, X-Mansion £305, Zelda £485, Topps at cost), that's £3,985 for £3,427.93 of stock, about £557 profit before fees and postage.
- 05-12-2026: another PS5 two-controller bundle from Argos, £559.99 on NatWest current, delivery Wed 09-12-2026. The last bundle sold for £630 by collection.
- 05-12-2026: eBay block lifted; £2,029.20 ready to withdraw. Vinted about £2,500 still pending.
- 06-12-2026: PS5 Disc Edition (787097916368249) delivered. List on Vinted with own photos (about £749). Card still to confirm.
- 06-12-2026: PS5 Digital Slim (787097779087745) sold on eBay for £630.68 incl. buyer-paid postage (£110.69 profit). Label free (covered by the buyer's postage). Post tracked and signed for.
- 07-12-2026: return started for the GAME Zelda Switch (GAME40000135877536). Post it (keep proof of postage); refund to the Amex within 14 working days of GAME receiving it.
- 07-12-2026: Slim sold to dunkydoo999 (£585, Vinted) already posted to the verification hub.
- 07-12-2026: clairsatch bought an X-Mansion elsewhere, so she's not rebuying. New buyer offered £300 (about £10 profit). If nothing sells, return to Smyths by 15-12-2026 for £289.99.
- 07-12-2026: posted at the Post Office: Taylor Swift returns (sherpa, sweatpants, slippers, notebook; Royal Mail returns labels), GAME Zelda Switch return, and the eBay PS5 Slim sale (£630.68). Refunds due: Taylor Swift £275.75 to NatWest current (up to about 2 weeks), GAME up to £461.98 to the Amex (within 14 working days of receipt).

- 07-12-2026: Argos Dagenham order collected (PS5 bundle + Digital Slim, £1,079.98 on Amex). Both already listed.
- 07-12-2026: last X-Mansion sold for £315 (£25.01 profit), platform assumed Vinted. Large parcel, not InPost.
- 08-12-2026: 2 Clickeez Bubble Pops Keyboard Mega Packs from Smyths, £29.99 each (one Beckton, one Thurrock click and collect), NatWest current. Resale said £50+ on eBay.
- 08-12-2026: eBay account (bradu_8363) PERMANENTLY SUSPENDED. eBay says funds held about 250 days. Agent hung up when asked for a supervisor. Plan: formal complaint to eBay Commerce UK (payments, FCA-regulated) asking for reasons and early release; Financial Ombudsman if no fair answer; subject access request for the data behind the decision. Sell on Vinted only. Don't open another eBay account.
- 08-12-2026: eBay is holding £2,659.88 in total (£2,029.20 from PS5s #2 and #3 + £630.68 from the Slim sale, already posted 07-12-2026). Complaint amount updated.
- 08-12-2026 22:41: formal complaint and subject access request sent to eBay (Contact us form), copy to email. Named the advisor Ghie, call at 22:11.
- 08-12-2026 22:44: eBay auto-reply to the complaint ([[2026-12-08 eBay - About your suspended account.pdf]], thread ID 1-6IUGML6R): generic 'permanently suspended for activity putting the community at risk'. Doesn't address the funds, the complaint or the subject access request, so it isn't a final response. Reply on the thread asking for it to be logged as a formal complaint.
- 31-12-2026: NatWest statement checked (11-11 to 30-12). Reuben sent £1,041.67 (30-12). Mum sent £630 for the Disc (29-12) but not the Slim's ~£580. Last Slim £550 came by bank transfer (Tech Titans Hub, 30-12). Balance works out at about £3,330 (from £882 on 14-12: £3,384 in, £936 out). The Argos delivery bundle (£559.99, 07-12) was on the NatWest debit card (a Mastercard), so Stock was right.
- 30-12-2026: Bradley thinks mum and Reuben have now sent everything from their eBay sales (exact amounts after fees not given). NatWest about £3,000. Paying Benedict his £999 next. All PS5s sold; left: 3 Clickeez (2 on the way) and the Topps pack.
- 27-12-2026: Amazon cancelled the second PS5 Disc (£429.99, NatWest credit card) after it had already sold on mum's eBay. Cancel the eBay order and refund the buyer; check the £429.99 comes back to the card. Lesson again (see PS5 Pro #4): don't sell before it's in hand.
- 26-12-2026: the GAME Zelda Switch refund came off the Amex bill before Bradley paid it, so there's no Amex credit to claim back; the money's already in his account.
- 20-12-2026: Argos Zelda Switch sold for £460 on Reuben's eBay account (sale date logged as 20-12). Reuben handled the listing and posting himself; Bradley hasn't used the account. He'll send the money (£460 less his eBay fees) once he withdraws it. Fees to confirm.
- 15-12-2026: no written reply from eBay to the 08-12 complaint (thread 1-6IUGML6R). Asked for a call back; on hold about 15 minutes, then the call was ended (second time, after 08-12 22:11). Bradley recorded it (iPhone call recording, in Notes > Call Recordings; keep a copy in Files). Transcript: the agent said she'd look at 'the best options' for him, came back three times asking for a few more minutes, then the call ended with no answer. Bradley stayed calm throughout. Chase in writing and mention both calls; Financial Ombudsman if no final response by 31-12-2026.
- 15-12-2026: GAME Zelda Switch refund back on the Amex (Bradley; logged as 15-12, amount up to £461.98, the £11.99 delivery may not be included). Both Clickeez sold on Vinted (£40 and £55).
- 14-12-2026: PS5 bundle sold on Vinted for £640 (logged against the Argos delivery bundle; sale date logged as 14-12, correct if different). 4 PS5s left: Disc, 1 bundle, 2 Digital Slims (Bradley's '6 PS5s' earlier was a miscount).
- 12-12-2026: Vinted restricted listing and selling for 5 days (until about 17-12-2026) for commercial selling: new items bought to resell, repeated same listings. Digital Slim listing deleted, other listings hidden. A repeat may mean a longer or permanent ban. See [[2026-12-12 Vinted Support - 5-day restriction (commercial selling)]]. Plan: return the unsold consoles to clear the cards (Argos about 05 to 08-01-2027, PS Direct Disc 30 days from 06-12); don't relist the same consoles on Vinted.
- 09-12-2026: likely cause of the eBay suspension (Bradley's view): an older eBay account under a different email was closed without him knowing; the recent ID/NI/bank verification probably linked the two. Current account dates from about 2023. Raise honestly in the follow-up: wasn't notified, ask eBay to confirm and reconsider; check whether the old account owed eBay any fees (they may offset).
- 09-12-2026: withdrew about £2,500 from Vinted; about £900 still pending. NatWest current about £2,800, which includes the friend's £999 (still owed to him). Cards: Amex £2,206.80 due 01-01-2027, NatWest CC about £2,785 (due date to check). Plan: pause LISA this payday, push the accommodation payment back, sell or return the remaining stock (returns refund straight onto the cards), pay statements in full by their due dates.
- 09-12-2026: agreed with the friend to pay his £999 when I can (he's fine with it). Still owed.
