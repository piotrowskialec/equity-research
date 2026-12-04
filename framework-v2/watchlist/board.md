# Fair value board: 2026-12-03

*Closes from `watchlist/prices/2026-12-03.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | LULU | $103.14 | $134.31 | +23.2% | 70% | $75.17 | $145.02 | FAIRLY VALUED* |
| 2 | YELP | $19.10 | $24.39 | +21.7% | 69% | $13.69 | $26.35 | FAIRLY VALUED* |
| 3 | GNTX | $20.30 | $22.33 | +9.1% | 58% | $11.81 | $23.05 | FAIRLY VALUED |
| 4 | NMIH | $37.20 | $38.69 | +3.9% | 56% | $19.86 | $37.17 | FAIRLY VALUED |
| 5 | AII | $29.72 | $30.09 | +1.2% | 51% | $15.02 | $30.91 | FAIRLY VALUED |
| 6 | MIAX | $38.05 | $37.61 | -1.2% | 49% | $16.69 | $38.06 | FAIRLY VALUED |
| 7 | HCI | $185.41 | $168.12 | -10.3% | 44% | $43.48 | $164.21 | FAIRLY VALUED |
| 8 | KURA | $8.57 | $8.49 | -1.0% | 43% | $2.18 | $8.75 | FAIRLY VALUED |
| 9 | RELY | $23.31 | $20.72 | -12.5% | 43% | $5.26 | $21.42 | FAIRLY VALUED |
| 10 | SEIC | $107.97 | $97.16 | -11.1% | 37% | $63.53 | $99.96 | FAIRLY VALUED |
| 11 | EVER | $28.64 | $23.12 | -23.9% | 36% | $7.25 | $24.27 | FAIRLY VALUED* |
| 12 | AX | $84.54 | $75.44 | -12.1% | 36% | $38.56 | $74.72 | FAIRLY VALUED |
| 13 | SLDE | $24.70 | $20.70 | -19.3% | 36% | $11.09 | $21.59 | FAIRLY VALUED |
| 14 | ACGL | $104.36 | $96.26 | -8.4% | 35% | $63.23 | $93.74 | FAIRLY VALUED |
| 15 | CTSH | $64.70 | $54.55 | -18.6% | 31% | $36.06 | $56.89 | FAIRLY VALUED* |
| 16 | TIPT | $17.19 | $14.74 | -16.6% | 30% | $11.13 | $15.26 | FAIRLY VALUED |
| 17 | TROW | $104.54 | $84.01 | -24.4% | 25% | $38.72 | $80.60 | OVERVALUED* |
| 18 | SBC ⚑ | $6.65 | $3.45 | -92.7% | 14% | $1.34 | $3.91 | OVERVALUED |
| 19 | MSFT | $467.11 | $237.40 | -96.8% | 4% | $155.64 | $264.05 | OVERVALUED |

0 UNDERVALUED, 16 FAIRLY VALUED, 3 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.6): LULU, YELP, EVER, CTSH, TROW. See each card.

⚑ Open eligibility question (ethics): SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?

Not valued yet (29 candidates in `watchlist/master.csv`): ADSK, CRUS, DECK, DFIN, DHR, DUOL, EIKN, FICO, GAP, GRBK, HST, JANX, JKHY, KLIC, KRT, MLI, NFLX, NVDA, O, OSPN, PCTY, QNST, SPG, SSD, STC, VEEV, WVE, XZO, ZION.
