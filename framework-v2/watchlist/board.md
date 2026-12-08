# Fair value board: 2026-12-07

*Closes from `watchlist/prices/2026-12-07.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | LULU | $96.89 | $134.51 | +28.0% | 74% | $75.32 | $145.23 | FAIRLY VALUED* |
| 2 | YELP | $19.39 | $24.38 | +20.5% | 67% | $13.68 | $26.33 | FAIRLY VALUED* |
| 3 | GNTX | $19.91 | $22.34 | +10.9% | 59% | $11.82 | $23.06 | FAIRLY VALUED |
| 4 | KURA | $7.87 | $8.49 | +7.3% | 57% | $2.18 | $8.75 | FAIRLY VALUED |
| 5 | NMIH | $37.77 | $38.68 | +2.3% | 54% | $19.85 | $37.15 | FAIRLY VALUED |
| 6 | AII | $30.03 | $30.09 | +0.2% | 50% | $15.02 | $30.91 | FAIRLY VALUED |
| 7 | MIAX | $38.72 | $37.61 | -2.9% | 48% | $16.70 | $38.06 | FAIRLY VALUED |
| 8 | HCI | $183.37 | $168.16 | -9.0% | 44% | $43.49 | $164.30 | FAIRLY VALUED |
| 9 | RELY | $24.63 | $20.71 | -18.9% | 39% | $5.26 | $21.41 | FAIRLY VALUED |
| 10 | AX | $82.47 | $75.45 | -9.3% | 39% | $38.56 | $74.73 | FAIRLY VALUED |
| 11 | SEIC | $106.93 | $97.19 | -10.0% | 38% | $63.55 | $99.99 | FAIRLY VALUED |
| 12 | EVER | $28.79 | $23.12 | -24.5% | 36% | $7.25 | $24.27 | FAIRLY VALUED* |
| 13 | SLDE | $24.71 | $20.70 | -19.4% | 36% | $11.09 | $21.59 | FAIRLY VALUED |
| 14 | ACGL | $105.11 | $96.20 | -9.3% | 33% | $63.20 | $93.68 | FAIRLY VALUED |
| 15 | CTSH | $63.88 | $54.57 | -17.1% | 33% | $36.07 | $56.91 | FAIRLY VALUED* |
| 16 | GAP | $20.19 | $15.85 | -27.3% | 30% | $9.69 | $17.19 | FAIRLY VALUED* |
| 17 | TIPT | $17.18 | $14.74 | -16.6% | 30% | $11.13 | $15.26 | FAIRLY VALUED |
| 18 | STC ⚑ | $45.25 | $29.64 | -52.7% | 29% | $8.82 | $34.31 | FAIRLY VALUED* |
| 19 | JKHY | $173.63 | $148.63 | -16.8% | 28% | $102.64 | $150.70 | FAIRLY VALUED* |
| 20 | TROW | $102.76 | $84.04 | -22.3% | 27% | $38.73 | $80.63 | FAIRLY VALUED* |
| 21 | KRT ⚑ | $36.32 | $23.74 | -53.0% | 18% | $13.21 | $25.72 | OVERVALUED |
| 22 | SBC ⚑ | $6.56 | $3.45 | -90.1% | 15% | $1.34 | $3.91 | OVERVALUED |
| 23 | MSFT | $458.57 | $237.42 | -93.1% | 5% | $155.64 | $264.07 | OVERVALUED |

0 UNDERVALUED, 20 FAIRLY VALUED, 3 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.6): LULU, YELP, EVER, CTSH, GAP, STC, JKHY, TROW. See each card.

⚑ Open eligibility question (ethics): STC: Ethics question for the user: Texas Department of Insurance consent order 2025-9573 (2025-10-24, $75,000 penalty) against Stewart Title Company. Findings include consumers signing waivers whose disclosure said escrow funds were in non-interest-bearing accounts while at least $528,039.79 of interest from 14 affiliated agents' accounts went to Stewart's operating account in 2023; settlement statements with unauthorized electronic-delivery fees (company: miscoded courier fees); commingled escrow funds. The conclusions of law cite escrow, licensing and disclosure rules, not a deceptive-practice statute. Is this a regulator finding of deceptive practice (exclude) or a compliance finding (clear)?; KRT: Ethics question for the user: U.S. Customs and Border Protection, EAPA Consolidated Case 7796, final administrative determination H338101 (2024-06-11, affirming the 2024-02-05 determination): Lollicup USA (KRT's operating subsidiary) entered Chinese lightweight thermal paper converted in Taiwan 'by evasion', i.e. 'by means of material and false documents ... or material omissions' (entered as type 01 instead of type 03 AD/CVD entries; AD/CVD case numbers omitted), so anti-dumping and countervailing deposits were not paid. The decision rests on entry classification, not intent, and is to a government, not consumers. KRT paid $1.909M (2025), $0.273M (9M 2026) and $0.788M (Oct 2026); reserve $0.927M. Is this a regulator finding of deceptive practice in the last 3 years (exclude) or a trade-compliance finding (clear)?; SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?

Not valued yet (25 candidates in `watchlist/master.csv`): ADSK, CRUS, DECK, DFIN, DHR, DUOL, EIKN, FICO, GRBK, HST, JANX, KLIC, MLI, NFLX, NVDA, O, OSPN, PCTY, QNST, SPG, SSD, VEEV, WVE, XZO, ZION.
