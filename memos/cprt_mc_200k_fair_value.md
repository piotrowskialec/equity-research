# Copart (CPRT): 200,000-path fair value

*$34.14 is the 2026-12-24 close, the last settled one. Written 2026-12-28; adds to the [10-year memo](../framework-v2/coverage/CPRT/ic_memo.md). $M unless noted. Research only, not advice: these are expectations, not promises.*

Tags: `[FILING]` SEC document, `[MASSIVE/METRICDUCK]` market or vendor data, `[DERIVED]` arithmetic, `[ASSUMPTION]` judgment. Built by `models/cprt_mc_200k.py` from `data/cprt_mc_calibration.json`; every number is in `outputs/cprt_mc_summary.json`.

## Verdict: AVOID at $34.14. Fair value is about $25.12.

| | |
|---|---|
| **Fair value, median** | **$25.12** (99% interval $25.10 to $25.14) |
| Fair value, mean | $25.77 (99% interval $25.76 to $25.79) |
| 80% range | $18.87 to $33.38 |
| Chance it is worth more than its price | 8.4%; 1.7% that it is worth 20% more |
| Chance of 9% a year or better | 8.6% over 10 years; 8.5% to July 2031, if the price then equals model value |
| Median return a year | 5.2% over 10 years; 1.6% to July 2031 |
| Worst 5% of paths | Worth 49% less than the price at best, 54% less on average |
| Entry | $24, $22.50 and $21, in thirds |

**The narrow interval is not confidence in Copart.** It only says that 200,000 paths are enough. The real uncertainty is the 80% range, and the inputs behind it are judgments.

### What could prove this wrong
1. **The discount rate, the strongest objection.** The two-year measured beta, shrunk toward 1 and re-levered, is 0.66. Use it and the median is $33.87, about today's price. RB Global's measured beta is just as low (0.46), so this is not only noise. I keep 1.0 because Copart's own beta explains only 6% of its moves, and because 1.0 gives the 9.2-9.7% WACC you set. With every rate at your 9% hurdle the median is $27.19, with a 11% chance of being worth more than the price.
2. **The exit multiple.** The model sells Copart in 2036 at 9.5x EBITDA. The market has never paid less than 13.7x in ten years, at any quarter-end. At 13.7x the median is $31.95, still below the price. The price needs 15.1x.

---

## 1. Balance sheet and share count
| $M | Amount | Tag |
|---|---|---|
| Cash, restricted cash and Treasury bills, Oct 31, 2026 | 2,252.0 | [FILING] |
| Buybacks, Nov 1 to Dec 8 | -1,165.8 | [FILING] |
| Term loan cash, Dec 18 | +1,750.0 | [FILING] |
| Term loan debt, Dec 18 | -1,750.0 | [FILING] |
| Leases | -134.9 | [FILING] |
| **Net cash, the brief's baseline** | **951.3** | [DERIVED] |
| Buyback excise tax not yet paid | -18.9 | [DERIVED] |
| Minority interest (Purple Wave) | -15.4 | [FILING] |
| **Net cash used** | **917.1** | [DERIVED] |
| Average operating enterprise value across paths | 21,972 | [DERIVED] |
| Basic shares used, M (range; average) | 865.0-872.3; 867.4 | [DERIVED] |

