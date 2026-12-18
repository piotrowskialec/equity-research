# Fair value board: 2026-12-17

*Closes from `watchlist/prices/2026-12-17.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | YELP | $17.99 | $24.18 | +25.6% | 72% | $13.46 | $26.14 | FAIRLY VALUED* |
| 2 | GNTX | $19.13 | $22.35 | +14.4% | 62% | $11.83 | $23.08 | FAIRLY VALUED |
| 3 | NMIH | $36.68 | $38.71 | +5.2% | 58% | $19.87 | $37.18 | FAIRLY VALUED |
| 4 | KURA | $7.15 | $8.49 | +15.7% | 57% | $2.18 | $8.75 | FAIRLY VALUED |
| 5 | AII | $28.45 | $30.09 | +5.5% | 55% | $15.02 | $30.91 | FAIRLY VALUED |
| 6 | ZION | $55.20 | $55.87 | +1.2% | 52% | $40.21 | $56.45 | FAIRLY VALUED |
| 7 | MIAX | $37.75 | $37.61 | -0.4% | 50% | $16.69 | $38.06 | FAIRLY VALUED |
| 8 | JKHY | $149.49 | $148.94 | -0.4% | 50% | $102.90 | $151.04 | FAIRLY VALUED |
| 9 | LULU | $92.37 | $91.07 | -1.4% | 49% | $56.54 | $102.61 | FAIRLY VALUED |
| 10 | SEIC | $98.76 | $97.43 | -1.4% | 48% | $63.71 | $100.23 | FAIRLY VALUED |
| 11 | HCI | $180.83 | $168.30 | -7.4% | 45% | $43.50 | $164.42 | FAIRLY VALUED |
| 12 | AX | $78.84 | $75.46 | -4.5% | 45% | $38.56 | $74.75 | FAIRLY VALUED |
| 13 | ACGL | $99.71 | $96.62 | -3.2% | 44% | $63.36 | $94.08 | FAIRLY VALUED |
| 14 | CTSH | $58.14 | $54.70 | -6.3% | 43% | $36.18 | $57.05 | FAIRLY VALUED |
| 15 | QNST ⚑ | $21.00 | $17.10 | -22.8% | 39% | $5.45 | $18.85 | FAIRLY VALUED |
| 16 | TROW | $93.82 | $84.12 | -11.5% | 39% | $38.73 | $80.75 | FAIRLY VALUED* |
| 17 | EVER | $27.96 | $23.12 | -20.9% | 38% | $7.25 | $24.27 | FAIRLY VALUED |
| 18 | RELY | $25.59 | $20.71 | -23.6% | 37% | $5.27 | $21.41 | FAIRLY VALUED* |
| 19 | SLDE | $25.52 | $20.64 | -23.6% | 33% | $11.08 | $21.52 | FAIRLY VALUED |
| 20 | GAP | $19.76 | $15.86 | -24.6% | 32% | $9.69 | $17.20 | FAIRLY VALUED* |
| 21 | TIPT | $17.12 | $14.74 | -16.2% | 31% | $11.13 | $15.26 | FAIRLY VALUED |
| 22 | NVDA ⚑ | $137.77 | $97.33 | -41.6% | 30% | $43.83 | $111.98 | FAIRLY VALUED* |
| 23 | STC ⚑ | $45.17 | $29.64 | -52.4% | 29% | $8.82 | $34.31 | FAIRLY VALUED* |
| 24 | O ⚑ | $58.62 | $53.86 | -8.8% | 28% | $44.29 | $54.14 | FAIRLY VALUED* |
| 25 | VEEV | $265.42 | $222.98 | -19.0% | 27% | $156.08 | $229.51 | FAIRLY VALUED* |
| 26 | SPG | $221.94 | $186.25 | -19.2% | 24% | $134.21 | $187.96 | OVERVALUED* |
| 27 | KRT ⚑ | $36.19 | $23.74 | -52.5% | 19% | $13.21 | $25.73 | OVERVALUED |
| 28 | SBC ⚑ | $6.39 | $3.45 | -85.1% | 16% | $1.34 | $3.91 | OVERVALUED |
| 29 | MSFT | $439.20 | $237.48 | -84.9% | 7% | $155.67 | $264.13 | OVERVALUED |
| 30 | HST | $24.01 | $18.02 | -33.3% | 7% | $11.69 | $17.78 | OVERVALUED |
| 31 | JANX | $10.48 | $8.30 | -26.3% | 0% | $6.34 | $7.96 | OVERVALUED |

0 UNDERVALUED, 25 FAIRLY VALUED, 6 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.6): YELP, TROW, RELY, GAP, NVDA, STC, O, VEEV, SPG. See each card.

⚑ Open eligibility question (ethics): QNST: Ethics question for the user: New York Department of State consent order 2025-C-052902 (signed 2026, return due 2026-08-17; $110,000 civil penalty) against QuinStreet Incorporated d/b/a Modernize settles ALLEGED violations of NY General Business Law 399-z(5): unsolicited telemarketing calls to numbers on the national do-not-call registry. No admission; no finding of deception in the order's text; the conduct is unwanted telemarketing, not misleading consumers. A Do-Not-Call TCPA class action (Hudson v. QuinStreet, C.D. Cal. 2:26-cv-13447, filed 2026-11-18, secondary source) is pending. Not covered by the 2026-11-26 precedent (claims handling, data protection). Is a do-not-call consent order a regulator finding of deceptive practice (exclude) or a telemarketing-compliance finding (clear)?; NVDA: Ethics question for the user: the 10-Q for the quarter to 2026-10-25 (filed late, 2026-12-09) reports material weaknesses (tone at the top; senior management did not report relationships), an independent board investigation of the CEO's relationship with a former Megaspeed executive and of possible export-control violations, and SEC, DOJ, Commerce and multiple state investigations that include NVIDIA's public disclosures. NVIDIA says export fines are reasonably possible and could be material. No regulator finding yet; the last SEC finding (2022-05-06, Securities Act 17(a)(2)/(3), crypto-mining disclosure, $5.5M) is outside the 3-year window. Keep as eligible pending findings, or exclude now?; STC: Ethics question for the user: Texas Department of Insurance consent order 2025-9573 (2025-10-24, $75,000 penalty) against Stewart Title Company. Findings include consumers signing waivers whose disclosure said escrow funds were in non-interest-bearing accounts while at least $528,039.79 of interest from 14 affiliated agents' accounts went to Stewart's operating account in 2023; settlement statements with unauthorized electronic-delivery fees (company: miscoded courier fees); commingled escrow funds. The conclusions of law cite escrow, licensing and disclosure rules, not a deceptive-practice statute. Is this a regulator finding of deceptive practice (exclude) or a compliance finding (clear)?; O: Ethics question for the user (gambling exclusion): Realty Income is landlord to two casino resorts, Encore Boston Harbor (Wynn Resorts, 2.0% of annualized base rent) and Bellagio Las Vegas (MGM, 1.1%), together 'Gaming' 3.1% of ABR, $165.6M a year (Q3 2026 supplemental, 8-K 0000726728-26-000056). VICI (a pure casino landlord) was rejected as gambling on 2026-11-28; whether a 3% passive rent share also excludes O is the user's call. Kept eligible until decided.; KRT: Ethics question for the user: U.S. Customs and Border Protection, EAPA Consolidated Case 7796, final administrative determination H338101 (2024-06-11, affirming the 2024-02-05 determination): Lollicup USA (KRT's operating subsidiary) entered Chinese lightweight thermal paper converted in Taiwan 'by evasion', i.e. 'by means of material and false documents ... or material omissions' (entered as type 01 instead of type 03 AD/CVD entries; AD/CVD case numbers omitted), so anti-dumping and countervailing deposits were not paid. The decision rests on entry classification, not intent, and is to a government, not consumers. KRT paid $1.909M (2025), $0.273M (9M 2026) and $0.788M (Oct 2026); reserve $0.927M. Is this a regulator finding of deceptive practice in the last 3 years (exclude) or a trade-compliance finding (clear)?; SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?

Not valued yet (17 candidates in `watchlist/master.csv`): ADSK, CRUS, DECK, DFIN, DHR, DUOL, EIKN, FICO, GRBK, KLIC, MLI, NFLX, OSPN, PCTY, SSD, WVE, XZO.
