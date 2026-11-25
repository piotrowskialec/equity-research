# Remitly (RELY): foundation memo, 2026-11-24 (SUPERSEDED)

> **Superseded the same day** by the 3-year report [`framework-v2/coverage/RELY/report-2026-11-24.md`](../framework-v2/coverage/RELY/report-2026-11-24.md), after the repo moved to 3-year projections only. On the 3-year model RELY is a **WATCH, buy below $21.44** (expected 15.0% a year at $21.46, right at the bar; corrected 2026-11-25 from $19.16 / 10.7% after a growth-model fix). The 30-year "Foundation Buy" below is kept only as a record and is **not** the current rating.

**Verdict: FOUNDATION BUY (staged, small first tranche).** RELY is the top name from the 2026-11-24 Finviz screen when every candidate is ranked on owner FCF (FCF minus stock pay) instead of headline FCF.
- **Fair value:** probability-weighted, **$33 at a 10% hurdle / $37 at 9%**, against a **$21.46** close. The price is **35–42% below fair value**, the widest margin in any memo in this repo.
- **What the price assumes:** owner FCF growing **5.6% a year for 10 years** (at a 10% discount rate). Delivered: revenue +23% TTM, and owner FCF went from −$207M (FY2022) to +$232M (TTM).
- **Expected return:** 10.1% a year geometric, 15.0% arithmetic (10-year, probability-weighted). Base case 15.8% a year.
- **Bad case first:** the severe bear (15% weight) is **−10.3% a year for 10 years**, a ~67% loss. That is the harshest severe bear in the repo. The business depends on US immigration policy and on fees that new rails (stablecoins, bank-to-bank) could undercut.

Pricing: Massive end-of-day close **$21.46 on 2026-11-24**. MetricDuck showed $21.69 at the 2026-11-23 close; the 52-week range is $12.38–$27.06. Data cutoff: Q3 FY2026 8-K and 10-Q (filed 2026-11-04). Model:
```
python3 .claude/skills/foundation-30y-projection/scripts/projection.py models/configs/rely.json memos/rely-30y-projection.csv
```

## 1. Comparison with every foundation memo (same method)
| Ticker | Price | Fair value (10% / 9%) | Base 10-yr return | Expected 10-yr (geometric) | Severe-bear 10-yr | Implied owner-FCF growth | Delivered growth |
|---|---|---|---|---|---|---|---|
| **RELY** | **$21.46** | **$33 / $37** | **15.8%** | **10.1%** | **−10.3%** | **5.6% at 10% / 3.5% at 9%** | **+23% revenue; owner FCF turned positive in FY2025** |
| INTU | $302.75 | $381 / $447 | — | — | — | 3.6% | — |
| DECK | $86.58 | $94 / $103 | — | ~9.4% | −0.7% | — | — |
| ADSK | $235.35 | $197 / $234 | — | — | — | 10.6% | 16% revenue |
| VEEV | $297.35 | $260 / $285 | 8.9% | 6.8% | −7.4% | 14.6% at 9% | 16–18% |
| LONN (CHF) | 585.40 | 489 / 536 | 8.9% | 4.8% (price) | −8.0% | 17.5% at 8% | +16% CER |
| DHR | $224.69 | $149 / $163 | 6.1% | 3.4% | −8.9% | 11.1% at 9% | 3–4% |
| NVDA | $229.28 | — | 2.9% | 2.0% | — | 13–18% | — |

Other memos are priced at their own October dates and have not been re-priced. "—" means the memo doesn't state that figure in a comparable form.

**Read:** RELY has the most upside and the worst tail. It earns its place through price, not quality. DECK and INTU are steadier; RELY is the higher-return, higher-variance pick.