**The loan changes nothing on day one.** Copart drew $1,750M on December 18; it matures on December 18, 2029, with no payments due before then. The filing says "general corporate purposes" and mentions no other debt repaid [[8-K](https://www.sec.gov/Archives/edgar/data/900075/000119312526503454/d198529d8k.htm)] `[FILING]`.

**On WACC.** At a fixed beta, a 5.5% debt weight lowers it by roughly 25 basis points. Most of that is arithmetic: more debt also makes the shares riskier. The real gain is the tax saving, about 8 basis points.

**The share gap is explained: the right count is about 865.0M, and PR #32 used the wrong one.** The 10-Q cover lags buybacks.
- On March 2, 2026 the cover still showed 963.3M shares, although 24.3M had been bought since January 31 [[10-Q](https://www.sec.gov/Archives/edgar/data/900075/000119312526088593/cprt-20260131.htm)] `[FILING]`.
- The next balance sheet showed 925.8M [[10-Q](https://www.sec.gov/Archives/edgar/data/900075/000119312526245578/cprt-20260430.htm)] `[FILING]`.
- The December gap has the same shape: 901.8M less 36.8M bought is 865.0M, against 872.3M on the cover.
- ACV's 4.1M replacement awards are unvested share units. They are already in dilution and do not explain the gap.

The January balance sheet is the final proof, so each path still draws a count between the two, weighted to the lower one. It matters little: $0.14 a share.

**CEO option (20M shares at $26.27, $34.94, $43.61, $52.54)**

| Fair value at | Value | CEO option: net new shares, M | Cost per share |
|---|---|---|---|
| P10 | $18.87 | 0.00 | $0.00 |
| P50 | $25.12 | 0.00 | $0.00 |
| Mean | $25.77 | 0.00 | $0.00 |
| P90 | $33.38 | 1.06 | $0.04 |

At the median value the option is out of the money, so it costs nothing today. It still has time value: about $0.38 a share by Black-Scholes in the 10-year memo, not included here. If it had only a 50% chance of vesting, the average value would rise by $0.01.

**What the loan is used for:** 65% buybacks, 10% land or deals, 25% held and then repaid `[ASSUMPTION]`. Buying at $34.14 a stock worth about $25 costs $0.35 a share on average, interest included.

---

## 2. The distribution
| Percentile | P1 | P5 | P10 | P20 | P25 | P33 | P50 | P67 | P75 | P80 | P90 | P95 | P99 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fair value | 14.73 | 17.33 | 18.87 | 20.85 | 21.64 | 22.82 | 25.12 | 27.65 | 29.11 | 30.20 | 33.38 | 36.42 | 43.49 |

|  | Student-t, 6 d.f. | Gaussian | Shift |
|---|---|---|---|
| Median | $25.12 | $25.12 | -$0.00 |
| Mean | $25.77 | $25.77 | +$0.00 |
| P1 | $14.73 | $14.97 | -$0.23 |
| P5 | $17.33 | $17.32 | +$0.01 |
| P95 | $36.42 | $36.52 | -$0.10 |
| P99 | $43.49 | $42.62 | +$0.87 |

**Fat tails hardly matter here.** The Student-t copula moves the median and the 5th percentile by about a cent and the extreme 1% by $0.23. The two versions cross near the 5th percentile, so the extra risk sits beyond it. Good extremes cluster too: the 99th percentile rises by $0.87.

| Paths | Mean | Median | P10 | P90 | Standard error of the mean |
|---|---|---|---|---|---|
| 10,000 | 25.778 | 25.136 | 18.841 | 33.328 | $0.060 |
| 50,000 | 25.775 | 25.109 | 18.869 | 33.403 | $0.027 |
| 100,000 | 25.774 | 25.119 | 18.873 | 33.381 | $0.019 |
| 200,000 | 25.774 | 25.120 | 18.867 | 33.378 | $0.013 |

Five fresh random seeds move the median by about half a cent (one standard deviation). No path produced an invalid number.

---

## 3. What drives value
| # | Driver | Share of variance explained | Alone (first-order) | Rank correlation | Beta squared |
|---|---|---|---|---|---|
| 1 | 10-year Treasury rate | 21.7% | 32.9% | -0.55 | 0.214 |
| 2 | US operating margin | 16.0% | 49.6% | +0.70 | 0.071 |
| 3 | US insurance unit growth | 10.4% | 39.0% | +0.61 | 0.030 |
| 4 | Revenue per unit growth | 9.0% | 29.6% | +0.53 | 0.030 |
| 5 | Regime A: carrier | 5.3% | 5.1% | +0.20 | 0.051 |
| 6 | Terminal return on new capital | 5.2% | 16.6% | +0.40 | 0.006 |
| 7 | ACV revenue growth | 5.1% | 20.3% | +0.43 | 0.003 |
| 8 | Crash frequency | 4.7% | 10.4% | +0.31 | 0.024 |
| 9 | US non-insurance growth | 4.6% | 16.8% | +0.40 | 0.007 |
| 10 | Total loss frequency | 4.3% | 7.9% | +0.27 | 0.020 |

*Shares are Johnson relative weights: they split overlapping influence and add to 100% of the 95% a straight-line model explains. "Alone" figures overlap, because drivers move together.*

**Interest rates and the US margin matter most.** Exit-multiple noise is down to 2.6%. The multiple itself has not gone away: it now comes from rates, growth and return on capital.

| State | Chance | Median value | Chance above $34.14 |
|---|---|---|---|
| Clean lap | 60% | $26.23 | 11.0% |
| Fee pressure | 28% | $23.46 | 4.4% |
| Second carrier lost | 12% | $23.75 | 4.9% |
| Synergy | 25% | $26.39 | 11.9% |
| Base | 55% | $25.02 | 7.9% |
| Failure | 20% | $23.86 | 5.4% |
| Buybacks | 65% | $24.94 | 8.4% |
| Land or M&A | 10% | $25.36 | 8.6% |
| Hold, then repay | 25% | $25.44 | 8.4% |

| Median value | ACV: synergy | ACV: base | ACV: failure |
|---|---|---|---|
| Clean lap | $27.45 | $26.13 | $24.97 |
| Fee pressure | $24.72 | $23.35 | $22.17 |
| Second carrier lost | $25.16 | $23.61 | $22.38 |

**Lasting fee pressure is about as bad as losing a second carrier.** A lost carrier is a one-time drop in units. Lower fees and margins stay.

---

## 4. From $23.55 to $29.00 to $25.12
| Step | Change | Running value |
|---|---|---|
| **Repo 3-year card, median** |  | **$23.55** |
| Year-3 cash flow under the 10-year forecast, at the card's own average multiple | +$3.25 | $26.80 |
| Card's exit multiple replaced by steady-state value of FY2029 earnings | -$4.19 | $22.62 |
| Years 4-10: US recovery and growth | +$4.25 | $26.87 |
| Years 4-10: international | +$1.26 | $28.13 |
| Years 4-10: ACV | +$0.87 | $29.00 |
| **PR #32 10-year DCF, weighted** |  | **$29.00** |
| Share count: 865.0M roll-forward, not the 872.3M cover | +$0.14 | $29.15 |
| 10-year Treasury: 4.75% average, not 5.04% | +$1.11 | $30.26 |
| Tax: 21-24%, not 21% | -$0.50 | $29.76 |
| Leases counted as debt | -$0.05 | $29.72 |
| Loan use: carry cost, and buybacks at $34.14 | -$0.39 | $29.32 |
| Bad carrier and ACV outcomes | -$0.93 | $28.39 |
| Growth capex: 6.5% of revenue, not 3.4% | -$0.93 | $27.46 |
| US margin: settles lower than PR #32's 38.8% | -$0.44 | $27.02 |
| Growth path and coupled terminal value (remainder) | -$1.90 | $25.12 |
| **200,000-path median** |  | **$25.12** |
| Right skew: median to mean | +$0.65 | $25.77 |

*Steps run in order, so another order would split them slightly differently.*

- **Card to 10-year model.** The card stops in year three, while profit is still recovering. Years 4 to 10 add $6.39. Dropping the card's 21x exit multiple takes back $4.19.
- **10-year model to this one.** The bad states, heavier capital spending and slower growth all cut value. The brief's lower Treasury rate adds $1.11, and that is the friendliest input here: at today's 5.02% the median is $24.11.

---

## 5. Entry prices and triggers
| Chance of earning 9% a year or more | Price, held 10 years | Price, sold at model value in July 2031 |
|---|---|---|
| 65% | $24.05 | $23.62 |
| 75% | $22.67 | $22.20 |
| 80% | $21.90 | $21.44 |
| 85% | $21.02 | $20.54 |
| 90% | $19.97 | $19.49 |

*Ten years means holding to July 2036 and selling at model value then.*

**Buy in thirds: $24 (65% chance of 9% a year), $22.50 (76%) and $21 (85%).** This replaces the $27, $25 and $23.50 in PR #32, where the chances are 42%, 58% and 69%. The 52-week low is $25.72, so you may wait a long time or never own it.

**What the Q3 FY2027 report (about late May 2027 `[ESTIMATE]`) would do**

| Q3 FY2027 print | Chance | Average value moves |
|---|---|---|
| US insurance units +3% to +5% | 16% | +$3.04 |
| US insurance units above +5% | 4% | +$5.84 |
| US insurance units -1% to -3% | 9% | -$3.29 |
| US margin 36% to 37% | 21% | +$2.46 |
| US margin above 37% | 13% | +$5.21 |
| US margin 33% to 34% | 12% | -$3.92 |
| US margin below 33% | 5% | -$5.79 |
| **Both good: units above +3% and margin above 36%** | 10% | **+$6.02** |
| **Both bad: units below -1% and margin below 34%** | 8% | **-$5.61** |

*Units are year over year. Margin leaves out ACV and one-time costs. Moves are what the model would learn, given its own assumptions and normal quarterly noise.*

- **The margin tells you more than units.** One point of margin moves value by $2.05; one point of units moves it by $0.28.
- **For +$3, look for** a margin near 36.7% or units near +4%. **For -$3,** a margin near 34.0%, or units around -2%.
- **Units below -5% are ambiguous.** They may only mean that the lost customer has not dropped out of the comparison yet.
- **Even a good report leaves value near $31.79,** below today's price.

---

## 6. How it works
| $M, median path | FY2027 | FY2029 | FY2031 | FY2033 | FY2036 |
|---|---|---|---|---|---|
| Revenue | 5,652 | 6,368 | 7,217 | 7,975 | 9,067 |
| US margin without ACV | 35.0% | 36.6% | 37.4% | 37.7% | 37.8% |
| Profit: US insurance | 1,011 | 1,152 | 1,294 | 1,416 | 1,596 |
| Profit: US non-insurance | 327 | 392 | 452 | 500 | 568 |
| Profit: ACV | -17 | 20 | 76 | 129 | 179 |
| Profit: international | 261 | 310 | 359 | 404 | 470 |
| EBITA | 1,582 | 1,873 | 2,190 | 2,465 | 2,834 |
| EBITA margin | 28.0% | 29.4% | 30.3% | 30.9% | 31.3% |
| Free cash flow, full year | 1,094 | 964 | 1,140 | 1,429 | 1,853 |

**Growth without double counting.** Your unit-growth prior already contains total losses and crash rates. I use it for FY2028-30. After that, units move toward car count (+0.7%) plus total loss frequency plus crash frequency.

**The four segments.** US insurance is 80% of US service revenue `[ESTIMATE]`; Copart does not disclose it. US non-insurance earns about 10 points less margin `[ESTIMATE]`. ACV starts from $855M a year `[ESTIMATE]`. International margin settles near 31% `[ASSUMPTION]`.

**Cash flow.** After-tax EBITA, less growth capex, working capital (20% of new revenue; 22% filed) and dealer loan growth. Maintenance capex equals D&A `[ESTIMATE]`. Stock pay is an expense and is never added back. Dealer loans stay an operating asset, so the bridge adds nothing for them. Return on new capital from FY2028 to FY2036 is 25% on the median path, against 15% for the last three years and 30% for nine.

**Terminal value.** Half is the value-driver formula ($24.93 median on its own). Half is a multiple built from each path's own growth, return on capital and WACC, with noise at half of the historical spread ($25.27). The two share the same inputs, so their agreement is not independent proof.

**Regime chances** follow your brief. The filings support the order, not the exact numbers:
- *Carrier, 60 / 28 / 12.* Assignments without the lost customer grew 3.6%, but RB Global's take rate fell 40 basis points. One large customer has already left.
- *ACV, 25 / 55 / 20.* ACV lost money under GAAP in 2023, 2024 and 2025. OPENLANE, the closest peer, earned about 10% in 2024 and 2025.
- *Loan, 65 / 10 / 25.* Copart bought 62M shares in the four months to December 8. Management plans no more deals (call).

**Where I changed your priors**

| Input | Yours | Used | Why |
|---|---|---|---|
| US margin | 35.5%, range 27-42% | 38.4%, range 29.9-44.9% | Your 31.1% starting point includes ACV and one-time deal costs. ACV is modelled separately, so that would count it twice. On a clean basis Q1 was 34.0% `[DERIVED]`. I moved everything by the same 2.9 points |
| ACV credit losses | 1.8% | 4.0%, range 1-12% | Write-offs without the fraud case ran near 5.5% a year in the first half of 2026 `[DERIVED]` |

**With your priors untouched, the median is $23.66 and the chance of being undervalued 5.4%.** My changes raise value by $1.46, almost all from the margin.

**One more correction.** Goodwill and intangibles of $2,461M are Copart's total. ACV's share is $1,903.8M `[FILING]`.

**What changes the answer**

| Change one thing | Median | Chance above $34.14 |
|---|---|---|
| Brief's priors exactly as given (US margin 35.5%, credit loss 1.8%) | $23.66 | 5.4% |
| 10-year Treasury centred on today's 5.02%, not 4.75% | $24.11 | 5.8% |
| Beta 0.66 (measured over 2 years, shrunk toward 1, re-levered) instead of 1.0 | $33.87 | 48.8% |
| Every discount rate set to your 9% hurdle | $27.19 | 10.9% |
| FY2036 sale at 13.7x EBITDA, the 10-year low | $31.95 | 34.7% |
| Tax rate 21% flat | $25.64 | 9.8% |
| Growth capex never fades | $24.59 | 7.2% |
| No bad carrier or ACV outcomes | $26.11 | 10.5% |
| Share count at the 10-Q cover (872.26M) | $24.98 | 8.1% |
| Leases left in operating cost, not in the bridge | $25.16 | 8.5% |
| Terminal return on new capital 14% flat | $23.85 | 4.8% |

**Calibration**
- Growth capex averaged 6.5% of revenue in FY2022-26 `[DERIVED]`, the same as your 6.5%.
- About 57% of a margin shock survives after a year `[DERIVED]` from 40 quarters, corrected for the small sample.
- Weekly beta over two years: Copart 0.45, RB Global 0.46, OPENLANE 0.83 `[MASSIVE]`.
- Copart's price moved about 30% a year `[MASSIVE]`. The spread of fair values is 24% of the median, so the model is not claiming unusual precision.

## 7. Audit
Ranges are 5th percentile / median / 95th percentile.

| Check | Result |
|---|---|
| Correlation matrix | Positive definite: eigenvalues 0.074 to 2.946 as given, 0.042 to 3.025 as used. No repair needed. Largest miss on a target correlation 0.010 |
| Terminal value share of EV | 54% / 62% / 69%. 0.34% of paths exceed 75% |
| Terminal EV/EBITDA | 7.8x / 9.5x / 11.7x |
| Terminal EV/NOPAT | 11.8x / 14.2x / 17.4x |
| Reinvestment rate, g / RONIC | 12% / 16% / 21% |
| WACC | 8.4% / 9.5% / 10.5%. The smallest gap to growth is 3.8%, above the 3.5% floor |
| Option dilution | Solved exactly on every path; largest error below $0.01M |
| Land | 21,000 acres at $250-400K each `[ESTIMATE]` is $5.97 to $9.55 a share. Practically no path falls below it. It is a floor, but 72% below the price |

**What I could not check**
- Copart option prices are not in the Massive plan, so there is no implied-volatility check.
- Massive returned two years of daily prices, not five. There is no five-year beta of my own.
- The proxy says vehicles sit on "more than 21,000 acres". The 10-K says Copart owns *or leases* its US sites, so "21,000 owned acres" is not confirmed.
- Carrier names, consensus estimates and US insurance revenue remain undisclosed or unavailable.
