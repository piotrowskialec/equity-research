# Fair value board: 2026-12-10

*Closes from `watchlist/prices/2026-12-10.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | YELP | $18.61 | $24.42 | +23.8% | 71% | $13.71 | $26.38 | FAIRLY VALUED* |
| 2 | GNTX | $19.62 | $22.34 | +12.2% | 60% | $11.83 | $23.07 | FAIRLY VALUED |
| 3 | KURA | $7.32 | $8.49 | +13.7% | 57% | $2.18 | $8.75 | FAIRLY VALUED |
| 4 | NMIH | $36.77 | $38.70 | +5.0% | 57% | $19.86 | $37.18 | FAIRLY VALUED |
| 5 | AII | $29.07 | $30.09 | +3.4% | 53% | $15.02 | $30.91 | FAIRLY VALUED |
| 6 | MIAX | $37.15 | $37.61 | +1.2% | 51% | $16.69 | $38.05 | FAIRLY VALUED |
| 7 | LULU | $94.18 | $91.02 | -3.5% | 47% | $56.50 | $102.56 | FAIRLY VALUED |
| 8 | HCI | $183.28 | $168.16 | -9.0% | 44% | $43.49 | $164.31 | FAIRLY VALUED |
| 9 | SEIC | $102.70 | $97.31 | -5.5% | 44% | $63.63 | $100.12 | FAIRLY VALUED |
| 10 | AX | $80.27 | $75.45 | -6.4% | 42% | $38.56 | $74.74 | FAIRLY VALUED |
| 11 | RELY | $24.30 | $20.72 | -17.3% | 40% | $5.26 | $21.42 | FAIRLY VALUED |
| 12 | ACGL | $102.33 | $96.41 | -6.1% | 39% | $63.29 | $93.89 | FAIRLY VALUED |
| 13 | JKHY | $161.93 | $148.77 | -8.8% | 38% | $102.77 | $150.87 | FAIRLY VALUED |
| 14 | SLDE | $24.45 | $20.72 | -18.0% | 37% | $11.10 | $21.61 | FAIRLY VALUED |
| 15 | EVER | $29.03 | $23.12 | -25.6% | 35% | $7.25 | $24.27 | FAIRLY VALUED* |
| 16 | NVDA ⚑ | $125.57 | $97.41 | -28.9% | 35% | $43.85 | $112.06 | FAIRLY VALUED* |
| 17 | CTSH | $62.67 | $54.60 | -14.8% | 34% | $36.09 | $56.94 | FAIRLY VALUED |
| 18 | TROW | $97.44 | $84.09 | -15.9% | 34% | $38.73 | $80.70 | FAIRLY VALUED* |
| 19 | TIPT | $16.76 | $14.74 | -13.7% | 34% | $11.13 | $15.26 | FAIRLY VALUED |
| 20 | GAP | $19.87 | $15.86 | -25.3% | 31% | $9.69 | $17.20 | FAIRLY VALUED* |
| 21 | STC ⚑ | $46.16 | $29.65 | -55.7% | 28% | $8.82 | $34.32 | FAIRLY VALUED* |
| 22 | VEEV | $270.39 | $222.99 | -21.3% | 25% | $156.10 | $229.50 | FAIRLY VALUED* |
| 23 | SBC ⚑ | $6.11 | $3.45 | -76.9% | 19% | $1.34 | $3.91 | OVERVALUED* |
| 24 | KRT ⚑ | $36.65 | $23.74 | -54.4% | 18% | $13.21 | $25.72 | OVERVALUED |
| 25 | MSFT | $441.60 | $237.47 | -86.0% | 7% | $155.67 | $264.12 | OVERVALUED |

0 UNDERVALUED, 22 FAIRLY VALUED, 3 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.6): YELP, EVER, NVDA, TROW, GAP, STC, VEEV, SBC. See each card.

⚑ Open eligibility question (ethics): NVDA: Ethics question for the user: the 10-Q for the quarter to 2026-10-25 (filed late, 2026-12-09) reports material weaknesses (tone at the top; senior management did not report relationships), an independent board investigation of the CEO's relationship with a former Megaspeed executive and of possible export-control violations, and SEC, DOJ, Commerce and multiple state investigations that include NVIDIA's public disclosures. NVIDIA says export fines are reasonably possible and could be material. No regulator finding yet; the last SEC finding (2022-05-06, Securities Act 17(a)(2)/(3), crypto-mining disclosure, $5.5M) is outside the 3-year window. Keep as eligible pending findings, or exclude now?; STC: Ethics question for the user: Texas Department of Insurance consent order 2025-9573 (2025-10-24, $75,000 penalty) against Stewart Title Company. Findings include consumers signing waivers whose disclosure said escrow funds were in non-interest-bearing accounts while at least $528,039.79 of interest from 14 affiliated agents' accounts went to Stewart's operating account in 2023; settlement statements with unauthorized electronic-delivery fees (company: miscoded courier fees); commingled escrow funds. The conclusions of law cite escrow, licensing and disclosure rules, not a deceptive-practice statute. Is this a regulator finding of deceptive practice (exclude) or a compliance finding (clear)?; SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?; KRT: Ethics question for the user: U.S. Customs and Border Protection, EAPA Consolidated Case 7796, final administrative determination H338101 (2024-06-11, affirming the 2024-02-05 determination): Lollicup USA (KRT's operating subsidiary) entered Chinese lightweight thermal paper converted in Taiwan 'by evasion', i.e. 'by means of material and false documents ... or material omissions' (entered as type 01 instead of type 03 AD/CVD entries; AD/CVD case numbers omitted), so anti-dumping and countervailing deposits were not paid. The decision rests on entry classification, not intent, and is to a government, not consumers. KRT paid $1.909M (2025), $0.273M (9M 2026) and $0.788M (Oct 2026); reserve $0.927M. Is this a regulator finding of deceptive practice in the last 3 years (exclude) or a trade-compliance finding (clear)?

Not valued yet (23 candidates in `watchlist/master.csv`): ADSK, CRUS, DECK, DFIN, DHR, DUOL, EIKN, FICO, GRBK, HST, JANX, KLIC, MLI, NFLX, O, OSPN, PCTY, QNST, SPG, SSD, WVE, XZO, ZION.
