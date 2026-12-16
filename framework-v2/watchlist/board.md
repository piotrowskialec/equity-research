# Fair value board: 2026-12-15

*Closes from `watchlist/prices/2026-12-15.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | YELP | $17.46 | $24.49 | +28.7% | 76% | $13.76 | $26.44 | UNDERVALUED* |
| 2 | GNTX | $19.16 | $22.35 | +14.3% | 62% | $11.83 | $23.08 | FAIRLY VALUED |
| 3 | NMIH | $36.18 | $38.73 | +6.6% | 59% | $19.87 | $37.19 | FAIRLY VALUED |
| 4 | KURA | $6.62 | $8.49 | +22.0% | 57% | $2.18 | $8.75 | FAIRLY VALUED |
| 5 | AII | $27.63 | $30.09 | +8.2% | 57% | $15.02 | $30.91 | FAIRLY VALUED |
| 6 | ZION | $53.42 | $55.89 | +4.4% | 57% | $40.21 | $56.48 | FAIRLY VALUED |
| 7 | JKHY | $145.03 | $149.00 | +2.7% | 54% | $102.95 | $151.11 | FAIRLY VALUED |
| 8 | MIAX | $36.64 | $37.60 | +2.6% | 52% | $16.68 | $38.05 | FAIRLY VALUED |
| 9 | SEIC | $96.68 | $97.50 | +0.8% | 51% | $63.75 | $100.29 | FAIRLY VALUED |
| 10 | LULU | $90.46 | $91.12 | +0.7% | 51% | $56.58 | $102.67 | FAIRLY VALUED |
| 11 | AX | $75.17 | $75.47 | +0.4% | 50% | $38.56 | $74.76 | FAIRLY VALUED |
| 12 | HCI | $180.12 | $168.33 | -7.0% | 46% | $43.50 | $164.45 | FAIRLY VALUED |
| 13 | ACGL | $98.82 | $96.69 | -2.2% | 46% | $63.38 | $94.15 | FAIRLY VALUED |
| 14 | RELY | $23.72 | $20.72 | -14.5% | 42% | $5.26 | $21.42 | FAIRLY VALUED |
| 15 | CTSH | $59.21 | $54.67 | -8.3% | 41% | $36.16 | $57.03 | FAIRLY VALUED |
| 16 | TROW | $92.29 | $84.14 | -9.7% | 41% | $38.73 | $80.78 | FAIRLY VALUED |
| 17 | QNST ⚑ | $20.50 | $17.10 | -19.9% | 41% | $5.45 | $18.85 | FAIRLY VALUED |
| 18 | NVDA ⚑ | $119.22 | $97.45 | -22.3% | 38% | $43.86 | $112.10 | FAIRLY VALUED |
| 19 | EVER | $28.25 | $23.12 | -22.2% | 37% | $7.25 | $24.27 | FAIRLY VALUED |
| 20 | TIPT | $16.78 | $14.74 | -13.8% | 33% | $11.13 | $15.26 | FAIRLY VALUED |
| 21 | GAP | $19.48 | $15.87 | -22.8% | 33% | $9.69 | $17.20 | FAIRLY VALUED |
| 22 | SLDE | $25.55 | $20.64 | -23.8% | 33% | $11.08 | $21.52 | FAIRLY VALUED |
| 23 | STC ⚑ | $44.37 | $29.64 | -49.7% | 30% | $8.81 | $34.31 | FAIRLY VALUED* |
| 24 | O ⚑ | $58.49 | $53.86 | -8.6% | 29% | $44.29 | $54.14 | FAIRLY VALUED* |
| 25 | VEEV | $262.99 | $222.97 | -17.9% | 28% | $156.07 | $229.52 | FAIRLY VALUED* |
| 26 | SPG | $220.03 | $186.25 | -18.1% | 25% | $134.21 | $187.96 | OVERVALUED* |
| 27 | KRT ⚑ | $35.14 | $23.74 | -48.0% | 20% | $13.21 | $25.73 | OVERVALUED |
| 28 | SBC ⚑ | $6.31 | $3.45 | -82.8% | 17% | $1.34 | $3.91 | OVERVALUED |
| 29 | MSFT | $422.28 | $237.52 | -77.8% | 10% | $155.68 | $264.18 | OVERVALUED |
| 30 | HST | $24.02 | $18.02 | -33.3% | 7% | $11.69 | $17.78 | OVERVALUED |

1 UNDERVALUED, 24 FAIRLY VALUED, 5 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.6): YELP, STC, O, VEEV, SPG. See each card.

⚑ Open eligibility question (ethics): QNST: Ethics question for the user: New York Department of State consent order 2025-C-052902 (signed 2026, return due 2026-08-17; $110,000 civil penalty) against QuinStreet Incorporated d/b/a Modernize settles ALLEGED violations of NY General Business Law 399-z(5): unsolicited telemarketing calls to numbers on the national do-not-call registry. No admission; no finding of deception in the order's text; the conduct is unwanted telemarketing, not misleading consumers. A Do-Not-Call TCPA class action (Hudson v. QuinStreet, C.D. Cal. 2:26-cv-13447, filed 2026-11-18, secondary source) is pending. Not covered by the 2026-11-26 precedent (claims handling, data protection). Is a do-not-call consent order a regulator finding of deceptive practice (exclude) or a telemarketing-compliance finding (clear)?; NVDA: Ethics question for the user: the 10-Q for the quarter to 2026-10-25 (filed late, 2026-12-09) reports material weaknesses (tone at the top; senior management did not report relationships), an independent board investigation of the CEO's relationship with a former Megaspeed executive and of possible export-control violations, and SEC, DOJ, Commerce and multiple state investigations that include NVIDIA's public disclosures. NVIDIA says export fines are reasonably possible and could be material. No regulator finding yet; the last SEC finding (2022-05-06, Securities Act 17(a)(2)/(3), crypto-mining disclosure, $5.5M) is outside the 3-year window. Keep as eligible pending findings, or exclude now?; STC: Ethics question for the user: Texas Department of Insurance consent order 2025-9573 (2025-10-24, $75,000 penalty) against Stewart Title Company. Findings include consumers signing waivers whose disclosure said escrow funds were in non-interest-bearing accounts while at least $528,039.79 of interest from 14 affiliated agents' accounts went to Stewart's operating account in 2023; settlement statements with unauthorized electronic-delivery fees (company: miscoded courier fees); commingled escrow funds. The conclusions of law cite escrow, licensing and disclosure rules, not a deceptive-practice statute. Is this a regulator finding of deceptive practice (exclude) or a compliance finding (clear)?; O: Ethics question for the user (gambling exclusion): Realty Income is landlord to two casino resorts, Encore Boston Harbor (Wynn Resorts, 2.0% of annualized base rent) and Bellagio Las Vegas (MGM, 1.1%), together 'Gaming' 3.1% of ABR, $165.6M a year (Q3 2026 supplemental, 8-K 0000726728-26-000056). VICI (a pure casino landlord) was rejected as gambling on 2026-11-28; whether a 3% passive rent share also excludes O is the user's call. Kept eligible until decided.; KRT: Ethics question for the user: U.S. Customs and Border Protection, EAPA Consolidated Case 7796, final administrative determination H338101 (2024-06-11, affirming the 2024-02-05 determination): Lollicup USA (KRT's operating subsidiary) entered Chinese lightweight thermal paper converted in Taiwan 'by evasion', i.e. 'by means of material and false documents ... or material omissions' (entered as type 01 instead of type 03 AD/CVD entries; AD/CVD case numbers omitted), so anti-dumping and countervailing deposits were not paid. The decision rests on entry classification, not intent, and is to a government, not consumers. KRT paid $1.909M (2025), $0.273M (9M 2026) and $0.788M (Oct 2026); reserve $0.927M. Is this a regulator finding of deceptive practice in the last 3 years (exclude) or a trade-compliance finding (clear)?; SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?

Not valued yet (18 candidates in `watchlist/master.csv`): ADSK, CRUS, DECK, DFIN, DHR, DUOL, EIKN, FICO, GRBK, JANX, KLIC, MLI, NFLX, OSPN, PCTY, SSD, WVE, XZO.
