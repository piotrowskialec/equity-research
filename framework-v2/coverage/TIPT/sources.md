# TIPT (Tiptree Inc.): sources and build sheet

*Written 2026-12-04 (market date 2026-12-03) by the scheduled daily run. Research only, not advice. Model type `financial`: book value per diluted share grown by kept earnings × year-3 price / book.*

## What the company is today
Tiptree sold Fortegra (its insurance segment) to DB Insurance on 2026-05-29 ($1.65bn gross; Tiptree's 69.0% share $1,121.7M; after-tax gain $372.8M) and Reliance (mortgage) to Carrington on 2026-05-01 ($49.7M). It now holds cash and securities and has no operating business. On 2026-07-28 it agreed to buy Universal Shield Insurance Group (USIG), a specialty P&C insurer, for $100.0M in cash; closing expected Q1 2027, subject to regulators. Source: 10-Q Q3 2026, MD&A ([0001393726-26-000056](https://www.sec.gov/Archives/edgar/data/1393726/000139372626000056/tipt-20260930.htm)).

## Inputs (filed figures)
| Input | Value | Source |
|---|---|---|
| Price | $17.19 (2026-12-03 close) | Massive grouped daily bar 2026-12-03 (`watchlist/prices/2026-12-03.csv`); MetricDuck close $17.20 the same day |
| Total stockholders' equity | $902,532k (2026-09-30), no non-controlling interests | 8-K Q3 2026 release, balance sheet ([0001393726-26-000055](https://www.sec.gov/Archives/edgar/data/1393726/000139372626000055/tipt-20261028.htm)) |
| Goodwill and intangibles | none on the 2026-09-30 balance sheet (no line; Fortegra and Reliance derecognized) | same balance sheet |
| Shares outstanding | 36,877,761 (2026-09-30) | same balance sheet |
| Book value per share | $24.47 basic; **$23.99 per diluted share (used)** | 8-K Q3 2026 release, highlights |
| Cash and equivalents / marketable securities / corporate securities | $198,312k / $589,555k / $122,137k = $910.0M | same balance sheet |
| Debt | $0 (was $72.1M at 2025-12-31) | same balance sheet |
| Current tax payable | $20,358k (already deducted in book) | same balance sheet; $185.0M estimated tax paid in Q3 (10-Q MD&A) |
| Q3 2026 pretax income, continuing | $5,063k: other income (interest) $11,055k less expenses $5,989k | 8-K Q3 2026 release |
| 9M 2026 expenses | $24,037k (incl. $4.4M stock pay) | 10-Q MD&A |
| Dividend | $0.06 a quarter ($0.24 a year, about $8.9M) | 8-K Q3 2026 release |
| Buybacks | $25.0M in 2026 through 2026-10-28 at an average 30% discount to book ($17.1M by 2026-09-30) | 8-K release; 10-Q MD&A |
| Debt profile, covenants | no debt | 10-Q `footnote_debt` |
| Legal | ordinary-course proceedings only, none material | 10-Q Item 1 |

## Risks named in the filing
- **Investment Company Act:** Tiptree relies on the temporary Rule 3a-2 exclusion (about one year) while it holds cash. If it can't deploy capital in time it may have to register as an investment company or "take other actions" (10-Q risk factors). This is what pushes management to deploy the cash, so it raises the chance of an overpriced deal.
- **Related party:** Tiptree Advisors, deemed controlled by the CEO Michael Barnes, managed Fortegra's portfolio until 2026-07-31 ($7.54M of fees in 9M 2026; Tiptree's profits interest 52.0%) (10-Q note 13). Whether it will manage Tiptree's own cash or USIG's portfolio is not disclosed: not yet checked.
- **USIG:** financials not disclosed in the filings read: `MISSING: USIG book value and earnings`. The goodwill Tiptree pays (price $100.0M less USIG's tangible book) comes straight out of tangible book at closing.

## Build sheet (written before the first run; inputs frozen after it)
Starting point: book $23.99 per diluted share; price / book today 17.19 / 23.99 = 0.72.
Run-rate earnings with no deployment (estimate): interest about 4.9% a year on $910M (Q3 other income $11.06M × 4 = $44.2M) less expenses about $24M a year (Q3 $5.99M × 4) = about $20M pretax, $16M after 21% tax = **about 1.8% on $903M of book**. Interest falls with short rates; that is the floor the cash alone earns.

| Scenario | Chance | roe_y1 | roe_y3 | Year-3 P/TBV | Share change a year | Arithmetic and reason |
|---|---|---|---|---|---|---|
| Bad | 25% | -3% | 2% | 0.60 | 0% | USIG bought at a premium (goodwill assumed about $30M, 3% of book, est.) plus a second overpriced deal forced by the Rule 3a-2 clock; insurance results weak; cash earns ~2%. Market prices a cash shell with poor allocation at 0.6x (below today's 0.72) |
| Weak | 30% | 0% | 4% | 0.70 | -1% | USIG goodwill (~2-3% of book) offsets year-1 interest; most cash still idle or in low-return float; buybacks slow. Multiple stays near today's 0.72 |
| Expected | 30% | 1% | 7% | 0.85 | -2% | USIG closes Q1 2027 and more capital goes into specialty P&C; ROE builds to 7% by year 3 (half of Fortegra-era insurance returns, est.); buybacks about 2% a year (2026 pace ~3.9%: $25M / $640M). Discount narrows to 0.85x |
| Strong | 15% | 3% | 10% | 1.00 | -3% | Capital deployed well and fast, 10% ROE by year 3 (a mid-teens P&C return on deployed capital diluted by idle cash), trades at book |

- **Payout 0.25 (judgment):** $0.24 a share of dividends against Expected earnings of roughly $0.25-$1.70 a share; the engine applies it to profits only.
- **Cost of equity:** default beta 1.0 (10.06%). No governance premium: the related-party advisor is disclosed and its Fortegra mandate ended; re-check when the post-USIG investment arrangement is disclosed. Judgment.
- **Base case check:** Expected year-3 book about $26.6 × 0.85 = $22.6, plus dividends; discounted at 10.06% ≈ $17.5, close to the price. The stock is priced for the Expected case.
- Not modelled: the ~$7.9M of buybacks between 2026-09-30 and 2026-10-28 (below book, so they add a few cents to book per share); the $7.2M deferred tax asset is kept in book.

## Eligibility and ethics (2026-12-04)
Not in `universe.never`: an insurance holding company, no gambling, lending, tobacco or weapons. Searches (web, one regulator per search):
| Search | Result |
|---|---|
| "Tiptree Inc SEC enforcement action" | No enforcement action found. Only a routine 2023 SEC comment letter review and shareholder-law-firm "investigations" of the Fortegra sale price (Halper Sadeh, 2025-09-26). |
| "Tiptree FTC deceptive practice" | Nothing found |
| "Tiptree CFPB consent order" | Nothing found |
| "Tiptree attorney general settlement" | Nothing found: only Kahn Swick & Foti (a private law firm led by a former Louisiana AG) investor alerts on the Fortegra sale (2025-09-29, 2025-11-04) |
| "Universal Shield Insurance Group insurance department consent order" | No order found for USIG. The one Texas TDI hit (2024-09-26) is a different company, Universal Insurance Programs LLC. |
**Conclusion:** no regulator finding of deceptive practice in the last 3 years. Fortegra's own regulator history no longer applies (sold). **Re-check at the USIG closing:** USIG's domiciliary state insurance department by name (rule 40); the domicile is not yet checked.

## Changes after the first run
None.
