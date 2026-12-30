# OSPN sources (OneSpan Inc.: authentication, mobile app security, e-signature), collected 2026-12-30

Market date 2026-12-29 (`tools/market_date.py`). Every number carries its source. Estimates are labelled. Research only, not advice.

## Filings used
| Filed | Form | What |
|---|---|---|
| 2026-02-26 | 10-K FY2025 | [0001044777-26-000008](https://www.sec.gov/Archives/edgar/data/1044777/000104477726000008/ospn-20251231.htm) |
| 2026-04-30 | 10-Q Q1 2026 | [0001044777-26-000019](https://www.sec.gov/Archives/edgar/data/1044777/000104477726000019/ospn-20260331.htm) |
| 2026-06-05 | 8-K 5.07 | 2019 Omnibus Plan +2,000,000 shares approved |
| 2026-08-04 | 10-Q Q2 2026 | [0001044777-26-000040](https://www.sec.gov/Archives/edgar/data/1044777/000104477726000040/ospn-20260630.htm) |
| 2026-10-29 | 8-K earnings | Q3 2026 release, [ex-99.1](https://www.sec.gov/Archives/edgar/data/0001044777/000104477726000051/ospnex-991q32026.htm) (Issuer-published) |
| 2026-10-29 | 10-Q Q3 2026 | [0001044777-26-000053](https://www.sec.gov/Archives/edgar/data/1044777/000104477726000053/ospn-20260930.htm) |
No OSPN filing from 2026-10-30 to 2026-12-30 07:45 ET (MetricDuck `list_filings`, `list_recent_filings`).

## Price
- Close **$27.05** on 2026-12-29 (Massive grouped daily bar, `watchlist/prices/2026-12-29.csv`; MetricDuck/IEX $27.05). Day value traded $15.5M.
- MetricDuck `get_stock_price` 2025-07-01..2026-12-29: low **$10.165 (2026-03-27)**, high in window $27.05 (2026-12-29): **+166%** from the low. Steps: 2025-10-31 −25% ($15.505 → $11.39, Q3 2025 results day); 2026-10-30 **+26.9%** ($20.21 → $25.64, Q3 2026 results and raised guidance). Last 20 sessions (2026-11-30 $24.015 → $27.05): +12.6%, under the 15% rule-10 threshold. No deal or company news found for December (web search, 2026-12-30: a 52-week-high alert on 2026-12-21; four analysts' average target $23.50, comparison only).
- Trough multiple (ESTIMATE): at $10.165, 36.98M shares (Q1 2026 balance sheet) = $375.9M; cash $49.754M, no debt → EV ≈ $326M ÷ FY2025 FCF after stock pay $39.3M ≈ **8.3x**.

## Inputs (filed figures, $M; MetricDuck raw_data)
| Item | Value | Source |
|---|---|---|
| Shares outstanding | **36.894789M** at 2026-10-27 | 10-Q Q3 2026 cover (MetricDuck `get_stock_price` shares field); 36.819M at 2026-09-30 |
| Market value | $998.0M = 36.894789 × 27.05 | computed |
| Cash and equivalents | $51.393M at 2026-09-30 ($33.2M held outside the US) | 10-Q balance sheet, MD&A liquidity |
| Revolver borrowing | $5.0M at 2026-09-30, repaid 2026-10-06 | 10-Q MD&A liquidity |
| Acquisition holdback (current liability) | $4.988M | 10-Q XBRL `AcquisitionHoldBackLiabilitiesCurrent` |
| Net cash | **$41.405M** = 51.393 − 5.0 − 4.988 (operating leases left out, as for other names) | computed |
| Enterprise value | $956.6M = 998.0 − 41.4 | computed |
| Goodwill + intangibles | $127.687M + $14.131M (goodwill $103.84M at 2025-12-31: Build38 added $25.962M) | 10-Q |
| Revenue TTM to 2026-09-30 | **$253.213M** = 62.915 (Q4 25) + 65.947 (Q1 26) + 60.466 (Q2 26) + 63.885 (Q3 26) | MetricDuck quarterly |
| Operating cash flow TTM | 57.131 = 12.569 + 28.172 − 0.103 + 16.493 | same |
| Capex TTM (incl. capitalized software) | 12.467 = 2.941 + 3.120 + 3.177 + 3.229 | same |
| Stock pay TTM | 12.397 = 1.595 + 1.876 + 3.442 + 5.484 | same |
| Dividends | $0.13 a quarter; paid $4.846M in Q3 2026 | cash flow statement |
| Buybacks | 9M 2026 $8.297M; FY2025 $13.142M | Q3 release cash flow; 10-K |
| Cash taxes | $7.0M paid in 9M 2026; 2026 effective rate ~20% | 10-Q income-tax note |

Annual history (10-Ks; MetricDuck annual raw_data):
| FY | Revenue | Op margin | FCF (OCF − capex) | Stock pay | FCF after stock pay | margin |
|---|---|---|---|---|---|---|
| FY2021 | 214.481 | −12.2% | −4.914 | 4.354 | −9.268 | −4.3% |
| FY2022 | 219.006 | −12.4% | −10.755 | 8.642 | −19.397 | −8.9% |
| FY2023 | 235.106 | −12.3% | −23.219 | 14.252 | −37.471 | −15.9% |
| FY2024 | 243.179 | 18.4% | 46.422 | 8.955 | 37.467 | 15.4% |
| FY2025 | 243.180 | 19.9% | 50.495 | 11.196 | 39.299 | 16.2% |
| TTM 2026-09 | 253.213 | 17.5% (est., quarterly sum) | 44.664 | 12.397 | 32.267 | 12.7% |
Profitable only since the 2024 restructuring; three loss years before it. FY2025 net income $72.904M includes a deferred-tax benefit ($30.382M deferred tax line, valuation-allowance release): not in FCF.

## Growth (what is organic)
- Revenue 9M 2026 $190.298M vs $180.265M (+5.6%): includes Build38 (closed 2026-02-27, $37.874M; results "not material") and Nok Nok Labs (closed 2025-06-04, $19.2M). FX added $2.9M to Cybersecurity in 9M. Organic growth ex-FX and deals is therefore **about 3-4% (ESTIMATE)**; not disclosed.
- Mix 9M 2026: subscription $150.881M (+11.6%), perpetual maintenance and services $6.940M (−32%), hardware $32.477M (−6.7%) (10-Q revenue table).
- Q3 2026 release (Issuer-published): ARR **$195.5M, +9%**; NRR 105%; Adjusted EBITDA $19.3M. FY2026 guide raised: revenue **$254-258M**, ARR $197-201M, Adjusted EBITDA $72-76M. No 2027 guidance.

## fcf0 (ESTIMATE, trailing 12 months to 2026-09-30)
- FCF 57.131 − 12.467 = 44.664; less stock pay 12.397 = **32.267** (12.7% of revenue).
- Less after-tax interest on net cash before the holdback: (51.393 − 5.0) × 4.0% × (1 − 20%) = **1.485** (4.0% yield an ESTIMATE).
- **fcf0 = 32.267 − 1.485 = 30.782** (12.2% of TTM revenue). EV / fcf0 = **31.1x**.
- Working capital: Q4 2025 receivables build (−$29.1M) reversed in Q1 2026 (+$24.0M); both sit inside the TTM, so the net effect is small. Stock pay is rising (Q3 2026 $5.484M, ~$22M annualized; 2,000,000 new plan shares approved 2026-06-05): the TTM may understate it.
- Cash taxes are paid at ~20% (above): no expiring tax shield (rule 25).

## Scenario build sheet (judgment; inputs set before the first run)
| Scenario | Chance | Growth y1 / y3 | FCF margin y3 (after stock pay) | EV/FCF y3 | Shares a year | Arithmetic and reason |
|---|---|---|---|---|---|---|
| Bad | 25% | +1% / −2% | 10% | 11x | −0.5% | Hardware keeps falling (−6.7% in 9M), bank budgets tighten, ARR growth halves; revenue ~249 by year 3 (253.2 × 1.01 × 0.995 × 0.98). Margin below the TTM 12.2% as stock pay rises to ~$20M. 11x is above the 8.3x trough multiple of March 2026 |
| Weak | 30% | +4% / +3% | 13% | 15x | −1% | Growth at the organic trend (~3-4%) plus the guide's step; margin near the TTM |
| Expected | 33% | +5.5% / +6% | 16% | 20x | −1% | Year 1 near the FY2026 guide's growth (+5.3% at the midpoint vs FY2025); subscription +11-16% lifts the mix; margin back to FY2025's 16.2%; buybacks ~1% a year as in 2025-2026 (37.95M → 36.82M shares in a year) |
| Strong | 12% | +8% / +10% | 20% | 26x | −1% | ARR growth accelerates past 10% on FIDO/passkeys and Build38 app security; Adjusted EBITDA margin (~29% guided) converts better; multiple still below today's 31x |
- **Multiples (judgment):** EV / FCF after stock pay (rule 22). Today 31.1x, up from ~8.3x at the March 2026 low; no peer table built this run (not enough evidence for a peer multiple).
- **Chances (judgment):** Bad 25% because profitability is only two years old, organic growth is ~3-4% and the stock has re-rated 2.7x in nine months.
- **Dividends:** `dividend_payout_of_fcf` 0.5 (the $19.2M a year is 62% of fcf0).
- **Cost of equity:** beta 1.0 (default; not measured), 10.06%. No premium.
- **Hand check (Bad, year 3):** revenue ≈ 249; × 10% ≈ 25 FCF; × 11 ≈ 274 EV; + net cash 41 + half of ~3 years' FCF kept (~40) − small buybacks ≈ 350 equity / ~36.3M shares ≈ $9.6 + ~$1.1 dividends ≈ $10.7 (engine $10.69); ÷ 1.1006³ = 1.333 → ≈ $8.0 today (engine $8.02).

## Eligibility and ethics (2026-12-30)
Not in `universe.never`: authentication and e-signature software and hardware for banks; no gambling, lending, tobacco or weapons. Searches (web, one regulator per search; rules 24, 41):
| Search | Result |
|---|---|
| SEC: "OneSpan SEC enforcement action settlement" | None found. A 2020 revenue overstatement ($2-2.5M, Q1 2018-Q1 2020) led to a private securities class action (Almendariz v. OneSpan, N.D. Ill. 1:20-cv-04906) and SEC staff comment letters (2023); neither is a regulator finding, and both are older than 3 years |
| FTC: "OneSpan FTC complaint order deceptive" | None found |
| State AGs: "OneSpan attorney general settlement" | None found (a 2020 trademark settlement with Onespin, a private party) |
| CFPB: "OneSpan CFPB consumer financial protection bureau action" | None found |
| Legal proceedings (10-Q Q3 2026 Item 1, Note 17) | Ordinary-course claims; none expected to be material |
**Conclusion:** no regulator finding of deceptive practice in the last 3 years. No `hold_reason`. Limits: one search per regulator; foreign regulators (Belgium, Switzerland, EU, where much of the business sits) not searched because the legal note names none.

## Next event
- Q4 and FY2026 results, **~2027-02-25 (est.)**: FY2025 10-K and release were 2026-02-26 (MetricDuck `list_filings`). Re-value then; FY2027 guidance is the key input.

## Levers tested after the first run (rule 69; model unchanged)
Card: **16%** at correlation 0.6; 7% at 0 and 21% at 1: the verdict holds. Each lever on a scratch copy of `model.json` (`python3 -m engine`):
| Lever | Median fair value | Chance worth more than $27.05 |
|---|---|---|
| Model as filed | $16.25 | 16% |
| Every year-3 multiple −20% | $13.58 | 7% |
| Every year-3 multiple +20% | $18.91 | 25% |
| Every year-3 margin +2 pts | $18.41 | 22% |
| Every year-3 margin −2 pts | $14.14 | 11% |
| Bad 15%, Expected 43% | $18.35 | 20% |
| All generous: multiples +20%, margins +2 pts, Bad 15% | $24.16 | 40% |
| Every year-3 multiple at today's ~30x | $27.34 | 51% |
Only multiples +20% alone reach the 25% line (FAIRLY VALUED by a hair); nothing comes near UNDERVALUED. The year-3 multiple drives fair value most (rank correlation +0.89), then the year-3 margin (+0.86). The price needs the market to keep paying ~30x FCF after stock pay in 2029 for a business growing ~5%: that is what the stock prices. Weakest input: the year-3 multiple, which has no peer table here.

## Changes after the first run
| Input | Old → new | Why | Effect |
|---|---|---|---|
| fcf0_mn | 30.783 → 30.782 | rounding: 32.267 − 1.484576 = 30.782 | none at the cent level |
Process note: the build sheet above was written into this file right after the first engine run (the inputs were fixed before it and not changed, apart from the rounding row). Logged in `docs/lessons-learned.md` 2026-12-30.
