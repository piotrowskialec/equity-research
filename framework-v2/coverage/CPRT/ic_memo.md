# Copart (CPRT): investment committee memo

*Prices at the 2026-12-24 close, $34.14. Written 2026-12-28. Amounts in $M unless noted; fiscal years end July 31. Research only, not advice: every expected return is an expectation, not a promise.*

Tags: `[FILING]` SEC document, `[DERIVED]` arithmetic on filed numbers, `[ASSUMPTION]` or `[ESTIMATE]` my judgment. Links are in [sources.md](sources.md). Tables are built by `ic_tables.py`; `ic_model.xlsx` holds the same model with live formulas.

> **Updated the same day by the [200,000-path model](../../../memos/cprt_mc_200k_fair_value.md):** median fair value $25.00. Its entry prices ($23.90, $22.50, $20.85) replace the ones below.

## Executive tear sheet

**Verdict: AVOID at $34.14. A great business, priced about 18% above what I think it is worth. Start buying at $27.**

| | |
|---|---|
| Probability-weighted DCF value | **$29.00** (Bear $17.19 at 30%, Base $29.65 at 45%, Bull $42.03 at 25%) |
| Blend of five methods | $30.15 (range $20.06 to $41.15) |
| Repo fair value card, 3-year model | $23.55 median, 14% chance the stock is worth more than its price: **OVERVALUED** |
| Return a year the price offers | 8.4% weighted, 8.5% in the Base case, against a 9% hurdle and a 9.8% cost of capital |
| Expected return to July 2031 | 6.7% a year, at exits of 15x, 18x and 21x owner earnings in Bear, Base and Bull |
| Loss if the Bear case is right | -49.6% to value |
| Entry prices | First third at $27, second at $25, last at $23.50 |
| Size | None now. 1.5% of the portfolio per tranche, 4.5% when full |
| What decides it | **Q3 FY2027 results, about late May 2027 `[ESTIMATE]`**: the first quarter in which the lost insurer should be out of the comparison |

**Why not buy.** The price needs 8.4% revenue growth for nine years *and* a margin back at 35%, or a 42.7% margin on Base growth. Copart grew 6.4% a year over the last three years, and its best margin in ten years was 42.2%.

**Why not walk away.** Copart has earned 27-37% on capital every year since FY2018, carries no net debt, and US insurance assignments without one lost customer grew 3.6%. On December 3 the stock closed at $27.77. The entry price is not fanciful.

**What your brief had wrong or missing**
1. **The $1,750M term loan is not in it.** Copart drew it in full on December 18, 2026 `[FILING]`. It adds the same amount of cash and debt, so value does not change today, but the "no debt" era is over.
2. **The two middle CEO strikes are $34.94 and $43.61**, not $35.03 and $43.78 `[FILING]`.
3. **-7.1% and +3.6% measure different things.** US insurance units *sold* fell 7.1%. Assignments *received* fell 5.6%, or rose 3.6% without the lost customer. The like-for-like gap is about 9 points.
4. **ACV cost about $1,954M, not $1.66B or $1.72B.** Copart also repaid $175.1M of ACV debt `[DERIVED]`.
5. **The share count on the 10-Q cover is stale.** 901.8M less 36.8M bought is 865.0M; the cover says 872.3M. The March 2026 cover lagged buybacks the same way, and the next balance sheet proved it. This memo still uses the higher count; the right one adds about 0.8% to value per share.

---

## Module 1: the business

### 1.1 How it makes money
Copart collects a wrecked car for an insurer, stores it, clears the title and auctions it online. It mostly sells as agent and keeps fees from both sides. When it buys the car itself, the whole sale price is revenue and the margin is thin.

| FY2026, $M | United States | International | Total |
|---|---|---|---|
| Service revenue | 3,388.3 | 581.2 | 3,969.5 |
| Vehicle sales | 419.1 | 277.5 | 696.7 |
| Vehicle share of revenue | 11.0% | 32.3% | 14.9% |
| Gross margin on vehicle sales | 6.7% | 18.8% | 11.5% |
| Service revenue less facility cost, % of service | 51.8% | 43.0% | 50.5% |
| Operating income | 1,419.0 | 233.6 | 1,652.6 |
| Operating margin | 37.3% | 27.2% | 35.4% |

*[FILING] / [DERIVED], FY2026 10-K. Service and vehicle costs follow the company's own lines.*

- **The mix explains the gap between regions.** Vehicle sales are 11% of US revenue and 32% abroad, and carry an 11.5% gross margin against 50.5% for services.
- **Working capital is light at home.** Group vehicle pooling costs are $130.3M and inventory $58.2M `[FILING]`. Buying cars abroad ties up more cash for each dollar of profit.
- **It still absorbs cash.** From FY2021 to FY2026 working capital and other items took $541.5M, or 22% of new revenue `[DERIVED]`. The model charges 20%.

