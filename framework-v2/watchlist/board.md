# Fair value board: 2026-12-01

*Closes from `watchlist/prices/2026-12-01.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | LULU | $103.89 | $133.86 | +22.4% | 69% | $70.83 | $144.81 | FAIRLY VALUED* |
| 2 | YELP | $19.61 | $24.31 | +19.3% | 67% | $12.90 | $26.29 | FAIRLY VALUED |
| 3 | GNTX | $19.89 | $22.33 | +10.9% | 59% | $10.88 | $22.94 | FAIRLY VALUED |
| 4 | NMIH | $37.59 | $38.68 | +2.8% | 54% | $18.62 | $36.91 | FAIRLY VALUED |
| 5 | AII | $28.89 | $30.03 | +3.8% | 53% | $13.83 | $30.75 | FAIRLY VALUED |
| 6 | MIAX | $38.76 | $37.60 | -3.1% | 48% | $15.31 | $37.97 | FAIRLY VALUED |
| 7 | HCI | $186.51 | $168.39 | -10.8% | 43% | $32.10 | $162.22 | FAIRLY VALUED |
| 8 | RELY | $23.34 | $20.68 | -12.9% | 42% | $4.50 | $21.43 | FAIRLY VALUED |
| 9 | SEIC | $104.69 | $97.23 | -7.7% | 41% | $62.01 | $100.06 | FAIRLY VALUED |
| 10 | EVER | $28.09 | $23.05 | -21.9% | 37% | $6.58 | $24.35 | FAIRLY VALUED |
| 11 | SLDE | $24.30 | $20.66 | -17.6% | 37% | $10.49 | $21.52 | FAIRLY VALUED |
| 12 | CTSH | $62.70 | $54.52 | -15.0% | 34% | $34.55 | $56.78 | FAIRLY VALUED |
| 13 | AX | $86.17 | $75.47 | -14.2% | 34% | $36.26 | $74.31 | FAIRLY VALUED |
| 14 | ACGL | $105.62 | $96.13 | -9.9% | 32% | $61.10 | $93.23 | FAIRLY VALUED |
| 15 | TROW | $104.77 | $84.11 | -24.6% | 24% | $35.60 | $80.10 | OVERVALUED* |
| 16 | SBC ⚑ | $5.95 | $3.48 | -71.2% | 21% | $1.19 | $3.91 | OVERVALUED* |
| 17 | MSFT | $475.46 | $237.89 | -99.9% | 5% | $152.40 | $265.33 | OVERVALUED |

0 UNDERVALUED, 14 FAIRLY VALUED, 3 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.3-0.9): LULU, TROW, SBC. See each card.

⚑ Open eligibility question (ethics): SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?

Not valued yet (31 candidates in `watchlist/master.csv`): ADSK, CRUS, DECK, DFIN, DHR, DUOL, EIKN, FICO, GAP, GRBK, HST, JANX, JKHY, KLIC, KRT, KURA, MLI, NFLX, NVDA, O, OSPN, PCTY, QNST, SPG, SSD, STC, TIPT, VEEV, WVE, XZO, ZION.
