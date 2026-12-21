# Fair value board: 2026-12-18

*Closes from `watchlist/prices/2026-12-18.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | YELP | $17.71 | $24.20 | +26.8% | 74% | $13.47 | $26.15 | FAIRLY VALUED* |
| 2 | GNTX | $19.66 | $22.34 | +12.0% | 60% | $11.82 | $23.07 | FAIRLY VALUED |
| 3 | KURA | $6.91 | $8.49 | +18.6% | 57% | $2.18 | $8.75 | FAIRLY VALUED |
| 4 | NMIH | $36.86 | $38.70 | +4.8% | 57% | $19.86 | $37.18 | FAIRLY VALUED |
| 5 | AII | $29.64 | $30.09 | +1.5% | 51% | $15.02 | $30.91 | FAIRLY VALUED |
| 6 | ZION | $55.60 | $55.86 | +0.5% | 51% | $40.21 | $56.44 | FAIRLY VALUED |
| 7 | LULU | $90.66 | $91.11 | +0.5% | 50% | $56.58 | $102.67 | FAIRLY VALUED |
| 8 | MIAX | $38.35 | $37.61 | -2.0% | 49% | $16.70 | $38.06 | FAIRLY VALUED |
| 9 | JKHY | $152.39 | $148.89 | -2.4% | 47% | $102.88 | $151.00 | FAIRLY VALUED |
| 10 | HCI | $182.17 | $168.22 | -8.3% | 45% | $43.49 | $164.36 | FAIRLY VALUED |
| 11 | ADSK | $222.76 | $210.04 | -6.1% | 44% | $120.00 | $220.46 | FAIRLY VALUED |
| 12 | SEIC | $102.00 | $97.34 | -4.8% | 44% | $63.65 | $100.14 | FAIRLY VALUED |
| 13 | ACGL | $100.19 | $96.58 | -3.7% | 43% | $63.35 | $94.05 | FAIRLY VALUED |
| 14 | AX | $80.82 | $75.45 | -7.1% | 41% | $38.56 | $74.74 | FAIRLY VALUED |
| 15 | CTSH | $59.71 | $54.66 | -9.2% | 40% | $36.15 | $57.01 | FAIRLY VALUED |
| 16 | TROW | $94.13 | $84.12 | -11.9% | 38% | $38.73 | $80.75 | FAIRLY VALUED* |
| 17 | QNST ⚑ | $21.30 | $17.11 | -24.5% | 38% | $5.45 | $18.85 | FAIRLY VALUED |
| 18 | EVER | $28.54 | $23.12 | -23.4% | 36% | $7.25 | $24.27 | FAIRLY VALUED* |
| 19 | FICO | $633.16 | $498.46 | -27.0% | 36% | $196.24 | $568.10 | FAIRLY VALUED |
| 20 | RELY | $26.68 | $20.70 | -28.9% | 34% | $5.27 | $21.40 | FAIRLY VALUED* |
| 21 | TIPT | $17.03 | $14.74 | -15.5% | 31% | $11.13 | $15.26 | FAIRLY VALUED |
| 22 | GAP | $20.10 | $15.86 | -26.8% | 31% | $9.69 | $17.19 | FAIRLY VALUED* |
| 23 | O ⚑ | $58.14 | $53.86 | -8.0% | 30% | $44.29 | $54.14 | FAIRLY VALUED* |
| 24 | STC ⚑ | $45.45 | $29.64 | -53.3% | 29% | $8.82 | $34.31 | FAIRLY VALUED* |
| 25 | WVE | $2.75 | $1.43 | -92.1% | 29% | $0.99 | $2.88 | FAIRLY VALUED |
| 26 | SLDE | $26.67 | $20.54 | -29.8% | 29% | $11.07 | $21.43 | FAIRLY VALUED* |
| 27 | NVDA ⚑ | $141.22 | $97.31 | -45.1% | 28% | $43.83 | $111.96 | FAIRLY VALUED* |
| 28 | VEEV | $270.53 | $222.99 | -21.3% | 25% | $156.10 | $229.50 | FAIRLY VALUED* |
| 29 | SPG | $221.65 | $186.25 | -19.0% | 24% | $134.21 | $187.96 | OVERVALUED* |
| 30 | KRT ⚑ | $36.04 | $23.74 | -51.8% | 19% | $13.21 | $25.73 | OVERVALUED |
| 31 | SBC ⚑ | $6.46 | $3.45 | -87.1% | 16% | $1.34 | $3.91 | OVERVALUED |
| 32 | JANX | $10.16 | $8.30 | -22.4% | 13% | $6.34 | $7.96 | OVERVALUED |
| 33 | HST | $24.03 | $18.02 | -33.4% | 7% | $11.69 | $17.78 | OVERVALUED |
| 34 | MSFT | $452.15 | $237.43 | -90.4% | 6% | $155.64 | $264.09 | OVERVALUED |

0 UNDERVALUED, 28 FAIRLY VALUED, 6 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.6): YELP, TROW, EVER, RELY, GAP, O, STC, SLDE, NVDA, VEEV, SPG. See each card.

⚑ Open eligibility question (ethics): QNST: Ethics question for the user: New York Department of State consent order 2025-C-052902 (signed 2026, return due 2026-08-17; $110,000 civil penalty) against QuinStreet Incorporated d/b/a Modernize settles ALLEGED violations of NY General Business Law 399-z(5): unsolicited telemarketing calls to numbers on the national do-not-call registry. No admission; no finding of deception in the order's text; the conduct is unwanted telemarketing, not misleading consumers. A Do-Not-Call TCPA class action (Hudson v. QuinStreet, C.D. Cal. 2:26-cv-13447, filed 2026-11-18, secondary source) is pending. Not covered by the 2026-11-26 precedent (claims handling, data protection). Is a do-not-call consent order a regulator finding of deceptive practice (exclude) or a telemarketing-compliance finding (clear)?; O: Ethics question for the user (gambling exclusion): Realty Income is landlord to two casino resorts, Encore Boston Harbor (Wynn Resorts, 2.0% of annualized base rent) and Bellagio Las Vegas (MGM, 1.1%), together 'Gaming' 3.1% of ABR, $165.6M a year (Q3 2026 supplemental, 8-K 0000726728-26-000056). VICI (a pure casino landlord) was rejected as gambling on 2026-11-28; whether a 3% passive rent share also excludes O is the user's call. Kept eligible until decided.; STC: Ethics question for the user: Texas Department of Insurance consent order 2025-9573 (2025-10-24, $75,000 penalty) against Stewart Title Company. Findings include consumers signing waivers whose disclosure said escrow funds were in non-interest-bearing accounts while at least $528,039.79 of interest from 14 affiliated agents' accounts went to Stewart's operating account in 2023; settlement statements with unauthorized electronic-delivery fees (company: miscoded courier fees); commingled escrow funds. The conclusions of law cite escrow, licensing and disclosure rules, not a deceptive-practice statute. Is this a regulator finding of deceptive practice (exclude) or a compliance finding (clear)?; NVDA: Ethics question for the user: the 10-Q for the quarter to 2026-10-25 (filed late, 2026-12-09) reports material weaknesses (tone at the top; senior management did not report relationships), an independent board investigation of the CEO's relationship with a former Megaspeed executive and of possible export-control violations, and SEC, DOJ, Commerce and multiple state investigations that include NVIDIA's public disclosures. NVIDIA says export fines are reasonably possible and could be material. No regulator finding yet; the last SEC finding (2022-05-06, Securities Act 17(a)(2)/(3), crypto-mining disclosure, $5.5M) is outside the 3-year window. Keep as eligible pending findings, or exclude now?; KRT: Ethics question for the user: U.S. Customs and Border Protection, EAPA Consolidated Case 7796, final administrative determination H338101 (2024-06-11, affirming the 2024-02-05 determination): Lollicup USA (KRT's operating subsidiary) entered Chinese lightweight thermal paper converted in Taiwan 'by evasion', i.e. 'by means of material and false documents ... or material omissions' (entered as type 01 instead of type 03 AD/CVD entries; AD/CVD case numbers omitted), so anti-dumping and countervailing deposits were not paid. The decision rests on entry classification, not intent, and is to a government, not consumers. KRT paid $1.909M (2025), $0.273M (9M 2026) and $0.788M (Oct 2026); reserve $0.927M. Is this a regulator finding of deceptive practice in the last 3 years (exclude) or a trade-compliance finding (clear)?; SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?

Not valued yet (14 candidates in `watchlist/master.csv`): CRUS, DECK, DFIN, DHR, DUOL, EIKN, GRBK, KLIC, MLI, NFLX, OSPN, PCTY, SSD, XZO.