### 1.2 The moat, tested
| Claim | Evidence | Judgment |
|---|---|---|
| Land nobody can copy | More than 21,000 acres (proxy), 286 facilities, land at $2,501M cost `[FILING]` | Real. New salvage yards near cities are hard to zone |
| Land is a floor under the price | See the table below | **False.** At replacement cost it covers 17-28% of the price |
| Storm capacity | Yards held ready for hurricanes; insurers value it | Real, but it costs margin in quiet years |
| Buyers | Overseas members bought 36.3% of US units and 43.3% of value (call) | The strongest part: more bidders raise prices for sellers |
| Local monopolies | [A student study](https://www.kenan-flagler.unc.edu/wp-content/uploads/2026/11/Equity_Team15_Universe_CPRT.pdf) finds an IAA yard within 25 miles of 74% of Copart yards (secondary source) | Weak. An insurer *can* switch, and one just did |

| 21,000 acres (proxy) at | Value $M | Per share | Share of price |
|---|---|---|---|
| $119K an acre: land at book, FY26 [DERIVED] | 2,501 | $2.83 | 8% |
| $250K an acre: low replacement cost [ESTIMATE] | 5,250 | $5.93 | 17% |
| $400K an acre: high replacement cost [ESTIMATE] | 8,400 | $9.49 | 28% |

Replacement cost per acre comes from broker material and is a wide estimate. The land raises the cost of entry for a third player. It does not protect today's price.

### 1.3 Structural or cyclical
| Driver | Latest | Reading |
|---|---|---|
| Total loss frequency | 23.3% year to date through October 2026, against 22.8% (call); 15.6% in 2015 | Structural tailwind, about 4% a year for ten years. Calendar Q3 was flat at 22.8% |
| Repair cost per claim | Above $5,900, +11.5% (call). The prior call said above $6,300, so the two calls use different bases | Pushes more cars to total loss |
| Used car prices | Manheim +0.6%; Copart's US insurance selling price +0.3% (call) | Neutral. A fall in used prices *raises* total losses but cuts fees |
| Claim frequency | -3.6% in calendar Q2, -3.4% in Q1 (call) | Partly cyclical: drivers dropping cover and raising deductibles. Partly crash avoidance |
| Uninsured drivers | About 15.4% in 2023 against 11.6% in 2019, per the Insurance Research Council as [reported by MoneyGeek](https://www.moneygeek.com/insurance/auto/uninsured-motorist-statistics/) (from a search summary, study not read) | Cyclical; should ease as premiums stop rising |
| Automatic braking | Cuts police-reported rear-end crashes by about half ([IIHS](https://www.iihs.org/news/detail/front-crash-prevention-slashes-police-reported-rear-end-crashes)) | Structural headwind that builds slowly: the average US car is 13 years old |

**How the model adds these up** `[ASSUMPTION]`:

| US insurance units, average a year FY28-36 | Miles driven | Crash frequency (ADAS, AVs) | Total loss frequency | Share | Units | TLF in 2036, from 23.3% |
|---|---|---|---|---|---|---|
| Bear | +0.50% | -2.00% | +1.25% | -0.25% | -0.50% | 26.1% |
| Base | +0.70% | -1.20% | +2.25% | +0.00% | +1.75% | 28.5% |
| Bull | +0.80% | -0.80% | +2.75% | +0.75% | +3.50% | 29.7% |

**Net effect of fewer crashes.** Cars that avoid crashes are dearer to repair when they do crash, so part of the lost volume returns as extra total losses. I assume 0.6: 1% fewer crashes means 0.6% fewer cars for Copart. No published study fixes this number, so here is the Base value across a range:

| Net elasticity: % of units lost per 1% fewer crashes | 1 point a year faster | 2 points | 3 points |
|---|---|---|---|
| 0.4 | $29.05 | $28.48 | $27.92 |
| 0.6 | $28.76 | $27.92 | $27.11 |
| 1.0 | $28.20 | $26.85 | $25.58 |

Even with crashes falling 3 points a year faster and no offset, the Base value drops by about $4. Driver-assistance technology is a slow leak, not the main risk.

### 1.4 Competition: one customer, and a price war's first shot
- **What happened.** On the September call the CEO said that, "with the exception of 1 single customer loss," US insurance assignments would be up 2.3%. In December the figure was +3.6%. Copart has not named the customer.
- **Who and when `[ESTIMATE]`.** The student report names Progressive, moving from about 75/25 to 90/10 in IAA's favour from January 2026. If so, the loss drops out of the comparison in early 2027. Copart has not confirmed it.
- **RB Global is winning volume, partly on price.** Its automotive lots rose 8.4% in Q3 2026, to 652,200. Its salvage take rate fell 40 basis points, about 30 of them from "commercial choices to add profitable volume" (its call). This is the first evidence of price competition in the duopoly.
- **Concentration.** Insurers supplied 79% of vehicles in FY2026 `[FILING]`. No customer passed 10% of revenue in FY2024-26 `[FILING]`, so the lost one was under that line.
- **Switching.** An insurer must move towing, titles and claims software. That slows a move but does not stop it. US insurance selling prices up about 9 points in two years, against less than 2 for Manheim (call), is Copart's best argument to stay.

**Conclusion:** pricing is disciplined but no longer untouched. Base assumes no share comes back and none leaves.

### 1.5 The side businesses
| Business | Evidence | View |
|---|---|---|
| Blue Car (banks, fleets, rental) | Units +20.9% in Q1 (call) | Good growth on existing yards. Revenue not disclosed |
| Purple Wave (farm and construction) | 80% owned; $15.4M minority interest `[FILING]` | Too small to matter |
| International | Service revenue +15.5%, insurance units +11.6% | The best growth asset, at a 26-28% margin |
| ACV (dealer-to-dealer online) | 829,276 units in 2025; a GAAP operating loss of $56.8M in the 12 months to June 2026 | Buys entry to a new market at a full price. See 2.5 |

---

## Module 2: the numbers

### 2.1 Table 1A: ten years
| Year | Revenue | Growth | Service / vehicle % | Gross margin | Op margin | Net margin | OCF | Capex | FCF | FCF / NI | Diluted shares (M) | NOPAT | Invested capital | ROIC | RONIAC (3-yr) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FY2017 | 1,448 | 14.2% | 89 / 11 | 43.6% | 31.9% | 27.2% | 492 | 172 | 320 | 81% | 948.1 | 413 | 1,522 | n/a | n/a |
| FY2018 | 1,806 | 24.7% | 87 / 13 | 42.2% | 32.4% | 23.1% | 535 | 288 | 247 | 59% | 967.5 | 434 | 1,706 | 26.9% | n/a |
| FY2019 | 2,042 | 13.1% | 86 / 14 | 44.0% | 35.1% | 29.0% | 647 | 374 | 273 | 46% | 961.8 | 601 | 1,993 | 32.5% | n/a |
| FY2020 | 2,206 | 8.0% | 88 / 12 | 45.7% | 37.0% | 31.7% | 918 | 592 | 326 | 47% | 954.6 | 713 | 2,409 | 32.4% | 33.8% |
| FY2021 | 2,693 | 22.1% | 85 / 15 | 49.9% | 42.2% | 34.8% | 991 | 463 | 528 | 56% | 961.2 | 949 | 2,879 | 35.9% | 43.9% |
| FY2022 | 3,501 | 30.0% | 81 / 19 | 45.9% | 39.3% | 31.1% | 1,177 | 337 | 839 | 77% | 964.6 | 1,118 | 3,243 | 36.5% | 41.3% |
| FY2023 | 3,870 | 10.5% | 83 / 17 | 44.9% | 38.4% | 32.0% | 1,364 | 517 | 848 | 68% | 966.6 | 1,184 | 3,634 | 34.4% | 38.4% |
| FY2024 | 4,237 | 9.5% | 84 / 16 | 45.0% | 37.1% | 32.2% | 1,473 | 511 | 962 | 71% | 974.8 | 1,249 | 4,102 | 32.3% | 24.6% |
| FY2025 | 4,647 | 9.7% | 85 / 15 | 45.2% | 36.5% | 33.4% | 1,800 | 569 | 1,231 | 79% | 977.6 | 1,386 | 4,398 | 32.6% | 23.2% |
| FY2026 | 4,666 | 0.4% | 85 / 15 | 44.7% | 35.4% | 31.8% | 1,604 | 337 | 1,267 | 85% | 956.9 | 1,333 | 4,607 | 29.6% | 15.4% |

*[FILING] for reported lines, FY2017-FY2026 10-Ks; the rest [DERIVED]. Share counts are on today's split basis. FY2017 gross margin adds back a $19.4M impairment.*

- **NOPAT** = operating income x (1 - tax expense / pretax income).
- **Invested capital** = equity + debt - cash - held-to-maturity securities. **ROIC** = NOPAT / average invested capital.
- **RONIAC** = change in NOPAT over three years / change in invested capital over the same three years.

**What it says.** Copart's return on *new* capital fell from 44% to 15% as volume stalled after a building spree. Over nine years it is 29.8%. FY2026's $1.27B of free cash flow was flattered by capex falling to $337M from $569M.

### 2.2 Table 1B: the Q1 FY2027 margin break
| $M | Q1 FY27 | Q1 FY26 | Change |
|---|---|---|---|
| Revenue | 1,210.9 | 1,155.0 | 4.8% |
|   Service | 1,020.9 | 991.8 | 2.9% |
|   Vehicle sales | 190.1 | 163.2 | 16.5% |
| Facility operations | 531.3 | 476.5 | 11.5% |
| Cost of vehicle sales | 177.7 | 141.5 | 25.6% |
| Gross profit | 502.0 | 537.0 | -6.5% |
| G&A | 137.5 | 106.3 | 29.4% |
| Operating income | 364.4 | 430.7 | -15.4% |
| Net income to Copart | 327.0 | 403.7 | -19.0% |
| Diluted EPS ($) | 0.35 | 0.41 | -14.6% |
| Operating cash flow | 428.1 | 535.3 | -20.0% |
| Capex | 89.5 | 108.0 | -17.2% |
| US revenue | 977.0 | 952.6 | 2.6% |
| US facility operations | 442.6 | 398.5 | 11.1% |
| US G&A | 118.9 | 89.2 | 33.3% |
| US operating income | 303.6 | 375.0 | -19.0% |
| International revenue | 233.9 | 202.4 | 15.6% |
| International facility operations | 88.7 | 78.0 | 13.7% |
| International operating income | 60.8 | 55.7 | 9.1% |
| Group operating margin | 30.1% | 37.3% | -719 bps |
| US operating margin | 31.1% | 39.4% | -828 bps |
| US margin without ACV and its one-time costs | 34.0% | 39.4% | -532 bps |
| International operating margin | 26.0% | 27.5% | -154 bps |
| US margin on vehicles bought and resold | 1.5% | 7.3% | -581 bps |
| International margin on vehicles | 13.9% | 22.0% | -809 bps |

*[FILING] / [DERIVED]. The margin without ACV removes ACV's $31.8M of revenue and $0.9M loss, and $17.3M of one-time deal costs.*

**Where the 8.3-point US drop came from**

| Cause | Points | Lasting? |
|---|---|---|
| One-time ACV costs, $17.3M, and ACV's thin margin | about 3.0 | No for the costs. Yes for the mix |
| Fees down with units while site costs rose | about 4.6 | Partly. Management says the core US cost base rose only 2%, and expects improvement over two to four quarters |
| Vehicles bought and resold: 1.5% margin against 7.3% | about 0.6 | Cyclical |
| Core overhead | about 0.1 | Mostly fixed cost |

*Split [DERIVED] from segment lines and call remarks; approximate.*

Cost per unit rose 12.9% (call). That mixes ACV's costs with fixed costs spread over fewer cars. **I treat the core drop as slow to heal, not permanent:** Base wins back the FY2026 US margin of 37.3% only in FY2031.

### 2.3 Capital structure to December 28, 2026
| $M | Oct 31, 2026 | Buybacks Nov 1 - Dec 8 | Term loan Dec 18 | Other claims | Pro forma Dec 28 |
|---|---|---|---|---|---|
| Cash incl. restricted + T-bills | 2,252.0 | -1,165.8 | 1,750.0 |  | 2,836.2 |
| Debt | 0.0 |  | -1,750.0 |  | -1,750.0 |
| Buyback excise tax payable [DERIVED] |  |  |  | -18.9 | -18.9 |
| Minority interest (Purple Wave) |  |  |  | -15.4 | -15.4 |
| **Net cash for the bridge** | 2,252.0 | -1,165.8 | 0.0 | -34.3 | **1,051.9** |
| Shares outstanding (M) | 901.785 | -36.776 |  | +7.253 unexplained | **872.262** |

| Current enterprise value | $M |
|---|---|
| Basic market value: $34.14 x 872.262M | 29,779.0 |
| Dilution at $34.14: 12.56M shares | 428.8 |
| Diluted equity value | 30,207.9 |
| Less net cash | -1,051.9 |
| **Enterprise value** | **29,155.9** |

- **Cash outflow for ACV: two filed numbers.** The release said $1,662.1M and the 10-Q $1,717.4M. The $55.3M difference sits in operating cash flow, which moved from $372.8M to $428.1M. Total cash is the same. The 10-Q governs.
- **Q2 cash flow is not in the bridge.** It sits in the forecast, which starts November 1, so nothing is counted twice.
- **Leases** ($134.9M) stay in operating cost. **Letters of credit** ($16.3M) are not debt.
- **Interest.** The loan costs SOFR plus 1.00-1.25%. Held as cash, $1,750M loses about 1 point a year, or $17M `[ESTIMATE]`. It only makes sense if it is spent.

### 2.4 The CEO option
Jay Adair received 20M options on October 14, 2026: four blocks of 5M at $26.27, $34.94, $43.61 and $52.54 (100%, 133%, 166% and 200% of the price). They vest after five years, run for ten, and shares from exercise must be held to the end of the term `[FILING]`. The proxy ends the term on October 13, 2036; the Form 4 says December 1, 2036.

Net new shares = 5M x (1 - strike / price), for each block in the money.

| Share price | $26.27 tranche | $34.94 | $43.61 | $52.54 | Net new shares (M) | Dilution | Cost per share |
|---|---|---|---|---|---|---|---|
| Price today, $34.14 | 1.15 | 0.00 | 0.00 | 0.00 | 1.15 | 0.13% | $0.04 |
| Base DCF value, $29.65 | 0.57 | 0.00 | 0.00 | 0.00 | 0.57 | 0.06% | $0.02 |
| Bull DCF value, $42.03 | 1.87 | 0.84 | 0.00 | 0.00 | 2.72 | 0.31% | $0.13 |
| Double today's price, $68.28 | 3.08 | 2.44 | 1.81 | 1.15 | 8.48 | 0.95% | $0.64 |

- **The headline overstates the cost.** Even at $68, dilution is under 1%. The most it can ever reach is 2.3%.
- **The options are worth more than the table shows.** With ten years to run, a Black-Scholes value at 30% volatility is about $331M today, or $0.38 a share `[ESTIMATE]`. The proxy put the grant-date value near $209M.
- **No double count.** The model charges the option through dilution and leaves its expense, about $41.8M a year, out of the cash flows. All other stock pay is an expense.

### 2.5 ACV: forensic check
| Item | Amount | Source |
|---|---|---|
| Price, all forms of payment | $1,849.7M, or $10.50 a share, a 45% premium | 10-Q; release |
| Less cash bought, plus debt repaid | -$70.4M, +$175.1M | 10-Q |
| **True cost** | **$1,954.4M** | [DERIVED] |
| Multiple of 2026 revenue guidance (midpoint $850M) | 2.3x | [DERIVED] |
| Multiple of 2026 adjusted EBITDA guidance ($75M midpoint, **non-GAAP**, before about $63M of stock pay) | about 26x | [DERIVED] |
| GAAP operating result, 12 months to June 2026 | -$56.8M, including an $18.7M loan loss (Tricolor) | ACV filings |
| Goodwill and intangibles | $1,903.8M, 97% of the cost | 10-Q |

**The accretion claim is hard to square with GAAP.** Management says earnings-neutral in the first full year and accretive in FY2028. ACV must cover $87M of lost interest (4.46% on the cost) and about $74M of new amortization `[DERIVED]`. That needs a 17.5% operating margin on FY2028 revenue. My Base has 4%, which costs about $0.11 a share. Without the amortization the bar is 9.4%, which is at least conceivable. **Ask which measure management means.**

| Case | FY28 revenue | FY28 margin | Return on cost FY28 | FY31 | FY36 | Value today | Value less cost 1,954 | Per share |
|---|---|---|---|---|---|---|---|---|
| Bear | 867 | 1.0% | 0.4% | 1.3% | 3.2% | 92 | -1,863 | $-2.10 |
| Base | 924 | 4.0% | 1.5% | 3.9% | 9.7% | 1,108 | -846 | $-0.96 |
| Bull | 976 | 7.0% | 2.8% | 7.0% | 18.3% | 2,492 | 538 | $0.61 |

*Return on cost = ACV NOPAT / 1,954. Value = the case's enterprise value with ACV less the value without it. Base and Bull margins include synergies; Copart gave no dollar figure.*

**ACV Capital (dealer inventory loans)**
- **Size and reserve.** Net loans are $225.5M with a $7.3M allowance, 3.15% of the total `[FILING]`.
- **Losses.** Write-offs without Tricolor ran at $6.4M in the first half of 2026. The allowance covers about seven months at that rate. These are short loans, so that is thin but workable.
- **Funding.** ACV paid 6.47-6.59% on its credit lines in June. Copart's money is cheaper, a real if small synergy.
- **Treatment.** I treat the loans as an *operating* asset. Their income is in ACV's margin and their growth is a cash cost, so they are not added to the bridge as well.
- **Credit risk.** Losing a quarter of the book would cost about $56M, or six cents a share. It is a warning light, not a threat to Copart.

**Effect on returns.** Invested capital rises from $4.6B to about $6,512M, and FY2027 ROIC falls to about 19.2% from 29.6%.

### 2.6 Owner earnings
Owner earnings = NOPAT + D&A - maintenance capex. Stock pay is already an expense in NOPAT, so it is not subtracted again. Copart does not disclose maintenance capex; I set it equal to D&A `[ESTIMATE]`.

| $M | FY2024 | FY2025 | FY2026 |
|---|---|---|---|
| NOPAT at the actual tax rate | 1,249 | 1,386 | 1,333 |
| + D&A | 190 | 216 | 229 |
| - Maintenance capex = D&A [ESTIMATE] | -190 | -216 | -229 |
| **Owner earnings (stock pay already expensed)** | 1,249 | 1,386 | 1,333 |
| Growth capex [DERIVED] | 321 | 353 | 108 |
| Per diluted share | $1.28 | $1.42 | $1.39 |

At the current enterprise value that is a 4.6% yield before growth. A 10-year Treasury pays 5.04%.

---

## Module 3: value, six ways

### 3.1 Operating model, FY2027-FY2036
| Input (FY27; then FY28 to FY36) | Bear | Base | Bull |
|---|---|---|---|
| US insurance units | -5.5%; -1.5% to 0.5% | -4.0%; 1.5% to 2.0% | -3.0%; 4.0% to 3.0% |
| US insurance revenue per unit | 1.5%; 1.5% to 2.0% | 1.8%; 3.0% to 3.0% | 2.2%; 4.0% to 3.5% |
| US non-insurance units | 3.5%; 3.0% to 2.0% | 5.0%; 5.5% to 3.0% | 6.0%; 8.0% to 5.0% |
| US non-insurance revenue per unit | 1.5% | 2.5% | 3.0% |
| US facility cost inflation per unit | 5.5%; 3.0% to 2.5% | 5.5%; 2.0% to 2.5% | 5.0%; 1.5% to 2.5% |
| US G&A growth | 2.5%; 3.0% | 1.5%; 3.5% | 1.0%; 4.0% |
| International units | 9.0%; 5.0% to 2.5% | 10.0%; 8.0% to 4.0% | 11.0%; 10.0% to 6.0% |
| International revenue per unit | 3.0%; 2.0% | 4.0%; 2.5% | 4.0%; 3.0% |
| ACV EBITA margin after stock pay | 0.0%; 1.0% to 7.0% | 1.0%; 4.0% to 16.0% | 2.0%; 7.0% to 23.0% |
| D&A, % of core revenue | 5.5% | 5.4% | 5.3% |
| ACV revenue FY27, $M; then growth | 660; 4% to 3% | 677; 8% to 5% | 690; 12% to 7% |
| Capex FY27, $M; then % of revenue | 345; 8.0% to 7.5% | 350; 9.0% to 8.5% | 355; 9.5% to 9.0% |

*All [ASSUMPTION], starting from Q1 FY2027 actuals.*

| Case | FY28E | FY31E | FY36E | Revenue CAGR FY26-36 | FY31 margin | FY36 margin | FY36 US margin | FY36 NOPAT | New-capital return FY28-36 |
|---|---|---|---|---|---|---|---|---|---|
| Bear | 5,666 | 6,115 | 7,057 | 4.2% | 25.9% | 25.2% | 28.7% | 1,405 | 14% |
| Base | 5,999 | 7,139 | 9,327 | 7.2% | 31.9% | 35.3% | 40.7% | 2,604 | 48% |
| Bull | 6,266 | 8,070 | 11,686 | 9.6% | 36.0% | 41.7% | 47.6% | 3,847 | 64% |

Two checks on the Base case. Its FY2036 US margin of 40.7% is below what Copart earned in FY2024 (41.2%) and FY2023 (42.9%). Its 48% return on new capital looks high because margins recover without new land; growth at a flat margin would earn far less.

### 3.2 Discounted cash flow
| Step | Value | Source |
|---|---|---|
| Risk-free, 10-year Treasury, 2026-12-24 | 5.04% | market data |
| Beta | 1.00 | [ASSUMPTION]: measured 24-month beta is -0.06 with no explanatory power; vendor 0.97 |
| Equity risk premium | 5.00% | Kroll, repo config |
| **Cost of equity** = 5.04% + 1.00 x 5.00% | 10.04% | [DERIVED] |
| Long-term cost of debt = 5.04% + 1.25% | 6.29% | [ASSUMPTION]; the term loan pays SOFR + 1.00-1.25% |
| After tax at 21% | 4.97% | [DERIVED] |
| Weights: equity 29,779 / debt 1,750 | 94.4% / 5.6% | [DERIVED], market values |
| **WACC** | **9.76%** | [DERIVED] |

- FCFF = EBITA x (1 - 21%) + D&A - capex - working capital - loan growth.
- EBITA is GAAP operating income before amortization of the intangibles bought with ACV and before the CEO option expense. The GAAP-basis figure is the last row below.
- Terminal value, growth method = NOPAT in FY2036 x (1 + g) x (1 - g / RONIC) / (WACC - g). Exit method = EV/EBITDA x FY2036 EBITDA. Each counts for half.

**Base case**

| $M | FY2027E | FY2028E | FY2029E | FY2030E | FY2031E | FY2032E | FY2033E | FY2034E | FY2035E | FY2036E |
|---|---|---|---|---|---|---|---|---|---|---|
| US insurance service | 2,649 | 2,769 | 2,897 | 3,033 | 3,176 | 3,329 | 3,491 | 3,663 | 3,846 | 4,040 |
| US non-insurance service (Blue Car, dealer, Purple Wave) | 729 | 789 | 850 | 914 | 980 | 1,047 | 1,115 | 1,185 | 1,254 | 1,324 |
| US vehicle sales | 461 | 475 | 489 | 504 | 519 | 534 | 551 | 567 | 584 | 602 |
| International | 956 | 1,042 | 1,132 | 1,227 | 1,325 | 1,427 | 1,531 | 1,638 | 1,746 | 1,854 |
| ACV | 677 | 924 | 994 | 1,066 | 1,139 | 1,213 | 1,288 | 1,362 | 1,435 | 1,507 |
| **Revenue** | 5,473 | 5,999 | 6,363 | 6,743 | 7,139 | 7,550 | 7,976 | 8,414 | 8,865 | 9,327 |
| Growth | 17.3% | 9.6% | 6.1% | 6.0% | 5.9% | 5.8% | 5.6% | 5.5% | 5.4% | 5.2% |
| US EBITA (without ACV) | 1,328 | 1,437 | 1,541 | 1,651 | 1,766 | 1,888 | 2,014 | 2,147 | 2,285 | 2,430 |
|   margin | 34.6% | 35.6% | 36.4% | 37.1% | 37.8% | 38.4% | 39.1% | 39.7% | 40.2% | 40.7% |
| International EBITA | 269 | 303 | 339 | 377 | 417 | 458 | 499 | 542 | 584 | 626 |
|   margin | 28.1% | 29.1% | 29.9% | 30.7% | 31.4% | 32.1% | 32.6% | 33.1% | 33.5% | 33.7% |
| ACV EBITA | 7 | 37 | 55 | 75 | 97 | 121 | 148 | 177 | 208 | 241 |
|   margin | 1.0% | 4.0% | 5.5% | 7.0% | 8.5% | 10.0% | 11.5% | 13.0% | 14.5% | 16.0% |
| **EBITA after stock pay** | 1,586 | 1,776 | 1,935 | 2,103 | 2,280 | 2,466 | 2,662 | 2,866 | 3,078 | 3,297 |
|   margin | 29.0% | 29.6% | 30.4% | 31.2% | 31.9% | 32.7% | 33.4% | 34.1% | 34.7% | 35.3% |
| Tax at 21% | -333 | -373 | -406 | -442 | -479 | -518 | -559 | -602 | -646 | -692 |
| **NOPAT** | 1,253 | 1,403 | 1,528 | 1,661 | 1,801 | 1,949 | 2,103 | 2,264 | 2,431 | 2,604 |
| + D&A (without ACV intangibles) | 289 | 316 | 335 | 355 | 375 | 397 | 419 | 442 | 466 | 490 |
| - Capex | -350 | -540 | -569 | -598 | -629 | -661 | -693 | -726 | -759 | -793 |
| - Working capital | -26 | -56 | -59 | -62 | -65 | -67 | -70 | -73 | -76 | -78 |
| - ACV Capital loan growth | -0 | -18 | -19 | -19 | -19 | -20 | -20 | -20 | -19 | -19 |
| **FCFF** | 1,167 | 1,105 | 1,217 | 1,336 | 1,463 | 1,598 | 1,739 | 1,888 | 2,043 | 2,205 |
| Counted in the DCF | 875 | 1,105 | 1,217 | 1,336 | 1,463 | 1,598 | 1,739 | 1,888 | 2,043 | 2,205 |
| Years to midpoint | 0.29 | 1.09 | 2.09 | 3.09 | 4.09 | 5.09 | 6.09 | 7.09 | 8.09 | 9.09 |
| Discount factor | 0.9730 | 0.9036 | 0.8232 | 0.7500 | 0.6834 | 0.6226 | 0.5672 | 0.5168 | 0.4709 | 0.4290 |
| Present value | 851 | 999 | 1,002 | 1,002 | 1,000 | 995 | 987 | 976 | 962 | 946 |
| Reported-style operating income (GAAP basis) | 1,500 | 1,660 | 1,819 | 1,987 | 2,164 | 2,392 | 2,588 | 2,825 | 3,037 | 3,256 |

*FY2027 counts nine of twelve months, because the balance sheet is dated October 31.*

| $M | Bear | Base | Bull |
|---|---|---|---|
| Probability | 30% | 45% | 25% |
| PV of ten years of FCFF | 7,091 | 9,719 | 12,251 |
| Terminal growth g / return on new capital | 2.5% / 13% | 3.0% / 20% | 3.5% / 25% |
| Reinvestment g / RONIC | 19.2% | 15.0% | 14.0% |
| Terminal value, growth method | 16,020 | 33,736 | 54,716 |
| Terminal value, exit multiple | 17,238 (8.0x EBITDA) | 39,760 (10.5x EBITDA) | 60,209 (11.0x EBITDA) |
| PV of terminal value (half each) | 6,966 | 15,377 | 24,064 |
| **Enterprise value** | 14,056 | 25,096 | 36,315 |
| + Net cash | 1,052 | 1,052 | 1,052 |
| **Equity value** | 15,108 | 26,148 | 37,367 |
| Shares outstanding (M) | 872.3 | 872.3 | 872.3 |
| + Dilution at this value, CEO tranches included (M) | 6.5 | 9.8 | 16.9 |
| **Value per share** | **$17.19** | **$29.65** | **$42.03** |
|   growth method alone | $17.09 | $28.64 | $41.38 |
|   exit multiple alone | $17.30 | $30.65 | $42.68 |
| Margin of safety, (value - price) / value | -98.6% | -15.2% | 18.8% |
| Return a year at $34.14 if this case comes true | 5.0% | 8.5% | 11.8% |

**Probability-weighted value: 30% x $17.19 + 45% x $29.65 + 25% x $42.03 = $29.00.** Margin of safety: -17.7%.

At a 9% discount rate, your hurdle, the weighted value is $31.57 and the Base value $32.22. Both are still below the price.

### 3.3 Reverse DCF: what $34.14 already assumes
| At $34.14 and 9.8%, the market needs | Solved | Base case | History |
|---|---|---|---|
| Revenue growth FY27E-36E, with Base margin 35.3% in FY36 | 8.4% | 6.1% | 13.9% FY17-26; 6.4% FY23-26 |
| Revenue growth, if the margin never recovers from 29.0% | 10.8% | 6.1% | same |
| FY36 operating margin, with Base growth of 6.1% | 42.7% | 35.3% | peak 42.2% FY21, 35.4% FY26 (before ACV) |
| FCFF growth FY27E-36E (first row's path) | 9.7% | 7.3% | 16.5% FY17-26 (reported FCF) |

**The market is pricing a full recovery and then some.** It is not absurd, but there is nothing left over for being wrong.

### 3.4 Sum of the parts
| $M | Low | Mid | High |
|---|---|---|---|
| US salvage, Blue Car and Purple Wave: FY27E EBITA 1,328 | 18,593 (14x) | 22,577 (17x) | 26,562 (20x) |
| International: FY27E EBITA 269 | 3,495 (13x) | 4,571 (17x) | 5,646 (21x) |
| ACV | 92 (Bear DCF) | 1,108 (Base DCF) | 1,954 (cost) |
| Corporate overhead and stock pay | inside segment G&A | inside segment G&A | inside segment G&A |
| Net cash | 1,052 | 1,052 | 1,052 |
| Equity value | 23,232 | 29,308 | 35,214 |
| **Per share** | **$26.42** | **$33.14** | **$39.66** |

Segment multiples are `[ASSUMPTION]`, set below RB Global's 23.0x EV/EBIT and around Copart's own 19.1x. Purple Wave sits in the US line because its results are not disclosed. Land is already inside the US value, so it is not added. The middle case is above the DCF because buyers pay more for Copart-like earnings than a 9.8% return allows.

### 3.5 Owner earnings and five-year returns
| Case: owner earnings $M / shares M / per share | FY2027E | FY2028E | FY2029E | FY2030E | FY2031E |
|---|---|---|---|---|---|
| Bear | 1,193 / 810 / $1.47 | 1,213 / 783 / $1.55 | 1,221 / 758 / $1.61 | 1,233 / 735 / $1.68 | 1,250 / 713 / $1.75 |
| Base | 1,253 / 809 / $1.55 | 1,403 / 780 / $1.80 | 1,528 / 751 / $2.04 | 1,661 / 721 / $2.30 | 1,801 / 690 / $2.61 |
| Bull | 1,305 / 808 / $1.61 | 1,561 / 777 / $2.01 | 1,787 / 744 / $2.40 | 2,031 / 708 / $2.87 | 2,292 / 670 / $3.42 |

*All free cash flow buys back shares at a price rising 8% a year from $34.14. The $1,750M loan is spent on buybacks in FY2027 and stays outstanding.*

Yearly return to July 31, 2031 (4.6 years), with the exit price a share:

| Case | FY31E owner earnings a share | 15x | 18x | 21x | 24x | 27x |
|---|---|---|---|---|---|---|
| Bear | $1.75 | -6.3% ($25.34) | -2.4% ($30.60) | 1.1% ($35.86) | 4.1% ($41.13) | 6.9% ($46.39) |
| Base | $2.61 | 2.4% ($38.12) | 6.7% ($45.95) | 10.4% ($53.78) | 13.7% ($61.60) | 16.7% ($69.43) |
| Bull | $3.42 | 8.8% ($50.26) | 13.3% ($60.52) | 17.2% ($70.78) | 20.7% ($81.04) | 23.9% ($91.29) |

*Exit price = (multiple x owner earnings - net debt) / shares. Owner earnings are before interest.*

- Today's multiple on this measure is 21.9x.
- The DCF itself supports only 12.2x, 17.2x and 20.6x in 2031 for Bear, Base and Bull.
- **Base needs 19.8x at the exit to earn 9%.** If the multiple holds, Base beats your hurdle. If it drifts to what growth justifies, it does not. This is the strongest argument against my verdict.

### 3.6 Relative value and history
| Company | EV/Sales | EV/EBITDA | EV/EBIT | P/E | P/FCF | Op margin | ROIC | 3-yr sales growth |
|---|---|---|---|---|---|---|---|---|
| **Copart** (own math, ACV included) | 5.3x | 16.1x | 19.1x | 23.9x | 25.6x | 27.9% | 29.6% | 6.4% |
| RB Global (RBA) | 3.8x | 14.2x | 23.0x | 34.1x | 26.7x | 16.6% | 6.1% | 17.7% |
| OPENLANE (OPLN) | 2.2x | 13.7x | 18.6x | 22.4x | 11.7x | 11.9% | 11.5% | 8.5% |
| CarMax (KMX) | 0.9x | 29.7x | n/m | 27.3x | 22.5x | 1.7% | 1.3% | 2.3% |
| Verisk (VRSK) | 9.9x | 19.0x | 22.7x | 31.5x | 25.1x | 43.9% | 26.8% | 6.4% |
| Cintas (CTAS) | 8.0x | 28.9x | 34.4x | 44.1x | 44.6x | 23.4% | 27.7% | 8.7% |
| O'Reilly (ORLY) | 4.2x | 18.5x | 21.1x | 26.5x | 34.2x | 19.8% | 38.2% | 6.7% |

*Peers: MetricDuck at 2026-12-24, a vendor cross-check. Copart: my math with ACV included. Its P/E (23.9x) uses earnings without the interest on cash since spent; on reported earnings it is 21.2x. CarMax's EV includes customer loans. Consensus estimates were not available, so there are no forward multiples.*

| Peer multiple applied to Copart's last 12 months | Value per share |
|---|---|
| Direct auction peers, EV/EBITDA 13.9x | $29.85 |
| Quality compounders, median EV/EBITDA 19.0x | $40.00 |
| Direct auction peers, P/E 28.3x | $40.42 |
| All five peers, median P/FCF 26.7x | $35.61 |

| Trailing multiple | Now, $34.14 | 10-yr low | 5-yr median | 10-yr median | 10-yr high | 5-yr percentile | 10-yr percentile |
|---|---|---|---|---|---|---|---|
| P/E | 21.2x | 16.6x | 29.3x | 29.9x | 39.9x | 16% | 15% |
| EV/EBITDA | 16.1x | 13.7x | 21.5x | 21.1x | 30.5x | 16% | 15% |
| P/FCF | 25.6x | 21.3x | 43.3x | 47.6x | 156.2x | 16% | 15% |

*39 fiscal quarter-ends, January 2017 to October 2026, vendor data; October 2022 is left out because a stock split distorted it.*

The stock is cheap against its own history, in the bottom sixth. But most of that history had Treasury yields far below today's 5% and revenue growing at 10% or more. It is down 46.5% from its $63.84 peak close on May 16, 2025. **Nearly all of that fall was the multiple:** P/E went from 39.9x in April 2025 to 21.2x now. Earnings of the last 12 months are 9% below FY2025.

### 3.7 Sensitivities and tail shocks
Base value, WACC against terminal growth, both terminal methods:

| WACC \ terminal growth | 2.0% | 2.5% | 3.0% | 3.5% | 4.0% |
|---|---|---|---|---|---|
| 8.8% | $32.06 | $32.56 | $33.15 | $33.84 | $34.68 |
| 9.3% | $30.42 | $30.82 | $31.29 | $31.83 | $32.47 |
| 9.8% | $28.95 | $29.28 | $29.65 | $30.07 | $30.57 |
| 10.3% | $27.62 | $27.89 | $28.18 | $28.52 | $28.92 |
| 10.8% | $26.41 | $26.63 | $26.87 | $27.14 | $27.46 |

The same with the growth method alone:

| WACC \ terminal growth | 2.0% | 2.5% | 3.0% | 3.5% | 4.0% |
|---|---|---|---|---|---|
| 8.8% | $31.35 | $32.35 | $33.53 | $34.92 | $36.58 |
| 9.3% | $29.16 | $29.96 | $30.89 | $31.97 | $33.25 |
| 9.8% | $27.26 | $27.91 | $28.64 | $29.50 | $30.49 |
| 10.3% | $25.58 | $26.12 | $26.71 | $27.39 | $28.18 |
| 10.8% | $24.07 | $24.52 | $25.01 | $25.57 | $26.20 |

Base value, revenue growth against the FY2036 margin:

| Revenue growth FY27-36 \ FY36 margin | 28% | 31% | 34% | 37% | 40% |
|---|---|---|---|---|---|
| 2% | $19.05 | $20.49 | $21.93 | $23.36 | $24.79 |
| 4% | $21.59 | $23.27 | $24.95 | $26.61 | $28.24 |
| 6% | $24.51 | $26.45 | $28.36 | $30.27 | $32.17 |
| 8% | $27.81 | $30.03 | $32.25 | $34.47 | $36.69 |
| 10% | $31.55 | $34.13 | $36.71 | $39.28 | $41.85 |

| Shock to the Base case | Value per share | Change | vs $34.14 |
|---|---|---|---|
| Base case, no shock | $29.65 |  | -13% |
| 1. A second top-5 US insurer leaves (-12% of US insurance units in FY28, half the site cost stays) [ASSUMPTION] | $26.58 | -10.3% | -22% |
| 2. ACV fails: no value after FY27, 25% loss on dealer loans, $150M wind-down [ASSUMPTION] | $28.19 | -4.9% | -17% |
| 3a. 15% fewer US collisions over FY28-32, 40% offset by more total losses | $27.95 | -5.7% | -18% |
| 3b. The same with no offset at all | $26.82 | -9.5% | -21% |
| All three together (3b) | $22.55 | -23.9% | -34% |

**Losing a second big insurer hurts most.** No single shock takes the Base value below $26. All three together give $22.55, still above the Bear case, which assumes slow erosion everywhere for ten years.

### 3.8 Self-audit, run before the verdict
| Check | Result |
|---|---|
| Units and signs | Pass. The Excel workbook recalculates all three cases from formulas and matches Python to the cent |
| Balance sheet tie-out | Pass for cash and debt. The 7.3M share gap is explained (tear sheet, point 5) |
| Stock pay counted once | Pass. Ordinary stock pay is an expense. Awards already granted are dilution. The CEO option is dilution only |
| ACV Capital loans | Pass. Operating asset, not added to the bridge |
| GAAP and non-GAAP kept apart | Pass. One non-GAAP figure (ACV's adjusted EBITDA) is used, labelled, and only for the deal multiple |
| Terminal value | Pass, see below |

| Check | Bear | Base | Bull |
|---|---|---|---|
| Terminal value share of EV (flag above 70%) | 49.6% | 61.3% | 66.3% |
| Growth method implies EV/EBITDA | 7.4x | 8.9x | 10.0x |
| Growth method implies EV/NOPAT | 11.4x | 13.0x | 14.2x |
| Exit multiple implies EV/NOPAT | 12.3x | 15.3x | 15.6x |
| Growth forever the exit multiple needs (ceiling 4.5%) | 3.7% | 4.4% | 4.2% |

The first run failed two checks. I changed the inputs, and both changes *lowered* value: working capital (from 2% to 20% of new revenue) and the Bull exit multiple (from 13x to 11x, because 13x needs 5.3% growth forever). Both are logged in `sources.md`.

---

## Module 4: people and capital

### 4.1 Report card
| Decision | Facts | Grade |
|---|---|---|
| Buybacks | FY2026: $1,632.5M at $37.59. Q1: $719.6M at $28.34. November 1 to December 8: $1,165.8M at $31.70. Together $3,518M at $33.31, 15% above my value | **C+.** Right tool, mostly wrong price. Q1 was well bought |
| ACV | $1,954M for a business losing money under GAAP. Base value $1,108M | **C-.** The logic is sound, the price is not. The same money would have bought about 57M shares at today's price, 6.5% of the company |
| Term loan | $1,750M, unsecured, prepayable, about 1x EBITDA | **B.** Cheap and safe. The filing gives no use beyond "general corporate purposes" |
| Building less | Capex $337M, down from $569M | **B+.** Sensible with yards underused |
| **Overall** | From $4.5B of cash and no debt to about $1.1B net in five months | **C+** |

### 4.2 Governance
- **The vote was close.** 398.8M for and 315.9M against, 55.8% of votes cast `[FILING]`. Directors and officers hold about 80.0M shares. If all of them voted yes, other holders split almost evenly, 50.2% to 49.8% `[ESTIMATE]`.
- **What is good.** Options are his only pay for ten years, half of them pay nothing until the stock tops $43.61, and he must hold the shares.
- **What is not.**
  - The first block was struck at $26.27, within about 2% of the 52-week low of $25.72, and before $1.17B of further buybacks.
  - Options reward volatility and share-price gains, not return on capital.
  - FY2026 operating income missed its target by 15% ($1.65B against $1.95B), yet the CFO's bonus on that measure still paid 96%.
  - Former CEO Jeff Liaw left on July 31, 2026, and the price hurdles on his options were removed.
  - The founder has a waiver to pledge up to 20% of his shares.
- **Regulators.** The Justice Department closed its money-laundering inquiry with no action `[FILING]`. I found no finding of deceptive practice in the last three years. The UK competition authority fined Copart GBP 2.5M in December 2023 over a merger order, and a private class action is pending. The name is eligible.

### 4.3 Pre-mortem: December 2029, and CPRT has trailed the S&P 500 by 40%
If the index earned 8% a year, that is a stock near $26.

| What went wrong | Rebuttal or concession |
|---|---|
| "The duopoly became a price war. RB Global kept cutting fees and a second insurer left." | **Partly conceded.** RB Global's take rate is already falling. Allstate, GEICO and State Farm still send Copart much of their volume (secondary source), and the sale price matters more to them than the fee (my inference). This is the main risk: about $3 a share per large insurer |
| "Margins never came back. Cost per car was structural." | **Conceded as possible.** If the margin stays at 29%, the price needs 10.8% growth. This is why I want proof before paying up |
| "ACV was a $2B distraction." | **Conceded.** Base already writes off $846M of it. A total failure costs another $1.45 |
| "Crash avoidance ate the volume." | **Refuted for 2029.** The car fleet turns over too slowly. A 15% drop in crashes costs $2 to $3 a share |
| "They borrowed to buy back stock above its value." | **Conceded in kind, small in size.** Spending $1,750M at $34 against a $29 value loses about $0.32 a share |
| "The multiple fell to 15x as growth slowed." | **Conceded. The likeliest path of all.** Base at 15x earns 2.4% a year |

---

## Module 5: verdict

### 5.1 Football field
| Method | Low | Middle | High | Weight | $0 to $60 (O = middle, \| = price) |
|---|---|---|---|---|---|
| DCF, 10 years (Bear / weighted / Bull) | $17.19 | $29.00 | $42.03 | 35% | `...........========O===\|=====............` |
| Framework 3-year model (P10 / median / P90) | $15.24 | $23.55 | $36.40 | 20% | `..........======O======\|=................` |
| Sum of the parts (Low / Mid / High) | $26.42 | $33.14 | $39.66 | 15% | `..................====O\|===..............` |
| Owner earnings, 5 years, at the 9% hurdle (Bear 15x / Base 18x / Bull 21x) | $17.06 | $30.94 | $47.66 | 15% | `...........==========O=\|=========........` |
| Peer multiples (low / median / high) | $29.85 | $37.81 | $40.42 | 15% | `....................===\|=O==.............` |
| Reverse DCF |  | $34.14 |  | check | price by construction |
| Land at replacement cost (floor) | $5.93 | $7.71 | $9.49 | floor | `....=O=................\|.................` |
| **Blend** | $20.06 | **$30.15** | $41.15 | 100% | `.............=======O==\|====.............` |

*Weights [ASSUMPTION]: most on cash flows, least on what others pay. "Middle" for the DCF is the probability-weighted value.*

### 5.2 Decision: AVOID at $34.14
| Price | Weighted return a year | Base case | Bear case | Loss to the Bear value |
|---|---|---|---|---|
| $34.14 | 8.4% | 8.5% | 5.0% | -50% |
| $30.00 | 9.4% | 9.6% | 5.5% | -43% |
| $27.00 | 10.5% | 10.7% | 6.1% | -36% |
| $25.00 | 11.3% | 11.6% | 6.5% | -31% |
| $23.50 | 12.0% | 12.3% | 6.9% | -27% |

| Tranche | Price | Also needed |
|---|---|---|
| First, 1.5% | $27 or less | Nothing broken: assignments without the lost customer still growing |
| Second, 1.5% | $25 or less | US margin without ACV at 34% or better |
| Third, 1.5% | $23.50 or less, near the 3-year model's median | No second insurer lost |

**If the price does not come to you,** the other way in is better facts. US insurance units growing 3% or more after the lap, with the US margin back above 37%, would move weight from Bear to Bull. At 15% / 45% / 40% the value is $32.73: a fair price then, still not a bargain.

**A stricter view.** The repo's own rule calls a stock undervalued only when 75% of simulated values beat the price. For Copart that is about $18. My tranches start higher because the 10-year model credits returns that a 3-year model cannot see. If you prefer the stricter rule, wait.

**Weakest inputs:** the exit multiple, then the FY2036 US margin. Neither can be looked up. They are judgments.

### 5.3 Dashboard
| # | Measure | Now | Bull confirmed | Kill switch |
|---|---|---|---|---|
| 1 | US insurance assignments without the lost customer | +3.6% | Above 4%, two quarters running | Below 0% |
| 2 | US insurance units, reported | -7.1% | Above +3% by Q4 FY27 | Below -2% after the lap |
| 3 | US margin without ACV and one-time costs | 34.0% | Above 37% | Below 32%, two quarters |
| 4 | Operating cost per unit | +12.9% | Below 3% | Above 6% after Q3 FY27 |
| 5 | Total loss frequency, trailing year | about 23.3% | Above 24% | Below 22.5% |
| 6 | RB Global: salvage take rate and lots | -40 bps; +8.4% | Take rate steady, lots under +4% | Another -40 bps with lots above +8% |
| 7 | ACV margin after stock pay, before deal amortization | about break-even | Above 7% in FY28 | Below 2% in FY28 |
| 8 | ACV Capital yearly write-offs / loans | about 7% `[ESTIMATE]` | Below 4% | Above 10% |
| 9 | International service growth | +15.5% | Above 12% | Below 5% |
| 10 | Net debt and buyback price | Net cash $1.1B; $31.70 | Buying under $28 | Net debt above 1.5x EBITDA, or large buying above $38 |

### 5.4 Dates that decide it `[ESTIMATE]` unless filed
| Date | Event | Why it matters |
|---|---|---|
| About February 18, 2027 | Q2 FY2027 results | First full ACV quarter; what the loan was used for; the share count settles |
| **About late May 2027** | **Q3 FY2027 results** | First quarter with the lost insurer out of the comparison. **This decides the thesis** |
| September 2027 | FY2027 results and 10-K | Full-year cost per car; first goodwill test for ACV |
| December 18, 2029 | Term loan matures `[FILING]` | Refinance or repay |

### 5.5 What I could not verify
- The lost customer's name and start date, IAA's true share, and carrier splits: secondary sources only.
- Call figures come from machine transcripts. I read the September call only in part.
- Blue Car, Purple Wave and US insurance revenue are not disclosed. I split US service revenue 80/20 between insurance and the rest.
- Consensus estimates: not available on my data plan.
- Total loss frequency and severity are third-party data quoted by management.
