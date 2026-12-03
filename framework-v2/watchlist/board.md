# Fair value board: 2026-12-02

*Closes from `watchlist/prices/2026-12-02.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | LULU | $103.91 | $134.28 | +22.6% | 69% | $75.15 | $144.99 | FAIRLY VALUED* |
| 2 | YELP | $19.68 | $24.36 | +19.2% | 66% | $13.67 | $26.32 | FAIRLY VALUED* |
| 3 | GNTX | $19.75 | $22.34 | +11.6% | 60% | $11.82 | $23.07 | FAIRLY VALUED |
| 4 | NMIH | $37.73 | $38.68 | +2.5% | 54% | $19.85 | $37.15 | FAIRLY VALUED |
| 5 | AII | $29.05 | $30.09 | +3.5% | 53% | $15.02 | $30.91 | FAIRLY VALUED |
| 6 | MIAX | $39.15 | $37.61 | -4.1% | 47% | $16.71 | $38.06 | FAIRLY VALUED |
| 7 | HCI | $184.34 | $168.14 | -9.6% | 44% | $43.48 | $164.26 | FAIRLY VALUED |
| 8 | KURA | $8.61 | $8.49 | -1.5% | 43% | $2.18 | $8.75 | FAIRLY VALUED |
| 9 | RELY | $23.34 | $20.72 | -12.6% | 43% | $5.26 | $21.42 | FAIRLY VALUED |
| 10 | SLDE | $23.75 | $20.77 | -14.3% | 39% | $11.11 | $21.67 | FAIRLY VALUED |
| 11 | SEIC | $106.29 | $97.21 | -9.3% | 39% | $63.56 | $100.01 | FAIRLY VALUED |
| 12 | EVER | $28.50 | $23.12 | -23.3% | 36% | $7.25 | $24.27 | FAIRLY VALUED* |
| 13 | AX | $85.59 | $75.44 | -13.5% | 34% | $38.56 | $74.72 | FAIRLY VALUED |
| 14 | CTSH | $63.88 | $54.57 | -17.1% | 33% | $36.07 | $56.91 | FAIRLY VALUED* |
| 15 | ACGL | $106.23 | $96.12 | -10.5% | 31% | $63.16 | $93.60 | FAIRLY VALUED |
| 16 | TROW | $104.01 | $84.02 | -23.8% | 25% | $38.72 | $80.61 | FAIRLY VALUED* |
| 17 | SBC ⚑ | $6.24 | $3.45 | -80.7% | 18% | $1.34 | $3.91 | OVERVALUED |
| 18 | MSFT | $476.54 | $237.39 | -100.7% | 3% | $155.63 | $264.02 | OVERVALUED |

0 UNDERVALUED, 16 FAIRLY VALUED, 2 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.6): LULU, YELP, EVER, CTSH, TROW. See each card.

⚑ Open eligibility question (ethics): SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?

Not valued yet (30 candidates in `watchlist/master.csv`): ADSK, CRUS, DECK, DFIN, DHR, DUOL, EIKN, FICO, GAP, GRBK, HST, JANX, JKHY, KLIC, KRT, MLI, NFLX, NVDA, O, OSPN, PCTY, QNST, SPG, SSD, STC, TIPT, VEEV, WVE, XZO, ZION.
