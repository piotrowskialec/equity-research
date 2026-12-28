# CPRT sources (Copart, Inc.), collected 2026-12-28

Every input to `model.json` (the 3-year fair value card) and `ic_model.py` / `ic_assumptions.json` (the 10-year IC memo). $M unless noted. Tags: `[FILING]` SEC document, `[DERIVED]` arithmetic on filed numbers, `[ASSUMPTION]`/`[ESTIMATE]` judgment. Vendor figures are cross-checks only.

## Documents
| Key | Document |
|---|---|
| 10-Q | [Q1 FY2027 10-Q, filed 2026-12-09](https://www.sec.gov/Archives/edgar/data/900075/000119312526492197/cprt-20261031.htm) |
| 10-K | [FY2026 10-K, filed 2026-09-29](https://www.sec.gov/Archives/edgar/data/900075/000119312526405731/cprt-20260731.htm) |
| Release | [Q1 FY2027 results, 8-K 2026-12-01](https://www.sec.gov/Archives/edgar/data/900075/000119312526482831/cprt-ex99_1.htm) |
| Loan | [Term loan and revolver 8-K, 2026-12-18](https://www.sec.gov/Archives/edgar/data/900075/000119312526503454/d198529d8k.htm) |
| Vote | [Annual meeting 8-K, 2026-12-07](https://www.sec.gov/Archives/edgar/data/900075/000119312526489724/d191794d8k.htm) |
| Proxy | [2026 proxy statement, 2026-10-22](https://www.sec.gov/Archives/edgar/data/900075/000119312526428904/d144331ddef14a.htm) |
| Deal | [ACV merger 8-K, 2026-09-10](https://www.sec.gov/Archives/edgar/data/1637873/000095010326013780/dp253207_8k.htm) |
| Older 10-Ks | [FY2025](https://www.sec.gov/Archives/edgar/data/900075/000162828025042946/cprt-20250731.htm), [FY2023](https://www.sec.gov/Archives/edgar/data/900075/000090007523000034/cprt-20230731.htm), [FY2020](https://www.sec.gov/Archives/edgar/data/900075/000090007520000021/cprt-20200731.htm); FY2017-19, FY2021-22, FY2024 accessions 0000900075-17-000044, -18-000048, -19-000022, -21-000022, -22-000050, -24-000024 |
| ACV | [10-K 2025](https://www.sec.gov/Archives/edgar/data/1637873/000163787326000011/acva-20251231.htm), [10-Q June 2026](https://www.sec.gov/Archives/edgar/data/1637873/000163787326000034/acva-20260630.htm) |
| RBA | [RB Global 10-Q, Q3 2026](https://www.sec.gov/Archives/edgar/data/1046102/000162828026071895/rba-20260930.htm); [Q3 call transcript (third party)](https://www.webull.com/news/15895126421204992) |
| Call | [Copart Q1 FY2027 call, 2026-12-01 (machine transcript, third party)](https://www.fool.com/earnings/call-transcripts/2026/12/01/copart-cprt-q1-2027-earnings-call-transcript/); [Q4 FY2026 call, partly read](https://www.tradingkey.com/news/transcripts/262162075-tradingkey) |

## Price and market inputs
| Item | Value | Source |
|---|---|---|
| Close | $34.14 on 2026-12-24 (half day) | Massive grouped daily bar; cross-check $34.16 (MetricDuck/IEX) |
| Peak close | $63.84 on 2025-05-16; drawdown -46.5% | Massive daily bars |
| 10-year Treasury | 5.04% on 2026-12-24 | FMP treasury rates (config uses 5.06%, 2026-12-02) |
| Equity risk premium | 5.0% | `config/framework.yaml` (Kroll); FMP 4.46% is a cross-check |
| Beta | 1.0 | Default. The measured 24-month beta vs SPY is -0.06 with an R-squared near zero: the stock's own fall swamps the market, so it says nothing. FMP's 0.967 is a cross-check |

## Balance sheet and shares, pro forma to 2026-12-28
| Item | Value | Source |
|---|---|---|
| Cash incl. restricted, Oct 31 | 1,478.319 | 10-Q |
| Treasury bills (available for sale) | 773.694 | 10-Q |
| Buybacks Nov 1 - Dec 8 | -1,165.8 for 36,775,910 shares | 10-Q |
| Term Loan A, drawn 2026-12-18 | +1,750.0 cash, -1,750.0 debt | Loan |
| Buyback excise tax, 1%, unpaid | -18.9 | [DERIVED] 1% x (719.649 + 1,165.8) |
| Redeemable minority interest (Purple Wave) | -15.4 | 10-Q |
| **Net cash** | **1,051.9** | [DERIVED]; operating leases (134.9) stay in operating cost, finance receivables (225.5) stay an operating asset |
| Shares, Dec 8 | 872,262,440 | 10-Q cover |
| **Share gap** | 901.785 - 36.776 = 865.009, not 872.262 | Explained on 2026-12-28: the cover count lags buybacks. [Q2 FY2026 10-Q](https://www.sec.gov/Archives/edgar/data/900075/000119312526088593/cprt-20260131.htm): cover 963.308 on Mar 2, 2026, after 24.262 had been bought since Jan 31 (963.291). [Q3 10-Q](https://www.sec.gov/Archives/edgar/data/900075/000119312526245578/cprt-20260430.htm): 925.811 at Apr 30. The card and the 10-year memo keep the cover count (value about 0.8% too low); the 200,000-path model uses 865.0 |
| Dilution at $34.14 | 12.6M: 6.514 share units, 14.679M options at $26.21, 4.843M at $23.67, CEO tranche 1 (5M at $26.27) | 10-Q; Proxy; treasury stock method |
| **shares_mn** | **884.82** | [DERIVED] |

## revenue0 and fcf0 (a full year of ACV included)
| Item | Value | Arithmetic |
|---|---|---|
| Copart TTM to Oct 2026, without ACV | 4,690.3 | 4,722.123 - 31.849 stub |
| ACV last 12 months to June 2026 | 801.3 | 759.606 + 418.133 - 376.400 |
| **revenue0** | **5,491.6** | sum |
| FY2026 FCF after stock pay and without interest income | 1,081.5 | 1,604.492 - 337.363 - 38.818 - 181.923 x (1 - 19.3%) |
| TTM, same basis, less the ACV cash timing item | 943.4 | 1,497.294 - 318.802 - 55.305 - 43.337 - 169.928 x (1 - 19.7%) |
| Average of the two | 1,012.4 | smooths a tax receivable and working capital |
| ACV, after stock pay | about -61 | operating cash 38.9 - capex and software about 47 [ESTIMATE, first half x 2] - stock pay 53.1 |
| **fcf0** | **951.0** [ESTIMATE] | 1,012.4 - 61 |

The 55.305 is the gap between the ACV cash outflow in the release (1,662.107) and the 10-Q (1,717.412), offset in operating cash (372.750 vs 428.055). True cost of ACV: 1,849.683 - 70.382 cash bought + 175.123 debt repaid = **1,954.4**.

## Ethics and eligibility (each search run 2026-12-28, one regulator per search)
| Regulator | Result |
|---|---|
| SEC | No enforcement action found |
| FTC | None against Copart. A private class action (Cohen v. Copart, C.D. Cal.) is pending: an allegation, not a regulator finding |
| CFPB (Copart, ACV Capital) | None found |
| State attorneys general | None found for deceptive practice. A 2022 California hazardous-waste settlement with district attorneys ($800K) is environmental and older than 3 years |
| DOJ | The 10-Q (Note 12) says the money-laundering investigation is closed with no further action |
| UK CMA | GBP 2.5M penalty, December 2023, for breaching an interim order in the Hills Motors merger. Not deceptive practice |
| ASA (UK), and ACV at the FTC, SEC and state level | None found |

Allowed. A search cannot prove a negative: re-check at each re-value. ACV Capital makes inventory loans to dealers, not consumer or payday loans.

## Build sheet for `model.json` (written 2026-12-28, before the first run)
Year 3 is December 2029. Starting EV/FCF = (34.14 x 884.82 - 1,051.9) / 951 = 30.7x.

| Scenario | Chance | Growth y1 to y3 | FCF margin y3 | EV/FCF y3 | Why |
|---|---|---|---|---|---|
| Bad | 25% | 0% to 2% | 15.5% | 15x | US insurance units keep falling after the lost customer drops out of the comparison; cost per car keeps rising faster than fees; ACV stays near break-even. 15x is below every quarter-end in 10 years (highest FCF yield 4.70%, about 21x) |
| Weak | 25% | 3% to 4% | 17.5% | 19x | Units flat, fees match costs. The margin is today's 17.3% |
| Expected | 30% | 5% to 6% | 19.0% | 23x | Units +1.5-2% and fees +3% after the lap, international +8%, ACV margin to about 6%. 23x is about the trough multiple of the last three quarters (FCF yield 4.3-4.7%) |
| Strong | 20% | 8% to 9% | 21.5% | 28x | A carrier returns, total losses rise 0.7 points a year, US margin back above FY2024, ACV synergies. 28x is still far under the 10-year median (FCF yield about 2.0%) |

Share change -3% to -4% a year: about the FCF, at the modelled price. The CEO's other option tranches ($34.94, $43.61, $52.54) are priced in the 10-year model; at the Strong value they cost about 1% more.

## Build sheet for `ic_assumptions.json` (written before the first run)
FY2027 starts from Q1 actuals: US insurance units -7.1%, US unit cost +12.9% group-wide, international service +15.5%. The lost customer is assumed to lap in early 2027 `[ESTIMATE]`: [a student report](https://www.kenan-flagler.unc.edu/wp-content/uploads/2026/11/Equity_Team15_Universe_CPRT.pdf) dates the shift to January 2026 and names Progressive; Copart has not confirmed either. Base margins return the US business from 34.6% to about 40.7% by FY2036, below FY2023 (42.9%) and FY2024 (41.2%).

## Changes after the first run
| Date | File | Change | Reason | Effect |
|---|---|---|---|---|
| 2026-12-28 | `ic_assumptions.json` | Working capital 2% to 20% of new revenue | The 2% was not checked. FY2021-26: (net income + D&A + stock pay - operating cash) = 541.5 on 2,460.6 of new revenue = 22% | Base $30.04 to $29.65 |
| 2026-12-28 | `ic_assumptions.json` | Bull exit EV/EBITDA 13.0x to 11.0x | 13.0x needs 5.3% growth forever, above the 4.5% ceiling set for nominal GDP. 11.0x needs 4.2% | Bull $45.11 to $42.03 |

Both changes lower fair value. `model.json` is unchanged since its first run.

## Files for the 10-year IC memo
| File | What |
|---|---|
| `ic_memo.md` | The memo. Built from `ic_memo.tmpl.md` by `ic_tables.py`; edit the template, never the memo |
| `ic_model.py`, `ic_assumptions.json` | The model and its judgment inputs |
| `ic_model.xlsx` | The same model with live formulas (`ic_xlsx.py`). Recalculated in LibreOffice on 2026-12-28: all three cases match Python |
| `ic_numbers.json` | Every computed number |

The weights, segment multiples, exit multiples, tail shocks and entry prices in `ic_tables.py` and the memo are `[ASSUMPTION]`. Peer and historical multiples are MetricDuck vendor figures at 2026-12-24 (cross-check only). The 200,000-path model is separate: `models/cprt_mc_200k.py`, inputs in `data/cprt_mc_calibration.json`, memo in `memos/cprt_mc_200k_fair_value.md`.

Other secondary sources: the uninsured-driver figures come from a search summary of [MoneyGeek](https://www.moneygeek.com/insurance/auto/uninsured-motorist-statistics/); the study itself was not read. Not found: consensus estimates (data plan), the lost customer's name and start date from Copart, carrier volume splits from a filing.
