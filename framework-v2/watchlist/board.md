# Fair value board: 2026-12-22

*Closes from `watchlist/prices/2026-12-22.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | YELP | $18.05 | $24.18 | +25.3% | 72% | $13.46 | $26.13 | FAIRLY VALUED* |
| 2 | GNTX | $19.69 | $22.34 | +11.9% | 60% | $11.82 | $23.07 | FAIRLY VALUED |
| 3 | KURA | $6.83 | $8.49 | +19.6% | 57% | $2.18 | $8.75 | FAIRLY VALUED |
| 4 | NMIH | $37.80 | $38.68 | +2.3% | 53% | $19.85 | $37.15 | FAIRLY VALUED |
| 5 | AII | $29.56 | $30.09 | +1.8% | 52% | $15.02 | $30.91 | FAIRLY VALUED |
| 6 | ZION | $55.61 | $55.86 | +0.5% | 51% | $40.21 | $56.44 | FAIRLY VALUED |
| 7 | LULU | $91.71 | $91.09 | -0.7% | 49% | $56.55 | $102.63 | FAIRLY VALUED |
| 8 | MIAX | $39.14 | $37.61 | -4.1% | 47% | $16.71 | $38.06 | FAIRLY VALUED |
| 9 | SEIC | $100.07 | $97.39 | -2.8% | 47% | $63.69 | $100.19 | FAIRLY VALUED |
| 10 | ADSK | $220.12 | $210.08 | -4.8% | 46% | $120.02 | $220.50 | FAIRLY VALUED |
| 11 | JKHY | $154.30 | $148.86 | -3.7% | 45% | $102.86 | $150.98 | FAIRLY VALUED |
| 12 | HCI | $183.01 | $168.18 | -8.8% | 45% | $43.49 | $164.32 | FAIRLY VALUED |
| 13 | AX | $79.13 | $75.46 | -4.9% | 44% | $38.56 | $74.75 | FAIRLY VALUED |
| 14 | ACGL | $102.00 | $96.43 | -5.8% | 39% | $63.30 | $93.91 | FAIRLY VALUED |
| 15 | CTSH | $60.05 | $54.65 | -9.9% | 39% | $36.15 | $57.01 | FAIRLY VALUED |
| 16 | TROW | $93.99 | $84.12 | -11.7% | 38% | $38.73 | $80.75 | FAIRLY VALUED* |
| 17 | QNST ⚑ | $21.30 | $17.11 | -24.5% | 38% | $5.45 | $18.85 | FAIRLY VALUED |
| 18 | EVER | $27.91 | $23.12 | -20.7% | 38% | $7.25 | $24.27 | FAIRLY VALUED |
| 19 | FICO | $626.79 | $498.58 | -25.7% | 37% | $196.36 | $568.25 | FAIRLY VALUED |
| 20 | GAP | $18.94 | $15.87 | -19.3% | 35% | $9.70 | $17.21 | FAIRLY VALUED |
| 21 | RELY | $26.47 | $20.70 | -27.9% | 34% | $5.27 | $21.41 | FAIRLY VALUED* |
| 22 | NVDA ⚑ | $134.93 | $97.35 | -38.6% | 31% | $43.84 | $112.00 | FAIRLY VALUED* |
| 23 | WVE | $2.57 | $1.43 | -79.2% | 29% | $0.99 | $2.88 | FAIRLY VALUED |
| 24 | SLDE | $26.69 | $20.54 | -29.9% | 29% | $11.07 | $21.43 | FAIRLY VALUED* |
| 25 | STC ⚑ | $45.87 | $29.64 | -54.7% | 28% | $8.82 | $34.32 | FAIRLY VALUED* |
| 26 | O ⚑ | $58.90 | $53.86 | -9.4% | 27% | $44.29 | $54.14 | FAIRLY VALUED* |
| 27 | TIPT | $17.64 | $14.74 | -19.7% | 27% | $11.13 | $15.26 | FAIRLY VALUED* |
| 28 | VEEV | $273.02 | $222.99 | -22.4% | 24% | $156.11 | $229.50 | OVERVALUED* |
| 29 | SPG | $221.59 | $186.25 | -19.0% | 24% | $134.21 | $187.96 | OVERVALUED* |
| 30 | KLIC | $56.27 | $37.19 | -51.3% | 23% | $18.88 | $41.43 | OVERVALUED* |
| 31 | DUOL | $172.66 | $124.12 | -39.1% | 21% | $71.52 | $129.60 | OVERVALUED* |
| 32 | KRT ⚑ | $35.87 | $23.74 | -51.1% | 19% | $13.21 | $25.73 | OVERVALUED |
| 33 | SBC ⚑ | $6.31 | $3.45 | -82.8% | 17% | $1.34 | $3.91 | OVERVALUED |
| 34 | JANX | $9.81 | $8.30 | -18.2% | 13% | $6.34 | $7.96 | OVERVALUED |
| 35 | HST | $24.10 | $18.02 | -33.8% | 7% | $11.69 | $17.78 | OVERVALUED |
| 36 | MSFT | $458.91 | $237.42 | -93.3% | 5% | $155.64 | $264.07 | OVERVALUED |

0 UNDERVALUED, 27 FAIRLY VALUED, 9 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.6): YELP, TROW, RELY, NVDA, SLDE, STC, O, TIPT, VEEV, SPG, KLIC, DUOL. See each card.

⚑ Open eligibility question (ethics): QNST: Ethics question for the user: New York Department of State consent order 2025-C-052902 (signed 2026, return due 2026-08-17; $110,000 civil penalty) against QuinStreet Incorporated d/b/a Modernize settles ALLEGED violations of NY General Business Law 399-z(5): unsolicited telemarketing calls to numbers on the national do-not-call registry. No admission; no finding of deception in the order's text; the conduct is unwanted telemarketing, not misleading consumers. A Do-Not-Call TCPA class action (Hudson v. QuinStreet, C.D. Cal. 2:26-cv-13447, filed 2026-11-18, secondary source) is pending. Not covered by the 2026-11-26 precedent (claims handling, data protection). Is a do-not-call consent order a regulator finding of deceptive practice (exclude) or a telemarketing-compliance finding (clear)?; NVDA: Ethics question for the user: the 10-Q for the quarter to 2026-10-25 (filed late, 2026-12-09) reports material weaknesses (tone at the top; senior management did not report relationships), an independent board investigation of the CEO's relationship with a former Megaspeed executive and of possible export-control violations, and SEC, DOJ, Commerce and multiple state investigations that include NVIDIA's public disclosures. NVIDIA says export fines are reasonably possible and could be material. No regulator finding yet; the last SEC finding (2022-05-06, Securities Act 17(a)(2)/(3), crypto-mining disclosure, $5.5M) is outside the 3-year window. Keep as eligible pending findings, or exclude now?; STC: Ethics question for the user: Texas Department of Insurance consent order 2025-9573 (2025-10-24, $75,000 penalty) against Stewart Title Company. Findings include consumers signing waivers whose disclosure said escrow funds were in non-interest-bearing accounts while at least $528,039.79 of interest from 14 affiliated agents' accounts went to Stewart's operating account in 2023; settlement statements with unauthorized electronic-delivery fees (company: miscoded courier fees); commingled escrow funds. The conclusions of law cite escrow, licensing and disclosure rules, not a deceptive-practice statute. Is this a regulator finding of deceptive practice (exclude) or a compliance finding (clear)?; O: Ethics question for the user (gambling exclusion): Realty Income is landlord to two casino resorts, Encore Boston Harbor (Wynn Resorts, 2.0% of annualized base rent) and Bellagio Las Vegas (MGM, 1.1%), together 'Gaming' 3.1% of ABR, $165.6M a year (Q3 2026 supplemental, 8-K 0000726728-26-000056). VICI (a pure casino landlord) was rejected as gambling on 2026-11-28; whether a 3% passive rent share also excludes O is the user's call. Kept eligible until decided.; KRT: Ethics question for the user: U.S. Customs and Border Protection, EAPA Consolidated Case 7796, final administrative determination H338101 (2024-06-11, affirming the 2024-02-05 determination): Lollicup USA (KRT's operating subsidiary) entered Chinese lightweight thermal paper converted in Taiwan 'by evasion', i.e. 'by means of material and false documents ... or material omissions' (entered as type 01 instead of type 03 AD/CVD entries; AD/CVD case numbers omitted), so anti-dumping and countervailing deposits were not paid. The decision rests on entry classification, not intent, and is to a government, not consumers. KRT paid $1.909M (2025), $0.273M (9M 2026) and $0.788M (Oct 2026); reserve $0.927M. Is this a regulator finding of deceptive practice in the last 3 years (exclude) or a trade-compliance finding (clear)?; SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?

Not valued yet (12 candidates in `watchlist/master.csv`): CRUS, DECK, DFIN, DHR, EIKN, GRBK, MLI, NFLX, OSPN, PCTY, SSD, XZO.
