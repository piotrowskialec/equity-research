# Fair value board: 2026-12-08

*Closes from `watchlist/prices/2026-12-08.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | YELP | $19.59 | $24.37 | +19.6% | 67% | $13.67 | $26.32 | FAIRLY VALUED* |
| 2 | GNTX | $19.63 | $22.34 | +12.1% | 60% | $11.82 | $23.07 | FAIRLY VALUED |
| 3 | KURA | $7.33 | $8.49 | +13.6% | 57% | $2.18 | $8.75 | FAIRLY VALUED |
| 4 | NMIH | $37.56 | $38.68 | +2.9% | 55% | $19.85 | $37.16 | FAIRLY VALUED |
| 5 | AII | $30.57 | $30.09 | -1.6% | 48% | $15.02 | $30.91 | FAIRLY VALUED |
| 6 | MIAX | $38.67 | $37.61 | -2.8% | 48% | $16.70 | $38.06 | FAIRLY VALUED |
| 7 | LULU | $96.12 | $90.96 | -5.7% | 45% | $56.46 | $102.50 | FAIRLY VALUED |
| 8 | HCI | $184.11 | $168.14 | -9.5% | 44% | $43.48 | $164.27 | FAIRLY VALUED |
| 9 | RELY | $24.67 | $20.71 | -19.1% | 39% | $5.26 | $21.41 | FAIRLY VALUED |
| 10 | AX | $82.98 | $75.44 | -10.0% | 38% | $38.56 | $74.73 | FAIRLY VALUED |
| 11 | SEIC | $107.52 | $97.17 | -10.7% | 38% | $63.54 | $99.97 | FAIRLY VALUED |
| 12 | JKHY | $162.39 | $148.76 | -9.2% | 37% | $102.76 | $150.86 | FAIRLY VALUED |
| 13 | SLDE | $24.92 | $20.68 | -20.5% | 35% | $11.09 | $21.57 | FAIRLY VALUED |
| 14 | ACGL | $104.79 | $96.22 | -8.9% | 34% | $63.21 | $93.70 | FAIRLY VALUED |
| 15 | EVER | $29.80 | $23.11 | -28.9% | 33% | $7.25 | $24.26 | FAIRLY VALUED* |
| 16 | CTSH | $64.30 | $54.56 | -17.9% | 32% | $36.07 | $56.90 | FAIRLY VALUED* |
| 17 | TIPT | $17.00 | $14.74 | -15.3% | 32% | $11.13 | $15.26 | FAIRLY VALUED |
| 18 | GAP | $20.38 | $15.85 | -28.6% | 30% | $9.68 | $17.19 | FAIRLY VALUED* |
| 19 | STC ⚑ | $45.17 | $29.64 | -52.4% | 29% | $8.82 | $34.31 | FAIRLY VALUED* |
| 20 | TROW | $101.33 | $84.07 | -20.5% | 29% | $38.73 | $80.65 | FAIRLY VALUED* |
| 21 | KRT ⚑ | $38.05 | $23.73 | -60.3% | 16% | $13.21 | $25.72 | OVERVALUED |
| 22 | SBC ⚑ | $6.53 | $3.45 | -89.2% | 15% | $1.34 | $3.91 | OVERVALUED |
| 23 | MSFT | $476.88 | $237.39 | -100.9% | 3% | $155.63 | $264.02 | OVERVALUED |

0 UNDERVALUED, 20 FAIRLY VALUED, 3 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.6): YELP, EVER, CTSH, GAP, STC, TROW. See each card.

⚑ Open eligibility question (ethics): STC: Ethics question for the user: Texas Department of Insurance consent order 2025-9573 (2025-10-24, $75,000 penalty) against Stewart Title Company. Findings include consumers signing waivers whose disclosure said escrow funds were in non-interest-bearing accounts while at least $528,039.79 of interest from 14 affiliated agents' accounts went to Stewart's operating account in 2023; settlement statements with unauthorized electronic-delivery fees (company: miscoded courier fees); commingled escrow funds. The conclusions of law cite escrow, licensing and disclosure rules, not a deceptive-practice statute. Is this a regulator finding of deceptive practice (exclude) or a compliance finding (clear)?; KRT: Ethics question for the user: U.S. Customs and Border Protection, EAPA Consolidated Case 7796, final administrative determination H338101 (2024-06-11, affirming the 2024-02-05 determination): Lollicup USA (KRT's operating subsidiary) entered Chinese lightweight thermal paper converted in Taiwan 'by evasion', i.e. 'by means of material and false documents ... or material omissions' (entered as type 01 instead of type 03 AD/CVD entries; AD/CVD case numbers omitted), so anti-dumping and countervailing deposits were not paid. The decision rests on entry classification, not intent, and is to a government, not consumers. KRT paid $1.909M (2025), $0.273M (9M 2026) and $0.788M (Oct 2026); reserve $0.927M. Is this a regulator finding of deceptive practice in the last 3 years (exclude) or a trade-compliance finding (clear)?; SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?

Not valued yet (25 candidates in `watchlist/master.csv`): ADSK, CRUS, DECK, DFIN, DHR, DUOL, EIKN, FICO, GRBK, HST, JANX, KLIC, MLI, NFLX, NVDA, O, OSPN, PCTY, QNST, SPG, SSD, VEEV, WVE, XZO, ZION.
