# Fair value board: 2026-12-01

*Closes from `watchlist/prices/2026-12-01.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | LULU | $103.89 | $134.28 | +22.6% | 69% | $75.15 | $144.99 | FAIRLY VALUED* |
| 2 | YELP | $19.61 | $24.37 | +19.5% | 67% | $13.67 | $26.32 | FAIRLY VALUED* |
| 3 | GNTX | $19.89 | $22.34 | +11.0% | 59% | $11.82 | $23.06 | FAIRLY VALUED |
| 4 | NMIH | $37.59 | $38.68 | +2.8% | 54% | $19.85 | $37.16 | FAIRLY VALUED |
| 5 | AII | $28.89 | $30.09 | +4.0% | 53% | $15.02 | $30.91 | FAIRLY VALUED |
| 6 | MIAX | $38.76 | $37.61 | -3.1% | 48% | $16.70 | $38.06 | FAIRLY VALUED |
| 7 | HCI | $186.51 | $168.07 | -11.0% | 43% | $43.47 | $164.17 | FAIRLY VALUED |
| 8 | RELY | $23.34 | $20.72 | -12.6% | 43% | $5.26 | $21.42 | FAIRLY VALUED |
| 9 | SEIC | $104.69 | $97.25 | -7.6% | 41% | $63.59 | $100.06 | FAIRLY VALUED |
| 10 | EVER | $28.09 | $23.12 | -21.5% | 37% | $7.25 | $24.27 | FAIRLY VALUED |
| 11 | SLDE | $24.30 | $20.74 | -17.2% | 37% | $11.10 | $21.63 | FAIRLY VALUED |
| 12 | CTSH | $62.70 | $54.59 | -14.8% | 34% | $36.09 | $56.94 | FAIRLY VALUED |
| 13 | AX | $86.17 | $75.44 | -14.2% | 34% | $38.56 | $74.72 | FAIRLY VALUED |
| 14 | ACGL | $105.62 | $96.16 | -9.8% | 32% | $63.18 | $93.64 | FAIRLY VALUED |
| 15 | TROW | $104.77 | $84.00 | -24.7% | 24% | $38.71 | $80.60 | OVERVALUED* |
| 16 | SBC ⚑ | $5.95 | $3.45 | -72.3% | 20% | $1.34 | $3.92 | OVERVALUED* |
| 17 | MSFT | $475.46 | $237.39 | -100.3% | 3% | $155.63 | $264.02 | OVERVALUED |

0 UNDERVALUED, 14 FAIRLY VALUED, 3 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.6): LULU, YELP, TROW, SBC. See each card.

⚑ Open eligibility question (ethics): SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?

Not valued yet (31 candidates in `watchlist/master.csv`): ADSK, CRUS, DECK, DFIN, DHR, DUOL, EIKN, FICO, GAP, GRBK, HST, JANX, JKHY, KLIC, KRT, KURA, MLI, NFLX, NVDA, O, OSPN, PCTY, QNST, SPG, SSD, STC, TIPT, VEEV, WVE, XZO, ZION.
