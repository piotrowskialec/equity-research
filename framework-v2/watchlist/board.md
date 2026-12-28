# Fair value board: 2026-12-24

*Closes from `watchlist/prices/2026-12-24.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | LULU | $96.18 | $134.53 | +28.5% | 75% | $75.33 | $145.25 | UNDERVALUED* |
| 2 | YELP | $18.24 | $24.44 | +25.4% | 72% | $13.72 | $26.40 | FAIRLY VALUED* |
| 3 | GNTX | $20.10 | $22.33 | +10.0% | 58% | $11.82 | $23.06 | FAIRLY VALUED |
| 4 | AII | $29.45 | $30.09 | +2.1% | 52% | $15.02 | $30.91 | FAIRLY VALUED |
| 5 | NMIH | $38.25 | $38.67 | +1.1% | 52% | $19.85 | $37.14 | FAIRLY VALUED |
| 6 | SEIC | $100.71 | $97.37 | -3.4% | 46% | $63.68 | $100.17 | FAIRLY VALUED |
| 7 | MIAX | $39.74 | $37.61 | -5.7% | 46% | $16.71 | $38.07 | FAIRLY VALUED |
| 8 | HCI | $181.00 | $168.29 | -7.6% | 45% | $43.50 | $164.41 | FAIRLY VALUED |
| 9 | AX | $80.82 | $75.45 | -7.1% | 41% | $38.56 | $74.74 | FAIRLY VALUED |
| 10 | CTSH | $60.64 | $54.64 | -11.0% | 38% | $36.13 | $56.99 | FAIRLY VALUED |
| 11 | EVER | $28.14 | $23.12 | -21.7% | 37% | $7.25 | $24.27 | FAIRLY VALUED |
| 12 | ACGL | $103.32 | $96.34 | -7.2% | 37% | $63.26 | $93.81 | FAIRLY VALUED |
| 13 | TROW | $95.12 | $84.11 | -13.1% | 37% | $38.73 | $80.74 | FAIRLY VALUED* |
| 14 | RELY | $27.39 | $20.69 | -32.4% | 32% | $5.27 | $21.40 | FAIRLY VALUED* |
| 15 | SLDE | $26.65 | $20.54 | -29.7% | 29% | $11.07 | $21.43 | FAIRLY VALUED* |
| 16 | SBC ⚑ | $6.33 | $3.45 | -83.4% | 17% | $1.34 | $3.91 | OVERVALUED |
| 17 | CPRT | $34.14 | $23.55 | -45.0% | 14% | $15.24 | $24.63 | OVERVALUED |
| 18 | MSFT | $466.63 | $237.40 | -96.6% | 4% | $155.64 | $264.05 | OVERVALUED |

1 UNDERVALUED, 14 FAIRLY VALUED, 3 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.6): LULU, YELP, TROW, RELY, SLDE. See each card.

⚑ Open eligibility question (ethics): SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?

Not valued yet (31 candidates in `watchlist/master.csv`): ADSK, CRUS, DECK, DFIN, DHR, DUOL, EIKN, FICO, GAP, GRBK, HST, JANX, JKHY, KLIC, KRT, KURA, MLI, NFLX, NVDA, O, OSPN, PCTY, QNST, SPG, SSD, STC, TIPT, VEEV, WVE, XZO, ZION.
