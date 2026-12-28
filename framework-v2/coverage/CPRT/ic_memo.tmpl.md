# Copart (CPRT): investment committee memo

*Prices at the 2026-12-24 close, $34.14. Written 2026-12-28. Amounts in $M unless noted; fiscal years end July 31. Research only, not advice: every expected return is an expectation, not a promise.*

Tags: `[FILING]` SEC document, `[DERIVED]` arithmetic on filed numbers, `[ASSUMPTION]` or `[ESTIMATE]` my judgment. Links are in [sources.md](sources.md). Tables are built by `ic_tables.py`; `ic_model.xlsx` holds the same model with live formulas.

> **Updated the same day by the [200,000-path model](../../../memos/cprt_mc_200k_fair_value.md):** median fair value $25.00. Its entry prices ($23.90, $22.50, $20.85) replace the ones below.

## Executive tear sheet

**Verdict: AVOID at $34.14. A great business, priced about 18% above what I think it is worth. Start buying at $27.**

| | |
|---|---|
| Probability-weighted DCF value | **{{PW:$}}** (Bear {{Bear:$}} at 30%, Base {{Base:$}} at 45%, Bull {{Bull:$}} at 25%) |
| Blend of five methods | {{blend_mid:$}} (range {{blend_low:$}} to {{blend_high:$}}) |
| Repo fair value card, 3-year model | $23.55 median, 14% chance the stock is worth more than its price: **OVERVALUED** |
| Return a year the price offers | {{irr_pw:%}} weighted, {{irr_Base:%}} in the Base case, against a 9% hurdle and a {{WACC:%}} cost of capital |
| Expected return to July 2031 | {{irr5_exp:%}} a year, at exits of 15x, 18x and 21x owner earnings in Bear, Base and Bull |
| Loss if the Bear case is right | {{bear_loss:%}} to value |
| Entry prices | First third at $27, second at $25, last at $23.50 |
| Size | None now. 1.5% of the portfolio per tranche, 4.5% when full |
| What decides it | **Q3 FY2027 results, about late May 2027 `[ESTIMATE]`**: the first quarter in which the lost insurer should be out of the comparison |

**Why not buy.** The price needs {{rev_cagr:%}} revenue growth for nine years *and* a margin back at 35%, or a {{rev_margin:%}} margin on Base growth. Copart grew 6.4% a year over the last three years, and its best margin in ten years was 42.2%.

**Why not walk away.** Copart has earned 27-37% on capital every year since FY2018, carries no net debt, and US insurance assignments without one lost customer grew 3.6%. On December 3 the stock closed at $27.77. The entry price is not fanciful.

**What your brief had wrong or missing**
1. **The $1,750M term loan is not in it.** Copart drew it in full on December 18, 2026 `[FILING]`. It adds the same amount of cash and debt, so value does not change today, but the "no debt" era is over.
2. **The two middle CEO strikes are $34.94 and $43.61**, not $35.03 and $43.78 `[FILING]`.
3. **-7.1% and +3.6% measure different things.** US insurance units *sold* fell 7.1%. Assignments *received* fell 5.6%, or rose 3.6% without the lost customer. The like-for-like gap is about 9 points.
4. **ACV cost about ${{ACVCOST:0}}M, not $1.66B or $1.72B.** Copart also repaid $175.1M of ACV debt `[DERIVED]`.
5. **The share count on the 10-Q cover is stale.** 901.8M less 36.8M bought is 865.0M; the cover says 872.3M. The March 2026 cover lagged buybacks the same way, and the next balance sheet proved it. This memo still uses the higher count; the right one adds about 0.8% to value per share.

---

## Module 1: the business

### 1.1 How it makes money
Copart collects a wrecked car for an insurer, stores it, clears the title and auctions it online. It mostly sells as agent and keeps fees from both sides. When it buys the car itself, the whole sale price is revenue and the margin is thin.

{{TSEG}}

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

{{LAND}}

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

{{UNITS}}

**Net effect of fewer crashes.** Cars that avoid crashes are dearer to repair when they do crash, so part of the lost volume returns as extra total losses. I assume 0.6: 1% fewer crashes means 0.6% fewer cars for Copart. No published study fixes this number, so here is the Base value across a range:

{{ADAS}}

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
{{T1A}}

*[FILING] for reported lines, FY2017-FY2026 10-Ks; the rest [DERIVED]. Share counts are on today's split basis. FY2017 gross margin adds back a $19.4M impairment.*

- **NOPAT** = operating income x (1 - tax expense / pretax income).
- **Invested capital** = equity + debt - cash - held-to-maturity securities. **ROIC** = NOPAT / average invested capital.
- **RONIAC** = change in NOPAT over three years / change in invested capital over the same three years.

**What it says.** Copart's return on *new* capital fell from 44% to 15% as volume stalled after a building spree. Over nine years it is {{ronic_9y:%}}. FY2026's $1.27B of free cash flow was flattered by capex falling to $337M from $569M.

### 2.2 Table 1B: the Q1 FY2027 margin break
{{T1B}}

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
{{BRIDGE}}

