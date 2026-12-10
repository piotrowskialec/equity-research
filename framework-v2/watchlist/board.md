# Fair value board: 2026-12-09

*Closes from `watchlist/prices/2026-12-09.csv`. Fair value = each model's 3-year value discounted at its cost of equity (5.06% risk-free + beta x 5.0% ERP), 10,000 simulations each (`engine/value.py`). MoS = (FMV_0 P50 - price) / FMV_0 P50. UNDERVALUED when at least 75% of simulated fair values exceed the price, OVERVALUED at 25% or less. Research only, not advice.*

| Rank | Ticker | Price | FMV_0 (P50) | MoS % | P(Undervalued) | Downside (P10) | Mean | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | YELP | $19.45 | $24.38 | +20.2% | 67% | $13.68 | $26.33 | FAIRLY VALUED* |
| 2 | GNTX | $19.84 | $22.34 | +11.2% | 59% | $11.82 | $23.06 | FAIRLY VALUED |
| 3 | KURA | $7.47 | $8.49 | +12.0% | 57% | $2.18 | $8.75 | FAIRLY VALUED |
| 4 | NMIH | $37.33 | $38.69 | +3.5% | 55% | $19.86 | $37.16 | FAIRLY VALUED |
| 5 | AII | $30.25 | $30.09 | -0.5% | 50% | $15.02 | $30.91 | FAIRLY VALUED |
| 6 | MIAX | $38.79 | $37.61 | -3.1% | 48% | $16.70 | $38.06 | FAIRLY VALUED |
| 7 | HCI | $187.12 | $168.05 | -11.4% | 43% | $43.46 | $164.14 | FAIRLY VALUED |
| 8 | LULU | $99.64 | $90.87 | -9.7% | 42% | $56.40 | $102.39 | FAIRLY VALUED |
| 9 | AX | $81.66 | $75.45 | -8.2% | 40% | $38.56 | $74.74 | FAIRLY VALUED |
| 10 | RELY | $24.55 | $20.71 | -18.5% | 39% | $5.26 | $21.41 | FAIRLY VALUED |
| 11 | SEIC | $106.28 | $97.21 | -9.3% | 39% | $63.56 | $100.01 | FAIRLY VALUED |
| 12 | JKHY | $162.10 | $148.76 | -9.0% | 38% | $102.77 | $150.86 | FAIRLY VALUED |
| 13 | ACGL | $103.64 | $96.32 | -7.6% | 36% | $63.25 | $93.79 | FAIRLY VALUED |
| 14 | EVER | $29.59 | $23.11 | -28.0% | 34% | $7.25 | $24.26 | FAIRLY VALUED* |
| 15 | SLDE | $25.34 | $20.65 | -22.7% | 33% | $11.08 | $21.54 | FAIRLY VALUED |
| 16 | CTSH | $63.59 | $54.57 | -16.5% | 33% | $36.08 | $56.92 | FAIRLY VALUED* |
| 17 | TIPT | $17.22 | $14.74 | -16.8% | 30% | $11.13 | $15.26 | FAIRLY VALUED |
| 18 | GAP | $20.44 | $15.85 | -29.0% | 29% | $9.68 | $17.19 | FAIRLY VALUED* |
| 19 | TROW | $101.43 | $84.07 | -20.7% | 29% | $38.73 | $80.65 | FAIRLY VALUED* |
| 20 | STC ⚑ | $46.45 | $29.65 | -56.7% | 28% | $8.82 | $34.32 | FAIRLY VALUED* |
| 21 | VEEV | $276.22 | $222.98 | -23.9% | 23% | $156.12 | $229.49 | OVERVALUED* |
| 22 | SBC ⚑ | $6.49 | $3.45 | -88.0% | 15% | $1.34 | $3.91 | OVERVALUED |
| 23 | KRT ⚑ | $38.47 | $23.73 | -62.1% | 15% | $13.21 | $25.72 | OVERVALUED |
| 24 | MSFT | $457.89 | $237.42 | -92.9% | 5% | $155.64 | $264.07 | OVERVALUED |

0 UNDERVALUED, 20 FAIRLY VALUED, 4 OVERVALUED.

\* The verdict changes if the scenario inputs move independently or fully together (input correlation 0 or 1 instead of 0.6): YELP, EVER, CTSH, GAP, TROW, STC, VEEV. See each card.

⚑ Open eligibility question (ethics): STC: Ethics question for the user: Texas Department of Insurance consent order 2025-9573 (2025-10-24, $75,000 penalty) against Stewart Title Company. Findings include consumers signing waivers whose disclosure said escrow funds were in non-interest-bearing accounts while at least $528,039.79 of interest from 14 affiliated agents' accounts went to Stewart's operating account in 2023; settlement statements with unauthorized electronic-delivery fees (company: miscoded courier fees); commingled escrow funds. The conclusions of law cite escrow, licensing and disclosure rules, not a deceptive-practice statute. Is this a regulator finding of deceptive practice (exclude) or a compliance finding (clear)?; SBC: Ethics question for the user (rule 57: buy-now-pay-later lenders are excluded): from February 2023 to November 2025 SBC's 75%-owned Medical Payment Co., Ltd. lent patients of the related-party clinics the price of their treatment (unsecured, interest-bearing, 3 months to 5 years; $14M-$21M financed a year; run-off book $6.29M at 2026-09-30, no new loans since). The rate is not disclosed: implied yield about 6-9% a year, credit-loss provisions about 1-3% of the book, interest income at most 0.7% of revenue, no regulator finding found (sources.md, 2026-12-02). Exclude, or clear with re-open triggers?; KRT: Ethics question for the user: U.S. Customs and Border Protection, EAPA Consolidated Case 7796, final administrative determination H338101 (2024-06-11, affirming the 2024-02-05 determination): Lollicup USA (KRT's operating subsidiary) entered Chinese lightweight thermal paper converted in Taiwan 'by evasion', i.e. 'by means of material and false documents ... or material omissions' (entered as type 01 instead of type 03 AD/CVD entries; AD/CVD case numbers omitted), so anti-dumping and countervailing deposits were not paid. The decision rests on entry classification, not intent, and is to a government, not consumers. KRT paid $1.909M (2025), $0.273M (9M 2026) and $0.788M (Oct 2026); reserve $0.927M. Is this a regulator finding of deceptive practice in the last 3 years (exclude) or a trade-compliance finding (clear)?

Not valued yet (24 candidates in `watchlist/master.csv`): ADSK, CRUS, DECK, DFIN, DHR, DUOL, EIKN, FICO, GRBK, HST, JANX, KLIC, MLI, NFLX, NVDA, O, OSPN, PCTY, QNST, SPG, SSD, WVE, XZO, ZION.
