# XZO sources (Exzeo Group, Inc.: insurance technology platform and MGA services, 83.6% owned by HCI Group), collected 2027-01-02

Market date 2026-12-31 (Thursday; 2027-01-01 was a market holiday; `tools/market_date.py` printed 2027-01-01, the grouped bar for it returned 0 rows). Every number below carries its source. Estimates are labelled. Research only, not advice.

## Filings used
| Filing | Accession | Filed |
|---|---|---|
| 10-Q Q3 2026 (quarter to 2026-09-30) | [0001193125-26-449861](https://www.sec.gov/Archives/edgar/data/1873951/000119312526449861/xzo-20260930.htm) | 2026-11-05 |
| 10-Q Q2 2026 / Q1 2026 | [0001193125-26-340267](https://www.sec.gov/Archives/edgar/data/1873951/000119312526340267/xzo-20260630.htm) / [0001193125-26-211961](https://www.sec.gov/Archives/edgar/data/1873951/000119312526211961/xzo-20260331.htm) | 2026-08-07 / 2026-05-07 |
| 10-K FY2025 | [0001193125-26-076686](https://www.sec.gov/Archives/edgar/data/1873951/000119312526076686/xzo-20251231.htm) | 2026-02-26 |
| 10-Q Q3 2025 (for Q4 2025 = FY − 9M) | [0001193125-25-315970](https://www.sec.gov/Archives/edgar/data/1873951/000119312525315970/xzo-20250930.htm) | 2025-12-11 |
All statement figures: MetricDuck `get_financials` `raw_data` (SEC-filed). Text quotes: MetricDuck `get_filing_section` on the Q3 2026 10-Q (MD&A, liquidity, Note 8 related parties, revenue note, leases).

## Price
| Item | Value | Source |
|---|---|---|
| Close | **$13.20** on 2026-12-31 | Massive grouped daily bar 2026-12-31 (`watchlist/prices/2026-12-31.csv`); MetricDuck/IEX last trade $13.185 |
| Shares outstanding | **89.522897M** at 2026-10-30 | 10-Q Q3 2026 cover (MetricDuck `get_stock_price`); 89.715825M at 2026-09-30 balance sheet |
| Market value | $1,181.70M = 89.522897 × 13.20 | computed |
| IPO | November 2025, about 8M shares at $21.00 | web (Pomerantz release via PR Newswire, May 2026; Insurance Journal 2025-09-26) |

## Balance sheet (2026-09-30, $M)
| Item | Value | Source |
|---|---|---|
| Cash and equivalents | 116.404 | 10-Q liquidity table |
| Available-for-sale securities (mostly US Treasuries) | 233.779 at fair value | 10-Q liquidity ("we had $233,779 of AFS securities"); MD&A: IPO proceeds deployed "into U.S. Treasury securities during 2026" |
| Debt | 0 | 10-Q ("The Company did not have any interest expense"); MetricDuck `ttl_debt` 0 at FY2025 |
| **Net cash** | **350.183** = 116.404 + 233.779 | computed. Operating lease liabilities 6.310 left out (operating, mostly offices leased from HCI subsidiaries) |
| Contract liabilities (related-party unearned revenue) | 63.619 management fees + 8.930 technology services | Note 8. Customer prepayments sit inside the cash; not deducted (they unwind as service is delivered, costs are in the margin) |
| Enterprise value | 831.52 = 1,181.70 − 350.18 | computed |

## Income and cash flow ($M; MetricDuck raw_data)
| Period | Revenue | Operating income | OCF | Capex | Stock pay | Net income |
|---|---|---|---|---|---|---|
| FY2023 | 88.333 | 2.554 | 59.369 | 3.247 | 2.927 | 21.462 (incl. discontinued 8.561) |
| FY2024 | 133.948 | 38.017 | 191.911 | 3.334 | 3.379 | 45.321 (incl. discontinued 19.253) |
| FY2025 | 216.980 | 105.990 | 100.298 | 2.844 | 2.636 | 82.749 |
| Q4 2025 | 53.316 | 26.814 | 11.281 | 0.403 | 0.476 | 21.984 |
| 9M 2026 | 168.507 | 79.688 | 72.611 | 0.870 | 2.220 | 66.020 |
| **TTM to 2026-09-30** | **221.823** | **106.502** (48.0%) | 83.892 | 1.273 | 2.696 | 88.004 |
- The jump in FY2025 (+62% revenue, operating margin 28% → 49%) came with new affiliate agreements: "On January 1, 2025, EIS entered into a policy administration services agreement with HCM for HCPCI"; a flat per-claim fee for ClaimColony from HCM from the same date (Note 8). Earlier years are not comparable, so no 5-year normalization is possible: **TTM is the only period under today's contracts** (limitation).
- 9M 2026 vs 9M 2025: revenue +3.0% (168.507 vs 163.664); operating income +0.6%; SG&A +73% (public-company costs). Interest income 8.815 (vs 2.263); other income 0.340; tax 22.823, effective rate **25.7%** (10-Q results of operations).
- FY2024 OCF 191.9 and investing −192.5 were pre-IPO flows with HCI (not used).

## fcf0 (ESTIMATE, $M)
| Basis | Arithmetic | Value |
|---|---|---|
| Operating | TTM operating income 106.502 × (1 − 25.7%) = 79.131, + D&A 2.331 (0.585 + 1.746, cash-flow statement) − capex 1.273. Stock pay is already a cost in operating income | **80.19** |
| Cash | TTM OCF 83.892 − capex 1.273 − stock pay 2.696 = 79.923, − after-tax interest income (9M 8.815 × 4/3 = 11.753 × (1 − 25.7%) = 8.733) | **71.19** |
| **fcf0 (midpoint)** | (80.19 + 71.19) / 2 | **75.69** (34.1% of TTM revenue) |
- Why the midpoint: 9M 2026 OCF fell 16.4 against 9M 2025 on "changes in the timing of business growth and associated cash collections" (10-Q), so the cash basis may be low for timing; the operating basis has no working-capital drag. Both give the same verdict (levers table).
- Interest on net cash is taken out because the engine carries the cash separately (rule: don't count cash twice).
- EV / fcf0 = 831.52 / 75.69 = **10.99x**. Dividends: none (`dividend_payout_of_fcf` 0).

## Customers and concentration
| Item | Value | Source |
|---|---|---|
| Related-party management fee revenue 9M 2026 | 152.616 (TTIC 94.542, HCM 43.738, TRM 11.189, CRM 3.147) | Note 8 |
| Related-party other technology services 9M 2026 | 8.132 | Note 8 |
| **Related-party share of revenue** | (152.616 + 8.132) / 168.507 = **95.4%** | computed. HCI's 10-Q segment table shows Exzeo non-affiliate revenue 17.296 of 177.662 (9.7%, HCI basis; `coverage/HCI/sources.md`) |
| Managed premium / policies | $1,365.708M / 316,762 at 2026-09-30 (vs $1,201.597M / 263,753) | 10-Q key metrics: +13.7% premium, +20.1% policies |
| Premium per policy | $4,311 (vs $4,556, −5.4%) | 10-Q |
| ARR | $205.772M (vs $192.410M, **+6.9%**) | 10-Q |
| Gross / net dollar retention | 88.2% / 113.7% (vs 87.9% / 242.1%) | 10-Q |
| Florida share of managed premium | 91.6% (vs 89.9%) | 10-Q |
- 10-Q: "our continued reliance on affiliated customers"; "HCI controls the direction of our business"; "Potential conflicts of interest may arise between HCI and us". Fees are "largely based on a percentage of managed premiums" and priced by "expected cost plus a margin" (revenue note).
- Revenue grew 3% in 9M 2026 while managed premium grew 13.7%: fee per premium dollar is falling (mix toward lower-fee programs such as the reciprocals; **not enough evidence** to split it further).

## Buybacks
- May 2026 program $12.0M completed 2026-07-08 (834,250 shares); August 2026 program $25.0M, $4.98M used (303,163 shares), $20.02M left at 2026-09-30 (10-Q liquidity). Shares 90.927M (FY2025) → 89.716M (Q3 2026), −1.3% in 9 months.

## Scenario build sheet (judgment; inputs set before the first run)
| Scenario | Chance | Growth y1 / y3 | FCF margin y3 | EV/FCF y3 | Shares a year | Arithmetic and reason |
|---|---|---|---|---|---|---|
| Bad | 25% | −8% / −3% | 28% | 7x | −0.5% | HCI or its reciprocals re-set fees (HCI owns 100% of the payer side and only 83.6% of Exzeo, so a lower fee moves value to HCI), or Florida premiums fall (premium per policy already −5.4%): revenue ~197 by year 3 (221.8 × 0.92 × 0.945 × 0.97 ≈ 197); margin back toward the FY2024-25 average as fixed public-company costs stay. 7x (~14% FCF yield): a captive vendor with one controlling customer |
| Weak | 25% | 0% / +2% | 32% | 9x | −1% | Managed premium grows but the fee rate keeps slipping (9M 2026: premium +13.7%, revenue +3%); margin a little under today's 34.1% as SG&A keeps rising |
| Expected | 35% | +4% / +6% | 34% | 11x | −1% | ARR +6.9% a year is the run rate; margin flat at TTM; multiple at today's 11.0x; buybacks at the 2026 pace (~$25-37M a year ≈ 1%) |
| Strong | 15% | +9% / +12% | 37% | 14x | −1.5% | Third-party carriers and new states (13 states today) lift non-affiliate revenue; operating leverage on a fixed cost base (10-Q: "relatively fixed cost structure"); a re-rating toward software multiples as concentration falls |
- **Chances (judgment):** Bad 25% because 95% of revenue is set by the controlling holder, revenue growth has slowed to 3% while premium grows, and Florida is 91.6% of premium (one hurricane market).
- **Cost of equity:** 5.06% + 1.0 × 5% + governance 2.5% = **12.56%**. Beta default (about 13 months of trading, not measured). Governance premium follows the SBC precedent (control plus related-party pricing; user brief 2026-12-02).
- **Hand check (Expected, year 3):** revenue 221.8 × 1.04 × 1.05 × 1.06 ≈ 256.8; × 34% ≈ 87.3 FCF; × 11 ≈ 960 EV; + net cash 350 + kept FCF (~77 + 82 + 87 ≈ 246) − buybacks (~36) ≈ 1,520 equity / ~86.9M shares ≈ $17.5; ÷ 1.1256³ = 1.426 → ≈ $12.3 today. Engine: $17.46 in 3 years, $12.24 today.

## Eligibility and ethics (2027-01-02)
Not in `universe.never`: insurance software and MGA services; no gambling, lending, tobacco or weapons. Searches (web, one regulator per search; rules 24, 40, 41):
| Search | Result |
|---|---|
| SEC: "Exzeo SEC enforcement action" | None found. Pomerantz LLP "investigation" notices (May 2026) after the Q1 2026 revenue miss and a 19.3% one-day fall to $13.94 on 2026-05-07: a law-firm solicitation, not a regulator finding |
| FTC: "Exzeo FTC deceptive practices settlement" | None found |
| State AGs: "Exzeo attorney general settlement consumer" | None found |
| Florida OIR (primary regulator of MGAs and the customer carriers): "Exzeo Florida Office of Insurance Regulation consent order" | None against Exzeo. Its largest customer TypTap (TTIC) has OIR consent order 2025-05-23 ($150,000; Hurricane Ian claims: independent adjuster reports missing in 73 of 319 claims, 27 late acknowledgements; OIR release 2025-09-02). Exzeo is TypTap's MGA and handles claims, so the order touches its work. **User precedent 2026-11-26 (rule 42; `coverage/HCI/sources.md`): this order is not deceptive practice.** Classified by that precedent; no hold |
| Florida DFS | The same 2025-09-02 release (DFS/OIR joint); no separate Exzeo item |
| CFPB | Not searched: not a consumer-finance business |
| Legal proceedings (10-Q Q3 2026) | "not a party to any legal proceedings" expected to be material |
**Conclusion:** no regulator finding of deceptive practice against Exzeo in the last 3 years. No `hold_reason`.

## Next event
- Q4 and FY2025 results were in the 10-K filed 2026-02-26; FY2026 results **~2027-02-25 (est.)** (10-K 2026-02-26 + 52 weeks). Re-value on the release: fee rate per managed premium, non-affiliate revenue, 2027 affiliate contract terms.

## Levers tested after the first run (rule 69; model unchanged)
Card: **22%** at correlation 0.6 (OVERVALUED); 9% at 0 and 26% at 1: **the verdict rests on the correlation judgment** (FAIRLY VALUED at 1). Hand check (Expected ≈ $12.3) vs engine $12.24. Each lever on a scratch copy of `model.json` (`python3 -m engine`):
| Lever | Median fair value | Chance worth more than $13.20 |
|---|---|---|
| Model as filed | $10.49 | 22% |
| Every year-3 multiple −20% | $9.29 | 9% |
| Every year-3 multiple +20% | $11.69 | 35% |
| Every year-3 margin +2 pts | $10.93 | 26% |
| Every year-3 margin −2 pts | $10.04 | 18% |
| Bad 15%, Expected 45% | $11.20 | 27% |
| No governance premium (Ke 10.06%) | $11.22 | 29% |
| fcf0 on the operating basis (80.19) | $10.52 | 22% |
| fcf0 on the cash basis (71.19) | $10.45 | 22% |
| 40% haircut on cash and Treasuries (SBC precedent) | $8.92 | 12% |
| All generous: multiples +20%, margins +2 pts, Bad 15%, no premium | $13.99 | 58% |
Four single levers (multiples +20%, margins +2 pts, gentler chances, no governance premium) each lift the chance past the 25% line; none comes near UNDERVALUED, and all generous levers together give 58%. The fcf0 basis does not matter (22% either way). The year-3 multiple drives fair value most (rank correlation +0.90), then the year-3 margin (+0.79). **Weakest input:** the year-3 multiple, because there is no listed peer with 95% of revenue from its controlling holder, and the governance premium (a judgment copied from SBC). Read: OVERVALUED at the line, resting on judgment; the stock at 11x EV/FCF with 30% of its market value in cash looks cheap on a multiple, but at a 12.56% cost of equity and 3-6% growth the fees set by HCI do not earn the price.

## Changes after the first run
| Input | Old → new | Why | Effect |
|---|---|---|---|
| (none) | | | |