{{EV}}

- **Cash outflow for ACV: two filed numbers.** The release said $1,662.1M and the 10-Q $1,717.4M. The $55.3M difference sits in operating cash flow, which moved from $372.8M to $428.1M. Total cash is the same. The 10-Q governs.
- **Q2 cash flow is not in the bridge.** It sits in the forecast, which starts November 1, so nothing is counted twice.
- **Leases** ($134.9M) stay in operating cost. **Letters of credit** ($16.3M) are not debt.
- **Interest.** The loan costs SOFR plus 1.00-1.25%. Held as cash, $1,750M loses about 1 point a year, or $17M `[ESTIMATE]`. It only makes sense if it is spent.

### 2.4 The CEO option
Jay Adair received 20M options on October 14, 2026: four blocks of 5M at $26.27, $34.94, $43.61 and $52.54 (100%, 133%, 166% and 200% of the price). They vest after five years, run for ten, and shares from exercise must be held to the end of the term `[FILING]`. The proxy ends the term on October 13, 2036; the Form 4 says December 1, 2036.

Net new shares = 5M x (1 - strike / price), for each block in the money.

{{CEO}}

- **The headline overstates the cost.** Even at $68, dilution is under 1%. The most it can ever reach is {{ceo_max_dil:%}}.
- **The options are worth more than the table shows.** With ten years to run, a Black-Scholes value at 30% volatility is about ${{ceo_bs:0}}M today, or {{ceo_bs_ps:$}} a share `[ESTIMATE]`. The proxy put the grant-date value near $209M.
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

**The accretion claim is hard to square with GAAP.** Management says earnings-neutral in the first full year and accretive in FY2028. ACV must cover ${{acv_forgone:0}}M of lost interest (4.46% on the cost) and about $74M of new amortization `[DERIVED]`. That needs a {{acv_be_gaap:%}} operating margin on FY2028 revenue. My Base has 4%, which costs about {{EPSDROP}} a share. Without the amortization the bar is {{acv_be_cash:%}}, which is at least conceivable. **Ask which measure management means.**

{{ACV}}

*Return on cost = ACV NOPAT / 1,954. Value = the case's enterprise value with ACV less the value without it. Base and Bull margins include synergies; Copart gave no dollar figure.*

**ACV Capital (dealer inventory loans)**
- **Size and reserve.** Net loans are $225.5M with a $7.3M allowance, 3.15% of the total `[FILING]`.
- **Losses.** Write-offs without Tricolor ran at $6.4M in the first half of 2026. The allowance covers about seven months at that rate. These are short loans, so that is thin but workable.
- **Funding.** ACV paid 6.47-6.59% on its credit lines in June. Copart's money is cheaper, a real if small synergy.
- **Treatment.** I treat the loans as an *operating* asset. Their income is in ACV's margin and their growth is a cash cost, so they are not added to the bridge as well.
- **Credit risk.** Losing a quarter of the book would cost about $56M, or six cents a share. It is a warning light, not a threat to Copart.

**Effect on returns.** Invested capital rises from $4.6B to about ${{pf_ic:0}}M, and FY2027 ROIC falls to about {{pf_roic:%}} from 29.6%.

### 2.6 Owner earnings
Owner earnings = NOPAT + D&A - maintenance capex. Stock pay is already an expense in NOPAT, so it is not subtracted again. Copart does not disclose maintenance capex; I set it equal to D&A `[ESTIMATE]`.

{{OEHIST}}

At the current enterprise value that is a {{oe_yield:%}} yield before growth. A 10-year Treasury pays 5.04%.

---

## Module 3: value, six ways

### 3.1 Operating model, FY2027-FY2036
{{ASSUME}}

*All [ASSUMPTION], starting from Q1 FY2027 actuals.*

{{SCEN}}

Two checks on the Base case. Its FY2036 US margin of 40.7% is below what Copart earned in FY2024 (41.2%) and FY2023 (42.9%). Its {{RONB}} return on new capital looks high because margins recover without new land; growth at a flat margin would earn far less.

### 3.2 Discounted cash flow
{{WACC}}

- FCFF = EBITA x (1 - 21%) + D&A - capex - working capital - loan growth.
- EBITA is GAAP operating income before amortization of the intangibles bought with ACV and before the CEO option expense. The GAAP-basis figure is the last row below.
- Terminal value, growth method = NOPAT in FY2036 x (1 + g) x (1 - g / RONIC) / (WACC - g). Exit method = EV/EBITDA x FY2036 EBITDA. Each counts for half.

**Base case**

{{FCFF_BASE}}

*FY2027 counts nine of twelve months, because the balance sheet is dated October 31.*

{{DCF}}

**Probability-weighted value: 30% x {{Bear:$}} + 45% x {{Base:$}} + 25% x {{Bull:$}} = {{PW:$}}.** Margin of safety: {{PWMOS}}.

At a 9% discount rate, your hurdle, the weighted value is {{pw_at9:$}} and the Base value {{base_at9:$}}. Both are still below the price.

### 3.3 Reverse DCF: what $34.14 already assumes
{{REV}}

