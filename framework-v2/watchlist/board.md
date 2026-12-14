# Fair value board: 2026-12-11

*Closes from `watchlist/prices/2026-12-11.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | YELP | $18.98 | $24.40 | +22.2% | 69% | $13.70 | $26.36 | FAIRLY VALUED* |
| 2 | GNTX | $20.06 | $22.33 | +10.2% | 59% | $11.82 | $23.06 | FAIRLY VALUED |
| 3 | NMIH | $36.70 | $38.71 | +5.2% | 58% | $19.87 | $37.18 | FAIRLY VALUED |
| 4 | KURA | $7.26 | $8.49 | +14.4% | 57% | $2.18 | $8.75 | FAIRLY VALUED |
| 5 | AII | $28.80 | $30.09 | +4.3% | 54% | $15.02 | $30.91 | FAIRLY VALUED |
| 6 | MIAX | $36.15 | $37.60 | +3.9% | 53% | $16.68 | $38.05 | FAIRLY VALUED |
| 7 | JKHY | $153.46 | $148.87 | -3.1% | 46% | $102.87 | $150.99 | FAIRLY VALUED |
| 8 | LULU | $95.68 | $90.97 | -5.2% | 45% | $56.47 | $102.51 | FAIRLY VALUED |
| 9 | HCI | $182.07 | $168.23 | -8.2% | 45% | $43.49 | $164.36 | FAIRLY VALUED |
| 10 | SEIC | $101.58 | $97.35 | -4.3% | 45% | $63.66 | $100.15 | FAIRLY VALUED |
| 11 | AX | $79.50 | $75.46 | -5.4% | 44% | $38.56 | $74.74 | FAIRLY VALUED |
| 12 | ACGL | $100.17 | $96.58 | -3.7% | 43% | $63.35 | $94.05 | FAIRLY VALUED |
| 13 | SLDE | $24.22 | $20.74 | -16.8% | 37% | $11.10 | $21.63 | FAIRLY VALUED |
| 14 | RELY | $25.34 | $20.71 | -22.4% | 37% | $5.27 | $21.41 | FAIRLY VALUED* |
| 15 | CTSH | $61.42 | $54.62 | -12.4% | 37% | $36.11 | $56.97 | FAIRLY VALUED |
| 16 | TROW | $96.20 | $84.10 | -14.4% | 35% | $38.73 | $80.72 | FAIRLY VALUED* |
| 17 | EVER | $28.98 | $23.12 | -25.4% | 35% | $7.25 | $24.27 | FAIRLY VALUED* |
| 18 | NVDA ⚑ | $127.53 | $97.39 | -30.9% | 34% | $43.85 | $112.04 | FAIRLY VALUED* |
| 19 | TIPT | $16.83 | $14.74 | -14.2% | 33% | $11.13 | $15.26 | FAIRLY VALUED |
| 20 | GAP | $20.25 | $15.85 | -27.7% | 30% | $9.69 | $17.19 | FAIRLY VALUED* |
| 21 | STC ⚑ | $45.67 | $29.64 | -54.1% | 29% | $8.82 | $34.32 | FAIRLY VALUED* |
| 22 | VEEV | $264.62 | $222.98 | -18.7% | 28% | $156.08 | $229.51 | FAIRLY VALUED* |
| 23 | O ⚑ | $58.79 | $53.86 | -9.2% | 27% | $44.29 | $54.14 | FAIRLY VALUED* |
| 24 | SPG | $227.78 | $186.25 | -22.3% | 20% | $134.21 | $187.96 | OVERVALUED |
| 25 | KRT ⚑ | $37.42 | $23.73 | -57.7% | 16% | $13.21 | $25.72 | OVERVALUED |
| 26 | SBC ⚑ | $6.42 | $3.45 | -86.0% | 16% | $1.34 | $3.91 | OVERVALUED |
| 27 | MSFT | $439.91 | $237.48 | -85.2% | 7% | $155.67 | $264.13 | OVERVALUED |
| 28 | HST | $25.06 | $18.02 | -39.1% | 1% | $11.69 | $17.78 | OVERVALUED |

0 UNDERVALUED, 23 FAIRLY VALUED, 5 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.6): YELP, RELY, TROW, EVER, NVDA, GAP, STC, VEEV, O. See each card.

⚑ Open eligibility question (ethics): NVDA: Ethics question for the user: the 10-Q for the quarter to 2026-10-25 (filed late, 2026-12-09) reports material weaknesses (tone at the top; senior management did not report relationships), an independent board investigation of the CEO's relationship with a former Megaspeed executive and of possible export-control violations, and SEC, DOJ, Commerce and multiple state investigations that include NVIDIA's public disclosures. NVIDIA says export fines are reasonably possible and could be material. No regulator finding yet; the last SEC finding (2022-05-06, Securities Act 17(a)(2)/(3), crypto-mining disclosure, $5.5M) is outside the 3-year window. Keep as eligible pending findings, or exclude now?; STC: Ethics question for the user: Texas Department of Insurance consent order 2025-9573 (2025-10-24, $75,000 penalty) against Stewart Title Company. Findings include consumers signing waivers whose disclosure said escrow funds were in non-interest-bearing accounts while at least $528,039.79 of interest from 14 affiliated agents' accounts went to Stewart's operating account in 2023; settlement statements with unauthorized electronic-delivery fees (company: miscoded courier fees); commingled escrow funds. The conclusions of law cite escrow, licensing and disclosure rules, not a deceptive-practice statute. Is this a regulator finding of deceptive practice (exclude) or a compliance finding (clear)?; O: Ethics question for the user (gambling exclusion): Realty Income is landlord to two casino resorts, Encore Boston Harbor (Wynn Resorts, 2.0% of annualized base rent) and Bellagio Las Vegas (MGM, 1.1%), together 'Gaming' 3.1% of ABR, $165.6M a year (Q3 2026 supplemental, 8-K 0000726728-26-000056). VICI (a pure casino landlord) was rejected as gambling on 2026-11-28; whether a 3% passive rent share also excludes O is the user's call. Kept eligible until decided.; KRT: Ethics question for the user: U.S. Customs and Border Protection, EAPA Consolidated Case 7796, final administrative determination H338101 (2024-06-11, affirming the 2024-02-05 determination): Lollicup USA (KRT's operating subsidiary) entered Chinese lightweight thermal paper converted in Taiwan 'by evasion', i.e. 'by means of material and false documents ... or material omissions' (entered as type 01 instead of type 03 AD/CVD entries; AD/CVD case numbers omitted), so anti-dumping and countervailing deposits were not paid. The decision rests on entry classification, not intent, and is to a government, not consumers. KRT paid $1.909M (2025), $0.273M (9M 2026) and $0.788M (Oct 2026); reserve $0.927M. Is this a regulator finding of deceptive practice in the last 3 years (exclude) or a trade-compliance finding (clear)?; SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?

Not valued yet (20 candidates in `watchlist/master.csv`): ADSK, CRUS, DECK, DFIN, DHR, DUOL, EIKN, FICO, GRBK, JANX, KLIC, MLI, NFLX, OSPN, PCTY, QNST, SSD, WVE, XZO, ZION.
