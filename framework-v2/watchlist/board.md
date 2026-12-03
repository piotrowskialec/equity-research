# Fair value board: 2026-12-01

*Closes from `watchlist/prices/2026-12-01.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | LULU | $103.89 | $137.12 | +24.2% | 71% | $74.09 | $148.07 | FAIRLY VALUED* |
| 2 | YELP | $19.61 | $24.51 | +20.0% | 67% | $13.11 | $26.49 | FAIRLY VALUED |
| 3 | GNTX | $19.89 | $22.64 | +12.1% | 61% | $11.18 | $23.24 | FAIRLY VALUED |
| 4 | NMIH | $37.59 | $38.68 | +2.8% | 54% | $18.62 | $36.91 | FAIRLY VALUED |
| 5 | AII | $28.89 | $30.03 | +3.8% | 53% | $13.83 | $30.75 | FAIRLY VALUED |
| 6 | MIAX | $38.76 | $39.35 | +1.5% | 51% | $17.05 | $39.72 | FAIRLY VALUED |
| 7 | RELY | $23.34 | $21.42 | -8.9% | 44% | $5.25 | $22.17 | FAIRLY VALUED |
| 8 | HCI | $186.51 | $168.39 | -10.8% | 43% | $32.10 | $162.22 | FAIRLY VALUED |
| 9 | SEIC | $104.69 | $98.00 | -6.8% | 42% | $62.77 | $100.83 | FAIRLY VALUED |
| 10 | EVER | $28.09 | $24.66 | -13.9% | 41% | $8.20 | $25.97 | FAIRLY VALUED |
| 11 | SLDE | $24.30 | $20.66 | -17.6% | 37% | $10.49 | $21.52 | FAIRLY VALUED |
| 12 | CTSH | $62.70 | $54.52 | -15.0% | 34% | $34.55 | $56.78 | FAIRLY VALUED |
| 13 | AX | $86.17 | $75.47 | -14.2% | 34% | $36.26 | $74.31 | FAIRLY VALUED |
| 14 | ACGL | $105.62 | $96.13 | -9.9% | 32% | $61.10 | $93.23 | FAIRLY VALUED |
| 15 | TROW | $104.77 | $88.52 | -18.4% | 30% | $40.02 | $84.52 | FAIRLY VALUED* |
| 16 | SBC | $5.95 | $3.90 | -52.4% | 24% | $1.62 | $4.34 | OVERVALUED* |
| 17 | MSFT | $475.46 | $236.48 | -101.1% | 4% | $150.99 | $263.92 | OVERVALUED |

0 UNDERVALUED, 15 FAIRLY VALUED, 2 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.3-0.9): LULU, TROW, SBC. See each card.

Not valued yet (31 candidates in `watchlist/master.csv`): ADSK, CRUS, DECK, DFIN, DHR, DUOL, EIKN, FICO, GAP, GRBK, HST, JANX, JKHY, KLIC, KRT, KURA, MLI, NFLX, NVDA, O, OSPN, PCTY, QNST, SPG, SSD, STC, TIPT, VEEV, WVE, XZO, ZION.
