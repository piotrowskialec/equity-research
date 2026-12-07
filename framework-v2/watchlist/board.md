# Fair value board: 2026-12-04

*Closes from `watchlist/prices/2026-12-04.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | LULU | $102.56 | $134.33 | +23.6% | 70% | $75.18 | $145.04 | FAIRLY VALUED* |
| 2 | YELP | $19.34 | $24.38 | +20.7% | 68% | $13.68 | $26.34 | FAIRLY VALUED* |
| 3 | KURA | $8.27 | $8.49 | +2.5% | 57% | $2.18 | $8.75 | FAIRLY VALUED |
| 4 | GNTX | $20.49 | $22.32 | +8.2% | 57% | $11.81 | $23.05 | FAIRLY VALUED |
| 5 | NMIH | $37.92 | $38.67 | +1.9% | 53% | $19.85 | $37.15 | FAIRLY VALUED |
| 6 | AII | $29.78 | $30.09 | +1.0% | 51% | $15.02 | $30.91 | FAIRLY VALUED |
| 7 | MIAX | $38.42 | $37.61 | -2.1% | 48% | $16.70 | $38.06 | FAIRLY VALUED |
| 8 | HCI | $184.67 | $168.13 | -9.8% | 44% | $43.48 | $164.25 | FAIRLY VALUED |
| 9 | RELY | $24.17 | $20.72 | -16.7% | 40% | $5.26 | $21.42 | FAIRLY VALUED |
| 10 | AX | $83.46 | $75.44 | -10.6% | 37% | $38.56 | $74.73 | FAIRLY VALUED |
| 11 | SEIC | $108.26 | $97.15 | -11.4% | 37% | $63.52 | $99.95 | FAIRLY VALUED |
| 12 | SLDE | $24.52 | $20.72 | -18.3% | 36% | $11.10 | $21.61 | FAIRLY VALUED |
| 13 | EVER | $28.81 | $23.12 | -24.6% | 36% | $7.25 | $24.27 | FAIRLY VALUED* |
| 14 | ACGL | $105.36 | $96.18 | -9.5% | 33% | $63.19 | $93.66 | FAIRLY VALUED |
| 15 | TIPT | $17.26 | $14.74 | -17.1% | 30% | $11.13 | $15.26 | FAIRLY VALUED |
| 16 | CTSH | $66.02 | $54.52 | -21.1% | 29% | $36.04 | $56.85 | FAIRLY VALUED* |
| 17 | STC ⚑ | $45.52 | $29.64 | -53.6% | 29% | $8.82 | $34.31 | FAIRLY VALUED* |
| 18 | GAP | $21.49 | $15.84 | -35.7% | 26% | $9.67 | $17.17 | FAIRLY VALUED* |
| 19 | TROW | $104.38 | $84.01 | -24.2% | 25% | $38.72 | $80.61 | OVERVALUED* |
| 20 | KRT ⚑ | $36.65 | $23.74 | -54.4% | 18% | $13.21 | $25.72 | OVERVALUED |
| 21 | SBC ⚑ | $6.62 | $3.45 | -91.8% | 14% | $1.34 | $3.91 | OVERVALUED |
| 22 | MSFT | $450.00 | $237.44 | -89.5% | 6% | $155.65 | $264.10 | OVERVALUED |

0 UNDERVALUED, 18 FAIRLY VALUED, 4 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.6): LULU, YELP, EVER, CTSH, STC, GAP, TROW. See each card.

⚑ Open eligibility question (ethics): STC: Ethics question for the user: Texas Department of Insurance consent order 2025-9573 (2025-10-24, $75,000 penalty) against Stewart Title Company. Findings include consumers signing waivers whose disclosure said escrow funds were in non-interest-bearing accounts while at least $528,039.79 of interest from 14 affiliated agents' accounts went to Stewart's operating account in 2023; settlement statements with unauthorized electronic-delivery fees (company: miscoded courier fees); commingled escrow funds. The conclusions of law cite escrow, licensing and disclosure rules, not a deceptive-practice statute. Is this a regulator finding of deceptive practice (exclude) or a compliance finding (clear)?; KRT: Ethics question for the user: U.S. Customs and Border Protection, EAPA Consolidated Case 7796, final administrative determination H338101 (2024-06-11, affirming the 2024-02-05 determination): Lollicup USA (KRT's operating subsidiary) entered Chinese lightweight thermal paper converted in Taiwan 'by evasion', i.e. 'by means of material and false documents ... or material omissions' (entered as type 01 instead of type 03 AD/CVD entries; AD/CVD case numbers omitted), so anti-dumping and countervailing deposits were not paid. The decision rests on entry classification, not intent, and is to a government, not consumers. KRT paid $1.909M (2025), $0.273M (9M 2026) and $0.788M (Oct 2026); reserve $0.927M. Is this a regulator finding of deceptive practice in the last 3 years (exclude) or a trade-compliance finding (clear)?; SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?

Not valued yet (26 candidates in `watchlist/master.csv`): ADSK, CRUS, DECK, DFIN, DHR, DUOL, EIKN, FICO, GRBK, HST, JANX, JKHY, KLIC, MLI, NFLX, NVDA, O, OSPN, PCTY, QNST, SPG, SSD, VEEV, WVE, XZO, ZION.