**The market is pricing a full recovery and then some.** It is not absurd, but there is nothing left over for being wrong.

### 3.4 Sum of the parts
{{SOTP}}

Segment multiples are `[ASSUMPTION]`, set below RB Global's 23.0x EV/EBIT and around Copart's own 19.1x. Purple Wave sits in the US line because its results are not disclosed. Land is already inside the US value, so it is not added. The middle case is above the DCF because buyers pay more for Copart-like earnings than a {{WACC:%}} return allows.

### 3.5 Owner earnings and five-year returns
{{OE}}

*All free cash flow buys back shares at a price rising 8% a year from $34.14. The $1,750M loan is spent on buybacks in FY2027 and stays outstanding.*

Yearly return to July 31, 2031 (4.6 years), with the exit price a share:

{{IRR}}

*Exit price = (multiple x owner earnings - net debt) / shares. Owner earnings are before interest.*

- Today's multiple on this measure is {{ev_nopat_now:x}}.
- The DCF itself supports only {{coh_Bear:x}}, {{coh_Base:x}} and {{coh_Bull:x}} in 2031 for Bear, Base and Bull.
- **Base needs {{mult_for_9:x}} at the exit to earn 9%.** If the multiple holds, Base beats your hurdle. If it drifts to what growth justifies, it does not. This is the strongest argument against my verdict.

### 3.6 Relative value and history
{{PEERS}}

*Peers: MetricDuck at 2026-12-24, a vendor cross-check. Copart: my math with ACV included. Its P/E ({{pe:x}}) uses earnings without the interest on cash since spent; on reported earnings it is {{pe_rep:x}}. CarMax's EV includes customer loans. Consensus estimates were not available, so there are no forward multiples.*

{{REL}}

{{REGIME}}

*39 fiscal quarter-ends, January 2017 to October 2026, vendor data; October 2022 is left out because a stock split distorted it.*

The stock is cheap against its own history, in the bottom sixth. But most of that history had Treasury yields far below today's 5% and revenue growing at 10% or more. It is down 46.5% from its $63.84 peak close on May 16, 2025. **Nearly all of that fall was the multiple:** P/E went from 39.9x in April 2025 to {{pe_rep:x}} now. Earnings of the last 12 months are 9% below FY2025.

### 3.7 Sensitivities and tail shocks
Base value, WACC against terminal growth, both terminal methods:

{{S1B}}

The same with the growth method alone:

{{S1}}

Base value, revenue growth against the FY2036 margin:

{{S2}}

{{SHOCK}}

**Losing a second big insurer hurts most.** No single shock takes the Base value below $26. All three together give {{ALL3}}, still above the Bear case, which assumes slow erosion everywhere for ten years.

### 3.8 Self-audit, run before the verdict
| Check | Result |
|---|---|
| Units and signs | Pass. The Excel workbook recalculates all three cases from formulas and matches Python to the cent |
| Balance sheet tie-out | Pass for cash and debt. The 7.3M share gap is explained (tear sheet, point 5) |
| Stock pay counted once | Pass. Ordinary stock pay is an expense. Awards already granted are dilution. The CEO option is dilution only |
| ACV Capital loans | Pass. Operating asset, not added to the bridge |
| GAAP and non-GAAP kept apart | Pass. One non-GAAP figure (ACV's adjusted EBITDA) is used, labelled, and only for the deal multiple |
| Terminal value | Pass, see below |

{{TVCHECK}}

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
| "Margins never came back. Cost per car was structural." | **Conceded as possible.** If the margin stays at 29%, the price needs {{rev_cagr_flat:%}} growth. This is why I want proof before paying up |
| "ACV was a $2B distraction." | **Conceded.** Base already writes off $846M of it. A total failure costs another $1.45 |
| "Crash avoidance ate the volume." | **Refuted for 2029.** The car fleet turns over too slowly. A 15% drop in crashes costs $2 to $3 a share |
| "They borrowed to buy back stock above its value." | **Conceded in kind, small in size.** Spending $1,750M at $34 against a $29 value loses about $0.32 a share |
| "The multiple fell to 15x as growth slowed." | **Conceded. The likeliest path of all.** Base at 15x earns {{B15}} a year |

---

## Module 5: verdict

### 5.1 Football field
{{FF}}

*Weights [ASSUMPTION]: most on cash flows, least on what others pay. "Middle" for the DCF is the probability-weighted value.*

### 5.2 Decision: AVOID at $34.14
{{ENTRY}}

| Tranche | Price | Also needed |
|---|---|---|
| First, 1.5% | $27 or less | Nothing broken: assignments without the lost customer still growing |
| Second, 1.5% | $25 or less | US margin without ACV at 34% or better |
| Third, 1.5% | $23.50 or less, near the 3-year model's median | No second insurer lost |

**If the price does not come to you,** the other way in is better facts. US insurance units growing 3% or more after the lap, with the US margin back above 37%, would move weight from Bear to Bull. At 15% / 45% / 40% the value is {{ALTFV}}: a fair price then, still not a bargain.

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
