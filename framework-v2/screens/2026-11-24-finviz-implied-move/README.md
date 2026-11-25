# Finviz screen + implied earnings move, 2026-11-24

Research only. Not investment advice. Prices: Massive daily closes, 2026-11-24.

## Bottom line (bad news first)
- **Most of these 25 names have options too thin to read.** Only 2 have clean data (grade A with a real event premium): **PATH** and **MU**. *(Numbers corrected 2026-11-25; see Method step 2.)* Eight more have a number, but with thin or stale legs (grade C/D). Fifteen could not be computed.
- **MKTX is not an earnings trade.** ICE agreed on 2026-07-30 to buy it for **$167 cash**, closing expected in the first half of 2027 ([ICE release](https://ir.theice.com/press/news-details/2026/Intercontinental-Exchange-to-Acquire-MarketAxess-Creating-a-Premier-Fixed-Income-Marketplace/default.aspx)). At $165.42 the remaining spread is 0.95%.
- **MNTN fell 51.7% around its 2026-11-04 report.** Its average past earnings move is 22.9%: the biggest event risk in the list.
- No name here has evidence of an edge. The engine's own rule applies: an implied move is only useful if we have evidence the real move will differ. **Not enough evidence** for any trade.

## Where the list came from
Finviz, 7 filters, verified live in the browser: market cap over $300M, Debt/Equity under 0.3, current ratio over 1.5, ROIC over 15%, P/E under 25, P/FCF under 20, 3-year sales growth positive. Then split by sector: Technology (15) and Financial (10).
```
https://finviz.com/screener/stocks?v=111&f=cap_smallover,fa_debteq_u0.3,fa_curratio_o1.5,fa_roi_o15,fa_pe_u25,fa_pfcf_u20,fa_sales3years_pos,sec_technology
https://finviz.com/screener/stocks?v=111&f=cap_smallover,fa_debteq_u0.3,fa_curratio_o1.5,fa_roi_o15,fa_pe_u25,fa_pfcf_u20,fa_sales3years_pos,sec_financial
```
Rule check against `CLAUDE.md`:
- **MNTN** fails the $500M market-value floor ($369.9M on Finviz).
- **XZO** traded $2.6M on 2026-11-24, under the $5M a day rule. That's one day's volume × price only.
- MU, SKHY, SNDK, INFY, CTSH, ZM and TROW pass this framework, but they sit above the $15B ceiling of the repo's bulletproof screen.
- None is in a banned category.

## Results
**Implied earnings move** = the size of move the options market prices for the earnings day alone. **Score** = implied move ÷ average past earnings move. Below 0.8: the options price a smaller move than history. Above 1.2: a bigger one.

| Ticker | Next report (estimate) | Price | Implied earnings move | Range priced | Past avg move | Score | Quality |
|---|---|---|---|---|---|---|---|
| PATH | ~2026-12-03 | 11.98 | 11.0% | 10.66 – 13.30 | 9.8% | 1.12 in line | A |
| MU | ~2026-12-16 | 629.79 | 4.6% | 600.79 – 658.79 | 7.4% | 0.62 cheap | A* |
| NXT | ~2027-01-26 | 65.76 | 10.4% | 58.91 – 72.61 | 10.5% | 0.99 in line | C |
| LOGI | ~2027-01-26 | 100.16 | 6.4% | 93.78 – 106.54 | 5.0% | 1.29 rich | C |
| TROW | ~2027-02-03 | 103.09 | 6.1% | 96.81 – 109.37 | 3.8% | 1.60 rich | C |
| CTSH | ~2027-02-03 | 60.98 | 7.7% | 56.30 – 65.66 | 4.2% | 1.82 rich | D |
| FRSH | ~2027-02-09 | 12.76 | 14.7% | 10.88 – 14.64 | 4.5% | 3.26 rich | C |
| ZM | ~2027-02-25 | 88.40 | 3.0% | 85.79 – 91.01 | 9.3% | 0.32 cheap | D |
| INFY | ~2027-01-15 | 12.49 | 6.0% | 11.74 – 13.24 | MISSING | – | C |
| ETOR | ~2027-02-10 | 18.92 | 9.5% | 17.12 – 20.72 | MISSING | – | D |
| SKHY | ~2027-01-28 | 111.98 | none visible | – | MISSING | – | B* |
| SNDK | ~2027-01-28 | 77.95 | none visible | – | 10.7% | – | A* |

\* MU, SKHY and SNDK: the stocks fell about 10–11% on 2026-11-24, so the near-term options are pricing a lot of everyday movement. The method subtracts that everyday movement, which leaves little or no earnings premium. Treat these numbers as unreliable until volatility settles.

**Could not compute** (reason in `implied_move_scores.csv`): AII (no options), MKTX (cash deal), SEIC, CRUS, HCI, SII, MIAX, SLDE, ITRN (no trades in the at-the-money options), and INOD, RELY, XZO, MNTN (no listed expiry spans the next report yet). For INOD, RELY, XZO and MNTN, the near-term move is shown instead.

Past average earnings moves for names without an implied move: MNTN 22.9%, INOD 16.2%, RELY 14.0%, XZO 9.9%, AII 9.0%, SLDE 7.5%, HCI 6.1%, CRUS 5.2%, MIAX 4.3%, SEIC 3.8%.

## Quality grades
- **A:** both expiries, all four option prices traded on 2026-11-24 with real volume.
- **B:** 1–2 fixes (one stale price adjusted, a parity fill or a thin trade).
- **C:** 3–4 fixes.
- **D:** 5 or more, or the report date itself is unknown.

## Method
1. **Straddle:** at-the-money call + put for the expiry just before the estimated report and the expiry just after. Prices are Massive daily closes. A stale price is moved by half the stock's change since it last traded. A missing leg is filled from put-call parity at 4%, with no dividends.
2. **Move to expiry:** `engine.earnings.implied_move` = straddle ÷ price. A straddle pays the size of the move, so its price is the market's average absolute move, directly comparable with past average moves. (Corrected 2026-11-25: the first run used 0.8 × straddle, which understated every move by 20%. All numbers on this page are the corrected ones.)
3. **Earnings-only move:** the earlier expiry sets the normal move per trading day. The earnings day is whatever the later expiry prices beyond that: `m_event² = m_post² − (m_pre² / N_pre) × (N_post − 1)`.
4. **Past moves:** close before the release date to close after, for up to the last 8 reports. Release dates come from SEC 8-K Item 2.02 filings and IR calendars via MetricDuck. This 2-day window adds about one normal day of movement, so past moves are slightly overstated.

## Estimates, proxies and limits
- **Report dates are estimates:** the same quarter last year plus one year. None is confirmed. Foreign issuers (INFY, SKHY, ETOR, SII, ITRN) have no SEC cadence on file.
- **Option prices are last trades, not quotes.** Massive's chain snapshot, implied-volatility history and earnings calendar aren't on this plan, so bid/ask spreads weren't available.
- **Most legs traded under 20 contracts.** One trade can move the result a lot. FRSH's 3.26 and ZM's 0.32 are probably noise.
- **Missing:** the engine's surprise score (8 quarters of EPS per name) wasn't run.
- **Missing:** 3-year valuations (`valuation-3y`) weren't run.

## Files
| File | What it holds |
|---|---|
| `stocks.csv` | Prices, recent closes, 60-day daily volatility, estimated report dates and their basis |
| `option_closes.csv` | Every option price used, with trade date and volume |
| `hist_earnings_moves.csv` | Past earnings moves |
| `implied_move_score.py` | The calculation |
| `implied_move_scores.csv` | The output |

Rerun from `framework-v2/`:
```
python3 screens/2026-11-24-finviz-implied-move/implied_move_score.py
```

## Follow-up (2026-11-24)
Ranked on FCF after stock pay, RELY was the strongest growth name and got a full 3-year report ([report](../../coverage/RELY/report-2026-11-24.md)). The financial names were then valued on 3-year models. After the 2026-11-25 growth-model fix (kept cash now counts; buybacks cost cash): **RELY is at its buy level (buy below $21.44, price $21.46)**; no other name clears 15% a year. See `portfolio/watchlist.md`. See `portfolio/watchlist.md`. XZO fails the liquidity floor; ETOR and SII have stale (2025) data; MKTX is being bought for cash.
