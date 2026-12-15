# Fair value board: 2026-12-14

*Closes from `watchlist/prices/2026-12-14.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | YELP | $18.64 | $24.42 | +23.7% | 71% | $13.71 | $26.38 | FAIRLY VALUED* |
| 2 | GNTX | $19.67 | $22.34 | +12.0% | 60% | $11.82 | $23.07 | FAIRLY VALUED |
| 3 | NMIH | $36.08 | $38.73 | +6.8% | 60% | $19.87 | $37.20 | FAIRLY VALUED |
| 4 | KURA | $6.42 | $8.49 | +24.3% | 57% | $2.18 | $8.75 | FAIRLY VALUED |
| 5 | AII | $28.46 | $30.09 | +5.4% | 55% | $15.02 | $30.91 | FAIRLY VALUED |
| 6 | MIAX | $37.14 | $37.61 | +1.2% | 51% | $16.69 | $38.05 | FAIRLY VALUED |
| 7 | SEIC | $99.10 | $97.42 | -1.7% | 48% | $63.71 | $100.22 | FAIRLY VALUED |
| 8 | LULU | $93.58 | $91.03 | -2.8% | 47% | $56.51 | $102.58 | FAIRLY VALUED |
| 9 | JKHY | $153.24 | $148.88 | -2.9% | 46% | $102.87 | $150.99 | FAIRLY VALUED |
| 10 | AX | $78.87 | $75.46 | -4.5% | 45% | $38.56 | $74.75 | FAIRLY VALUED |
| 11 | HCI | $182.92 | $168.18 | -8.8% | 45% | $43.49 | $164.32 | FAIRLY VALUED |
| 12 | ACGL | $100.36 | $96.56 | -3.9% | 43% | $63.34 | $94.03 | FAIRLY VALUED |
| 13 | QNST ⚑ | $20.71 | $17.10 | -21.1% | 40% | $5.45 | $18.85 | FAIRLY VALUED |
| 14 | CTSH | $60.60 | $54.64 | -10.9% | 38% | $36.13 | $56.99 | FAIRLY VALUED |
| 15 | RELY | $25.33 | $20.71 | -22.3% | 37% | $5.27 | $21.41 | FAIRLY VALUED* |
| 16 | TROW | $94.91 | $84.11 | -12.8% | 37% | $38.73 | $80.74 | FAIRLY VALUED* |
| 17 | EVER | $28.39 | $23.12 | -22.8% | 37% | $7.25 | $24.27 | FAIRLY VALUED* |
| 18 | NVDA ⚑ | $123.62 | $97.42 | -26.9% | 36% | $43.85 | $112.07 | FAIRLY VALUED* |
| 19 | SLDE | $25.09 | $20.67 | -21.4% | 34% | $11.09 | $21.56 | FAIRLY VALUED |
| 20 | GAP | $19.98 | $15.86 | -26.0% | 31% | $9.69 | $17.20 | FAIRLY VALUED* |
| 21 | TIPT | $17.17 | $14.74 | -16.5% | 30% | $11.13 | $15.26 | FAIRLY VALUED |
| 22 | STC ⚑ | $45.57 | $29.64 | -53.7% | 29% | $8.82 | $34.32 | FAIRLY VALUED* |
| 23 | VEEV | $265.19 | $222.98 | -18.9% | 28% | $156.08 | $229.51 | FAIRLY VALUED* |
| 24 | O ⚑ | $59.14 | $53.86 | -9.8% | 26% | $44.29 | $54.14 | FAIRLY VALUED* |
| 25 | SPG | $225.96 | $186.25 | -21.3% | 21% | $134.21 | $187.96 | OVERVALUED* |
| 26 | KRT ⚑ | $36.43 | $23.74 | -53.5% | 18% | $13.21 | $25.72 | OVERVALUED |
| 27 | SBC ⚑ | $6.56 | $3.45 | -90.1% | 15% | $1.34 | $3.91 | OVERVALUED |
| 28 | MSFT | $428.19 | $237.51 | -80.3% | 9% | $155.68 | $264.16 | OVERVALUED |
| 29 | HST | $24.48 | $18.02 | -35.9% | 5% | $11.69 | $17.78 | OVERVALUED |

0 UNDERVALUED, 24 FAIRLY VALUED, 5 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.6): YELP, RELY, TROW, EVER, NVDA, GAP, STC, VEEV, O, SPG. See each card.

⚑ Open eligibility question (ethics): QNST: Ethics question for the user: New York Department of State consent order 2025-C-052902 (signed 2026, return due 2026-08-17; $110,000 civil penalty) against QuinStreet Incorporated d/b/a Modernize settles ALLEGED violations of NY General Business Law 399-z(5): unsolicited telemarketing calls to numbers on the national do-not-call registry. No admission; no finding of deception in the order's text; the conduct is unwanted telemarketing, not misleading consumers. A Do-Not-Call TCPA class action (Hudson v. QuinStreet, C.D. Cal. 2:26-cv-13447, filed 2026-11-18, secondary source) is pending. Not covered by the 2026-11-26 precedent (claims handling, data protection). Is a do-not-call consent order a regulator finding of deceptive practice (exclude) or a telemarketing-compliance finding (clear)?; NVDA: Ethics question for the user: the 10-Q for the quarter to 2026-10-25 (filed late, 2026-12-09) reports material weaknesses (tone at the top; senior management did not report relationships), an independent board investigation of the CEO's relationship with a former Megaspeed executive and of possible export-control violations, and SEC, DOJ, Commerce and multiple state investigations that include NVIDIA's public disclosures. NVIDIA says export fines are reasonably possible and could be material. No regulator finding yet; the last SEC finding (2022-05-06, Securities Act 17(a)(2)/(3), crypto-mining disclosure, $5.5M) is outside the 3-year window. Keep as eligible pending findings, or exclude now?; STC: Ethics question for the user: Texas Department of Insurance consent order 2025-9573 (2025-10-24, $75,000 penalty) against Stewart Title Company. Findings include consumers signing waivers whose disclosure said escrow funds were in non-interest-bearing accounts while at least $528,039.79 of interest from 14 affiliated agents' accounts went to Stewart's operating account in 2023; settlement statements with unauthorized electronic-delivery fees (company: miscoded courier fees); commingled escrow funds. The conclusions of law cite escrow, licensing and disclosure rules, not a deceptive-practice statute. Is this a regulator finding of deceptive practice (exclude) or a compliance finding (clear)?; O: Ethics question for the user (gambling exclusion): Realty Income is landlord to two casino resorts, Encore Boston Harbor (Wynn Resorts, 2.0% of annualized base rent) and Bellagio Las Vegas (MGM, 1.1%), together 'Gaming' 3.1% of ABR, $165.6M a year (Q3 2026 supplemental, 8-K 0000726728-26-000056). VICI (a pure casino landlord) was rejected as gambling on 2026-11-28; whether a 3% passive rent share also excludes O is the user's call. Kept eligible until decided.; KRT: Ethics question for the user: U.S. Customs and Border Protection, EAPA Consolidated Case 7796, final administrative determination H338101 (2024-06-11, affirming the 2024-02-05 determination): Lollicup USA (KRT's operating subsidiary) entered Chinese lightweight thermal paper converted in Taiwan 'by evasion', i.e. 'by means of material and false documents ... or material omissions' (entered as type 01 instead of type 03 AD/CVD entries; AD/CVD case numbers omitted), so anti-dumping and countervailing deposits were not paid. The decision rests on entry classification, not intent, and is to a government, not consumers. KRT paid $1.909M (2025), $0.273M (9M 2026) and $0.788M (Oct 2026); reserve $0.927M. Is this a regulator finding of deceptive practice in the last 3 years (exclude) or a trade-compliance finding (clear)?; SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?

Not valued yet (19 candidates in `watchlist/master.csv`): ADSK, CRUS, DECK, DFIN, DHR, DUOL, EIKN, FICO, GRBK, JANX, KLIC, MLI, NFLX, OSPN, PCTY, SSD, WVE, XZO, ZION.
