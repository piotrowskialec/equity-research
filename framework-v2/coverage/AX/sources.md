# AX: first-pass sources (2026-11-25)

**First pass for ranking, not a full valuation-3y report.** Missing:
- ~~ethics searches~~ (done 2026-11-26: no regulator finding);
- credit-loss and commercial-real-estate detail for the Bad case;
- deposit mix.

## Inputs
| Figure | Value | Source |
|---|---|---|
| Price | $87.10, close 2026-11-24 | Massive grouped daily bar |
| Equity / goodwill / intangibles | $3.288794bn (2026-09-30) / $0.144534bn / $0.104987bn (2026-06-30, latest tagged) | [10-Q Q1 FY27](https://www.sec.gov/Archives/edgar/data/1299709/000129970926000083/ax-20260930.htm), 10-K FY2026 |
| Shares | 56.777418M | 10-Q Q1 FY27 |
| Tangible book per share | $53.53 | computed; price ÷ tangible book 1.63x |
| Net income TTM | $507.668M | 10-Qs / 10-K |
| ROE on tangible equity TTM | 18.2% (approximate: start-of-year intangibles taken at the 2026-06-30 level) | computed |
| ROE (total equity) FY2019–2026 | 15.3%, 15.9%, 16.4%, 15.8%, 17.3%, 21.4%, 17.4%, 16.8% | MetricDuck `roe` FY |
| Dividends | none (FY2023–FY2026: 0) | MetricDuck `dividends_paid` |
| Worst 2-year fall, 5 years | −46.25%: $62.165 (2021-11-24) → $33.415 (2023-11-13) | MetricDuck/IEX closes. Massive's 2 years alone showed −34.92% ($86.60 → $56.36, 2024-11-25 → 2025-04-08) |

## Scenarios (judgment)
| | Chance | ROE y1 → y3 | Price ÷ tangible book y3 | Shares / yr |
|---|---|---|---|---|
| Bad | 20% | 4% → 6% | 0.70 | 0% |
| Weak | 25% | 14% → 12% | 1.15 | 0% |
| Expected | 40% | 17% → 15% | 1.40 | 0% |
| Strong | 15% | 18% → 18% | 1.80 | −1% |

## Changes after the first run
| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-25 | `worst_drawdown_2y` | −0.3492 → −0.4625 | Data error: Massive's 2 years miss the 2021–2023 fall | — |
| 2026-11-25 | Bad `roe_y1`, `roe_y3`, `price_to_book_y3` | 0.06, 0.08, 0.85 → 0.04, 0.06, 0.70 | The Bad case (−36%) was no longer as bad as the real fall (−46%). Changed away from a BUY | Bad $55.74 → $43.37; expected 5.9% → 5.0%/yr; buy below $67.96 → $66.33; WATCH both times |

## 5-year drawdown check (2026-11-26)
Re-checked 2026-11-26 in two contiguous MetricDuck windows (2021-11-24..2023-05-31, 2023-06-01..2024-11-27): −46.25% ($62.165 on 2021-11-24 → $33.415 on 2023-11-13) stands; no deeper fall in the gap months. Window extremes in `watchlist/drawdowns/AX.csv`.

| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | “First pass only: ethics searches not done (full re…” → “First pass only (full report not built). Ethics se…” | Ethics searches done | Rating unchanged (WATCH) |

## Ethics searches (2026-11-26, all required searches)
| Where (search words, date 2026-11-26) | Finding | Date | Deceptive practice? | Counts until |
|---|---|---|---|---|
| 10-Q legal note (Note 10) | Derivative suit (BofI, from 2015) dismissed 2025-09-18, on appeal. Three class actions (2023–24) allege Axos Bank's UFB Direct savings-rate representations were false or misleading; partly sent to arbitration, partly back in court | 2026-10-29 | Not a regulator finding. **Watch**: private claims of misleading advertising | — |
| CFPB (`"Axos Bank" OR "Axos Financial" CFPB lawsuit OR consent order`) | None | — | — | — |
| SEC and OCC (`"Axos Financial" OR "Axos Bank" SEC OR OCC ... enforcement 2023 ...`) | None (FDIC items are rulemaking comments; a $21M FINRA arbitration accrual at Axos Clearing is private, per secondary reports) | — | — | — |
| FTC (`"Axos" site:ftc.gov`) | None | — | — | — |
| State attorneys general (`"Axos" "attorney general" settlement deceptive`) | None (results are private class actions) | — | — | — |

No regulator finding of deceptive practice. ([10-Q](https://www.sec.gov/Archives/edgar/data/1299709/000129970926000083/ax-20260930.htm))

## Filings after the model (checked 2026-12-18)
| Filing | What | Model effect |
|---|---|---|
| 8-K [0001299709-26-000094](https://www.sec.gov/Archives/edgar/data/1299709/000129970926000094/0001299709-26-000094-index.htm) (2026-12-17, Item 8.01) | Board added $100M to the share repurchase program; about $46M was left at 2026-12-15. No start or end date. | None: an authorization, not a purchase. |