## 2. Financials
Sources: FY figures from the [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1782170/000162828026009038/rely-20251231.htm). 9M and Q3 figures from the [Q3 FY2026 8-K](https://www.sec.gov/Archives/edgar/data/1782170/000162828026070130/rely-20261104.htm).

| $M | FY2022 | FY2023 | FY2024 | FY2025 | TTM Q3-26 |
|---|---|---|---|---|---|
| Revenue | 653.6 | 944.3 | 1,264.0 | 1,635.1 | 1,900.0 |
| Growth | — | 44.5% | 33.9% | 29.4% | 23.0% |
| Operating income | −121.0 | −114.2 | −39.1 | 77.5 | 228.6 |
| Operating margin | −18.5% | −12.1% | −3.1% | 4.7% | 12.0% |
| Operating cash flow | −108.7 | 66.8 | 111.6 | 325.1 | 409.4 |
| Capex (XBRL, PP&E only) | 3.7 | 2.9 | 6.0 | 29.4 | — |
| FCF (company definition: OCF − PP&E − capitalized software) | — | — | — | — | ~380.6 (est.) |
| Stock comp | 95.3 | 137.0 | 152.1 | 155.1 | 142.9 |
| **Owner FCF (FCF − SBC)** | **−207.6** | **−73.0** | **−46.5** | **140.5** | **~232.3** |
| Diluted shares (M) | 167.8 | 180.8 | 194.6 | 217.6 | 223.6 (Q3) |

How the TTM rows were built (each line can be recomputed):
- **TTM revenue** = 9M-26 1,457.8 + Q4-25 (1,635.1 − 1,193.0) = 1,900.0
- **TTM operating income** = 189.8 + (77.5 − 38.7) = 228.6
- **TTM OCF** = 309.5 + (325.1 − 225.2) = 409.4
- **TTM FCF**:
  - 9M-26 company FCF = 290.6 (filed).
  - Q4-25 FCF ≈ OCF 99.9 − PP&E 6.4 − capitalized software ~3.5 (estimate) = ~90.0.
  - Total ≈ 380.6. MetricDuck's 394.5 leaves out capitalized software.
- **TTM owner FCF** = 380.6 − SBC 142.9 − after-tax interest income on cash ~5.4 (≈6.9 × 0.79, method.md §2) = **232.3**, a **12.2% margin**.

**Net income is not a clean number.** 9M-26 net income of $322.5M includes a **$136.0M tax benefit**: the deferred-tax line is −$144.4M, a valuation-allowance release. So the reported P/E (12.8x) overstates value. Cash taxes are near zero today because of past losses (NOLs). The model lets the owner-FCF margin absorb full cash taxes by year 10 (see §3).

**Customer money is kept out of operating cash flow.** It runs through financing ("net change in customer funds", +$71.3M in 9M-26), so the OCF above is the company's own cash.

### Variance bridge: Q3-26 vs Q3-25 (material items flagged ⚑)
| $M | Q3-25 | Q3-26 | Δ | Δ% |
|---|---|---|---|---|
| Revenue | 419.5 | 509.8 | +90.3 | +21.5% ⚑ |
| Transaction expenses | 146.7 | 162.4 | +15.7 | +10.7% |
| Transaction margin | 65.0% | 68.1% | | **+310bp ⚑** |
| Marketing | 91.8 | 104.0 | +12.2 | +13.3% ⚑ |
| Technology & development | 80.4 | 80.1 | −0.3 | −0.4% |
| G&A + support + D&A | 88.8 | 93.9 | +5.1 | +5.8% |
| **Operating income** | **11.8** | **69.4** | **+57.6** | **margin 2.8% → 13.6%, +1,080bp ⚑** |

Bridge for the +$57.6M:

| Driver | $M | How it was computed |
|---|---|---|
| Volume: revenue growth at last year's 65.0% transaction margin | **+58.7** | 90.3 × 0.650 |
| Rate: wider transaction margin | **+15.9** | 509.8 × (68.14% − 65.02%) |
| Operating expenses (mostly marketing) | **−17.0** | |
| **Total** | **+57.6** | ties |

| Driver | What's behind it | What to watch | What it means for us |
|---|---|---|---|
| Volume | Send volume +25% to $24.4B; active customers +17% to 10.3M | Customer growth below 12% | Core of the thesis |
| Rate | Transaction costs grew more slowly than revenue (funding and FX cost efficiencies) | Transaction margin below 62% | Exit trigger 2 |
| Take rate (revenue ÷ send volume) | Fell from 2.15% to 2.09% (−6bp) as volume outgrew revenue: larger senders and price cuts | More than 10bp a year of decline | Tranche-2 condition |
| Operating leverage | Technology spend flat while revenue rose 22% (management credits AI productivity, a claim) | Opex growth catching up to revenue growth | Margin path in the base case |

## 3. Valuation
| EV bridge | $bn |
|---|---|
| Price × diluted shares (21.46 × 0.2236) | 4.80 |
| − Cash ($0.669) + debt ($0.003) | −0.67 |
| **EV** | **4.13** |
| EV ÷ owner FCF (0.232) | **17.8x**; yield 5.6% |

All cash is credited, as the method requires. Some of it works as disbursement float (prefunding $287M; revolver churn of $8.5bn in 9M-26). Crediting only half the cash would lower fair value by about $1.50 a share.

**Reverse DCF** (implied 10-yr owner-FCF growth, 3% terminal):

| Discount rate | 8% | 9% | 10% | 11% |
|---|---|---|---|---|
| Implied growth | 1.1% | 3.5% | **5.6%** | 7.5% |

**Scenarios.** Probabilities and multiples are judgment. Margins are owner-FCF margins after full cash taxes by year 10.

| Scenario | Prob | Revenue growth (y1 → y10 → y30) | Owner-FCF margin y10 / y30 | EV/owner FCF y10 / y30 | Shares a year | What it means |
|---|---|---|---|---|---|---|
| Severe bear | 15% | 3% → 1% → 1% | 6% / 6% | 8x / 7x | +1.0% | Immigration crackdown shrinks the US sender base, and stablecoin or bank rails cut fees by half |
| Bear | 20% | 12% → 4% → 2% | 10% / 10% | 12x / 10x | 0% | Growth fades to the industry's pace; fee competition absorbs efficiency gains |
| **Base** | **45%** | **19% → 8% → 3%** | **15% / 15%** | **18x / 14x** | **−1.0%** | Hits the 2028 revenue target ($2.6–3.0bn; the model gives ~$2.7bn); taxes normalize; buybacks offset dilution |
| Bull | 20% | 22% → 11% → 4% | 19% / 20% | 22x / 16x | −1.5% | Remitly One / Business turn it into a cross-border bank for migrants and SMBs |

How the base margin was set: management's 2028 targets are $2.6–3.0bn revenue and $575–600M adjusted EBITDA. 2026 adjusted EBITDA is already guided to $441–443M (22% of revenue). The year-10 margin of 15% works as: ~27% adjusted EBITDA − ~6% SBC − ~1.5% capex − ~4.5% cash tax. That is an estimate.

**Results**
| Scenario | 10-yr price | 10-yr return a year | 30-yr price | 30-yr return a year |
|---|---|---|---|---|
| Severe bear | $7 | −10.3% | $6 | −4.1% |
| Bear | $25 | 1.5% | $36 | 1.7% |
| **Base** | **$93** | **15.8%** | **$246** | **8.5%** |
| Bull | $193 | 24.6% | $809 | 12.9% |
| **Probability-weighted** | **$86** | **15.0% arithmetic / 10.1% geometric** | **$281** | **8.9%** |

**Bull-case flag:** 30-year bull revenue is $35.7bn, 18.8x today. That is an upper bound with no market-size evidence behind it.

**Probability-weighted path** (full path in `rely-30y-projection.csv`):

| Year | 1 (2027) | 2 | 3 | 5 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| Price | $25 | $28 | $33 | $44 | $86 | $128 | $178 | $232 | $281 |

**Base exit-multiple sensitivity (year 10):** 10x → 9.5% a year; 14x → 13.0%; **18x → 15.8%**; 22x → 18.0%; 26x → 20.0%. Even at 10x the base case clears 9%, so the verdict does not hinge on the multiple. It hinges on the severe bear's probability.

**Sizing:**
- **Kelly** is 94%. It is not meaningful here: the probabilities are judgment.
- **Ruin check:** the severe bear loses ~67%. Keeping that loss under 5% of the portfolio caps the position at about 7.5%.
- **Target: 4% of the portfolio, built in tranches.** That's in the method's 2–5% range for a non-compounder with a fat tail.

## 4. Catalysts
| Date | Event | What to watch |
|---|---|---|
| ~2027-02-17 (est., from the 2026-02-18 cadence) | Q4 FY2026 results and FY2027 guide | Q4 revenue $531–533M guided; FY27 growth guide ≥ 15%; take rate; first full-tax-year commentary |
| Ongoing | $500M buyback (raised from $200M on 2026-11-04; ~10% of market cap) | Net share count falling, not rising (it was +2.2% year on year) |
| 2027–2028 | US immigration enforcement and remittance tax | The 1% tax applies only to transfers funded with cash, money orders or cashier's checks ([IRS](https://www.irs.gov/node/158576)), not digital ones. A widening of the tax to digital transfers would be a direct hit |
| 2028 | Medium-term targets: revenue $2.6–3.0bn, adjusted EBITDA $575–600M ([release](https://www.barchart.com/story/news/36533003/remitly-rely-stock-trades-up-here-is-why)) | Already ahead on EBITDA in 2026 |

## 5. Tranche plan (target 4%)
- [ ] **T1 (1.5%):** at ≤ $23 (any day from 2026-11-27). There is no scheduled company event before mid-February.
- [ ] **T2 (1%):** after Q4 FY26 results (~Feb 2027), if all three hold:
  - Q4 revenue growth ≥ 18%.
  - Take rate down ≤ 10bp year on year.
  - FY27 revenue guide ≥ 15% growth.
- [ ] **T3 (1%):** at ≤ $18, thesis intact.
- [ ] **T4 (0.5%):** at ≤ $15, with every condition above still holding. The 52-week low is $12.38, so this level is reachable.

## 6. Exit triggers (any one)
1. Revenue growth below 12% for two quarters, or active customers down year on year.
2. Transaction margin below 62% for two quarters, or owner-FCF margin below 8% for a full year.
3. Net share count rising more than 3% a year despite the buyback, or debt taken on to fund buybacks.
4. **Ethics gate:** any CFPB, state or foreign-regulator finding of deceptive fee or FX disclosure means an immediate exit. Peers have had such findings: [Wise, January 2025](https://www.goodwinlaw.com/en/insights/blogs/2025/01/cfpb-orders-money-exchange-company-to-pay-25-million-over-remittance-practices), and [Sendwave (Chime), 2023](https://files.consumerfinance.gov/f/documents/cfpb-0012-chime-inc-dba-sendwave-consent-order_2023-10.pdf).

## 7. Ethics and governance
- **Business:** helps migrant workers send money to their families at lower cost than cash agents. It doesn't touch any of the investor's values exclusions.
- **Regulators:** a web search found no regulator finding against Remitly. The search was not exhaustive; read the 10-K legal-proceedings note before T2.
- **CEO change:** co-founder Matt Oppenheimer was CEO at the December 2025 Investor Day ([transcript](https://ir.remitly.com/static-files/63704777-1208-4262-8cb9-712d7a9cc4f7)). The 2026-11-04 filing names Sebastian Gunningham as CEO. **MISSING:** the date of and reason for the change. Check before T2.
- **Dilution:** stock pay is 7.5% of revenue and has been flat in dollars for three years; diluted shares rose 33% from FY2022 to Q3-26. The buyback has only just started to offset it.

## 8. Estimates, proxies and limitations
- **Q4-25 capitalized software (~$3.5M):** an estimate, so TTM FCF and owner FCF are estimates (±$5M).
- **Interest-income strip:** uses ~$6.9M TTM interest income, with the Q4-25 portion estimated.
- **Cash taxes:** **MISSING:** NOL size and expiry. The ~$145M increase in other noncurrent assets is read as the recognized deferred tax asset (inference).
- **Scenario probabilities, margins and multiples** are judgment.
- **All cash is credited**, though part of it works as operating float.
- **The Q4 FY26 report date is estimated.**
- **Unexplained move:** the stock rose 9.3% on 2026-11-23 and fell 12.6% over the past month. The reason was not researched.
- The other memos' figures are as of October 2026 and have not been re-priced.

Research and analysis, not personalized financial advice.
