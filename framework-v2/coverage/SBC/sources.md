# SBC sources (SBC Medical Group Holdings Inc.), collected 2026-12-01

Market date 2026-12-01 (`python3 tools/market_date.py`, New York). The valuation uses the **2026-11-30 close of $5.97** (the user's valuation basis, and the close all three third-party reports dated 2026-12-01 use); the 2026-12-01 close was $5.95 (Massive), −0.3%, recorded as a check only. Every number below carries its source. Estimates are labelled. Third-party figures (LSEG, SmartConsensus, Morningstar) are comparison only, never inputs (framework `CLAUDE.md`, Data table).

Filings used (SEC EDGAR, CIK 0001930313, all read through MetricDuck unless marked):
- FY2025 10-K, filed 2026-03-27: [0001193125-26-127557](https://www.sec.gov/Archives/edgar/data/1930313/000119312526127557/sbc-20251231.htm)
- FY2025 10-K/A (Part III: Items 10–14), filed 2026-04-30: [0001493152-26-020748](https://www.sec.gov/Archives/edgar/data/1930313/000149315226020748/form10-ka.htm)
- Q1 2026 10-Q, filed 2026-05-14: [0001193125-26-222737](https://www.sec.gov/Archives/edgar/data/1930313/000119312526222737/sbc-20260331.htm)
- Q2 2026 10-Q, filed 2026-08-13: [0001193125-26-347843](https://www.sec.gov/Archives/edgar/data/1930313/000119312526347843/sbc-20260630.htm); Q2 release 8-K [0001193125-26-347825](https://www.sec.gov/Archives/edgar/data/1930313/000119312526347825/sbc-20260813.htm)
- Q3 2026 10-Q, filed 2026-11-13: [0001193125-26-459250](https://www.sec.gov/Archives/edgar/data/1930313/000119312526459250/sbc-20260930.htm); Q3 release 8-K [0001193125-26-459242](https://www.sec.gov/Archives/edgar/data/1930313/000119312526459242/sbc-20261113.htm)
- 8-K cybersecurity incidents, filed 2026-11-19: [0001493152-26-053135](https://www.sec.gov/Archives/edgar/data/1930313/000149315226053135/0001493152-26-053135-index.htm)
- 8-K annual meeting and restated charter, filed 2026-07-14: [0001493152-26-033195](https://www.sec.gov/Archives/edgar/data/1930313/000149315226033195/0001493152-26-033195-index.htm)
- DEF 14A, filed 2026-05-28: [0001493152-26-025514](https://www.sec.gov/Archives/edgar/data/1930313/000149315226025514/formdef14a.htm) (MetricDuck has no text for it; read on EDGAR on 2026-12-01; the ownership table was model-extracted twice with matching numbers, see "Ownership")
- Form 4, Yoshiyuki Aikawa, filed 2026-04-29: [0001493152-26-019703](https://www.sec.gov/Archives/edgar/data/2037003/000149315226019703/ownership.xml) (read verbatim on EDGAR)
- FY2024 10-K, filed 2025-03-28: [0001641172-25-001062](https://www.sec.gov/Archives/edgar/data/1930313/000164117225001062/form10-k.htm) (figures via MetricDuck `get_financials` only)

## Is the name allowed?
| Test | Value | Pass? | Source |
|---|---|---|---|
| Facet | Not growth: TTM revenue growth +6.69% (190.40 vs 178.46) and −20.10% the year before (178.46 vs 223.34). Not a clean compounder: FCF after stock pay positive in FY2023–FY2025 (FY2024 only $5.00M after the one-off $13.02M listing warrant expense), FY2022 not checked in filings (Morningstar shows −$14.41M). Facet **other**, valued on the growth engine (FCF after stock pay) like a compounder | yes (growth is a label, not a gate) | MetricDuck `get_metric_history(revenues, TTM)`; `get_financials` annual |
| Banned categories | Management services to aesthetic and other medical clinics in Japan. No gambling, tobacco or weapons. **Consumer lending:** unsecured installment loans (3 months to 5 years) to patients of the related-party clinics from February 2023; suspended November 2025, no new loans since; run-off book $6.29M at 2026-09-30 (current $3,966,531 + non-current $2,325,289); interest income from it $638,221 in 9M 2026 (0.42% of revenue), booked in revenue. Question for the user (rule 57: buy-now-pay-later counts as predatory lending): set as `hold_reason` | **question** | 10-Q Q3 2026 Note 2(f); balance sheet |
| Banned tickers | not BRK, COST, LLY | yes | `config/framework.yaml` |
| Size | Market value $612.38M = 102,576,943 shares × $5.97 (≥ $500M Core floor) | yes | 10-Q Q3 2026 balance sheet; Massive close 2026-11-30 |
| Trading | 20-day average $2.65M a day (2026-11-02..2026-11-30, mean of volume × VWAP = 2,647,493.84); below the $5M Core floor, inside the $1M–$5M Small-Cap Tier band | Small-Cap Tier: `small_cap: true`, 2% cap | Massive daily bars, `query_data` 2026-12-01 |
| Deceptive practice, last 3 years | No regulator finding found (ethics table below) | yes | searches below |

20-day volume: 441,774 shares a day (Massive, 2026-11-02..2026-11-30); 63-day 278,028 shares and $1.53M a day. LSEG shows 348,930 and SmartConsensus 535,193 average daily shares (different windows; not used).

## Price, size and trading
| Item | Value | Source |
|---|---|---|
| Close | $5.97 on 2026-11-30 | Massive daily bars (`/v2/aggs/ticker/SBC/range/1/day/2024-09-01/2026-12-01`); MetricDuck overview shows the same close |
| Close, next session (check only) | $5.95 on 2026-12-01 | Massive `/v2/aggs/ticker/SBC/prev` |
| Shares outstanding | 102,576,943 (103,881,251 issued less 1,304,308 treasury, 1,034,308 held by the company and 270,000 by a subsidiary); unchanged since 2025-12-31 | 10-Q Q3 2026 balance sheet and Note 15; 10-K Item 5 |
| Market value | $612.38M = 102.576943 × $5.97 | computed |
| 20-day price move | +13.18% ($5.275 on 2026-10-30 to $5.97): under 15%, no cause required. Inside the window: $5.34 (2026-11-12) → $7.35 (2026-11-13, Q3 results, +37.6% in a day) → $6.18 (2026-11-16) → $6.27 (2026-11-18) → $5.60 (2026-11-19, the day the cybersecurity 8-K was filed) → $5.17 (2026-11-20) | Massive daily bars |
| Daily volatility | 500 daily log returns 2024-12-02..2026-12-01: daily standard deviation 4.70%, annualized 74.7%; worst day −39.8% (log), best +31.9% (log) | Massive, `query_data` |

## Income and cash flow (USD; the books are kept in JPY)
| Period | Revenue $M | Operating income $M | Net income to SBC $M | OCF $M | Capex $M | Stock pay $M |
|---|---|---|---|---|---|---|
| FY2023 | 193.54 | 70.66 | 39.37 | 50.67 | 8.54 | not tagged |
| FY2024 | 205.42 | 70.30 | 46.61 | 20.58 | 2.56 | 13.02 (warrants to a listing service provider, one-off) |
| FY2025 | 173.61 | 67.49 | 50.99 | 24.67 | 1.40 | 0.00 |
| 9M 2025 | 134.04 | 54.64 | 36.79 | −27.30 | 0.60 | 0.00 |
| 9M 2026 | 150.83 | 63.10 | 37.69 | 50.25 | 1.21 | 0.02 |
| TTM to 2026-09-30 | **190.40** | **75.95** | **51.89** | **102.21** | **2.01** | 0.02 |

- Sources: MetricDuck `get_financials` (annual and quarterly, `raw_data`); 9M figures from the Q3 2026 release 8-K. TTM = FY2025 + 9M 2026 − 9M 2025: revenue 173.607489 + 150.830150 − 134.040783 = 190.396856; operating income 12.848892 (Q4 2025) + 63.097832 = 75.946724; net income to SBC 14.200291 + 37.693635 = 51.893926; OCF 51.963922 + 9.231938 + 22.509310 + 18.506140 = 102.21131; capex 0.797528 + 0.124995 + 0.084396 + 1.005030 = 2.011949; D&A 0.673684 + 2.979917 = 3.653601.
- Quarterly revenue $M: Q1 2025 47.33, Q2 43.36, Q3 43.35, Q4 39.57, Q1 2026 43.06, Q2 49.19, Q3 58.58 (MetricDuck).
- **Why FY2025 revenue fell 15.5%** (10-K MD&A): franchising revenue −24.72% and management services −44.22% after "the revision of the fee structure for determining service fees for each clinic of MCs ... effective as of April 1, 2025", the end of clinic staff support services (January 2025 merger of Shobikai Sub) and a smaller customer rewards program; rental services +42.69%. FY2025 operating income fell only 4.0% because FY2024 carried a $15.06M impairment and the $13.02M warrant expense.
- **Why Q3 2026 revenue rose 35.13%** (10-Q MD&A): management services +73.28% "mainly due to revisions to management service and call-center service fee structures with certain medical corporations, effective June 1, 2026 and July 1, 2026"; rental +29.64% (NEO Skin Clinic equipment); Waqoo segment $5,554,162 (acquired 2025-12-19, consolidated on a 3-month lag). The Q2 release (8-K 2026-08-13, Issuer-published) says the fee revisions with "five specific affiliated medical corporations" and Rize/Gorilla clinics should add "approximately $15 million annually (converted at ¥158.1/US$)" at full-year effect.
- **Organic growth:** goodwill rose from $4.92M (2025-09-30) to $15.43M (2025-12-31) with Waqoo (MetricDuck balance sheet); intangibles from $1.58M (2025-06-30) to $47.74M. TTM revenue includes about two quarters of Waqoo; part of TTM and Q3 growth is acquired (estimate; not split in the filings beyond the segment line).
- **One-offs inside reported earnings:** FY2025 gain on redemption of life insurance policies $8,746,138 (in 9M 2025); FY2025 gain on sale of land in October 2025 (closure of the Irvine clinic; inside other income $5,113,637); FY2025 FX gain $2,002,789; 9M 2026 FX gain $946,850; secondary-offering expenses of about $1.4M paid by the company in 9M 2026 (Note 15). Effective tax rate FY2025 37.80%, FY2024 36.44%; 9M 2026 38.17% = 24,729,409 / 64,792,830.
- Cash taxes paid: $21,135,092 in 9M 2026 vs $37,555,740 in 9M 2025 (Q3 release cash flow statement).
- No numeric revenue or earnings guidance in the Q3 2026 release; the only quantified outlook is the $15M fee-revision effect above.

## FCF for the model (written before the first engine run)
Owner FCF = OCF − capex − stock pay. SBC's OCF swings by tens of millions a quarter with related-party working capital (receivables from the clinics, equipment leased to them, the patient-loan book, Japanese tax payment timing), so the TTM figure is not representative:
- TTM OCF − capex = 102.21 − 2.01 = **$100.20M (52.63% of revenue)**, flattered by Q4 2025's $51.96M, which reversed 9M 2025's −$27.30M (related-party receivables +$28.03M and finance-lease receivables +$9.23M in 9M 2025; Q3 release cash flow statement).
- FY2025 OCF − capex = 24.67 − 1.40 = $23.27M (13.40%); 9M 2026 OCF − capex − stock pay = 50.25 − 1.21 − 0.02 = $49.01M (32.50%), helped by the loan run-off (+$7.16M) and income tax payable (+$7.71M).
- Cash conversion (OCF / net income): FY2025 0.48, 9M 2026 1.29, TTM 1.97.
- **Used: the 8-quarter average, Q4 2024..Q3 2026.** OCF −7.303298 + 1.928621 − 8.339789 − 20.884258 + 51.963922 + 9.231938 + 22.509310 + 18.506140 = 67.612586; capex 0.590358 + 0.253725 + 0.306706 + 0.043053 + 0.797528 + 0.124995 + 0.084396 + 1.005030 = 3.205791; stock pay 0.215237 + 0.007854 + 0.011687 = 0.234778. FCF after stock pay 64.172017 over 2 years = **$32.09M a year**.
- Interest on net cash (skill, "Traps"): TTM interest income 0.474826 (9M 2026) + 0.198315 (FY2025) − 0.198599 (9M 2025) = $0.474542M; after tax at 38.17% = $0.2934M. **fcf0 = 32.0860 − 0.2934 = $31.79M**, 16.70% of TTM revenue (estimate: the 8-quarter average is a judgment; it includes the 2025 fee cut and the 2026 fee rise).
- Finance leases: none obtained in 9M 2026 (finance-lease right-of-use assets obtained: $0); liability $0.15M, counted as debt below. Operating leases (liability $10.30M) are rent and stay inside FCF; not counted as debt.

## Balance sheet and net cash (10-Q Q3 2026, 2026-09-30)
| Item | Value | Source |
|---|---|---|
| Cash and cash equivalents | $198,428,275 | 10-Q balance sheet |
| Time deposits | $4,000,000 | same |
| Bank and other borrowings | $33,603,133 = 8,757,956 current + 24,845,177 non-current | same |
| Finance lease liabilities | $150,948 = 88,091 + 62,857 | same |
| OT Midco commitment | $5,000,000 payable December 2026 (Note 19) | 10-Q Note 19 |
| Non-controlling interests (Waqoo minority, book) | $16,624,362 | 10-Q balance sheet |
| **Net cash used in the model** | **$147.05M** = 198.428275 + 4.0 − 33.603133 − 0.150948 − 5.0 − 16.624362 = 147.049832 → `net_debt_mn` −147.05 | computed |
| Left out of net cash (estimate, conservative) | long-term investments in MCs – related parties $17,787,217; equity-method investment (OrangeTwist, OT Midco) $19,157,291; long-term investments $1,880,112; MEDIROM convertible bond $318,297; patient-loan book $6,291,820; operating lease liabilities $10,295,846 | 10-Q balance sheet |
| Company's own "Net Cash" (non-GAAP) | $154M = cash − borrowings and finance leases ($34M) − operating leases ($10M); our arithmetic 154.38 | Q3 release footnote 4 |
| Enterprise value | $465.33M = 612.38 − 147.05 | computed |
| EV / fcf0 | 14.64x = 465.33 / 31.79 | computed |
| EV / TTM net income to SBC | 8.97x = 465.33 / 51.89 | computed |
| P/E (TTM) | 11.80x = 5.97 / (51.893926 / 102.576943) | computed |
| Guarantee | $201,722 of debt of the representative director of SBC Sealane (10-Q Note 19); $228,210 of the CEO's debt at 2025-12-31 (10-K Note 22) | filings |

**Related-party assets** at 2026-09-30: receivables $30,931,517 + finance-lease receivables $30,591,821 + investments in MCs $17,787,217 + prepaid and other receivables $2,522,970 + MEDIROM bond $318,297 = **$82.15M, 19.34% of total assets ($424,823,059)** (10-Q Note 17). Related-party revenue: $135,205,614 of $150,830,150 in 9M 2026 (89.64%); $53,518,360 of $58,581,520 in Q3 (91.36%). Customers A, B and C were 24%, 20% and 18% of 9M 2026 revenue (Note 2(p)).

## Discrepancy audit (the user's five items)

### 1. Morningstar: 5 stars / $8.33 vs 2 stars / $5.65
Morningstar Quantitative Equity Research Report, released 2026-11-17 04:05 UTC (file supplied by the user). The header (dated 2026-11-17 06:41 UTC) shows 5 stars, Quantitative Fair Value $8.33, Medium uncertainty, last close $6.17, Price/Fair Value 0.74, 1-Star price above $10.25, 5-Star price below $6.77. The "Valuation as of 14 Nov 2026" text block shows 2 stars, $5.65 fair value, High uncertainty, "trades at a 30% premium".
- **Why they differ:** the text block is three days older than the header and straddles the Q3 release (2026-11-13). Its "30% premium" implies a price of $7.35 (= 5.65 × 1.30, 7.345), which is exactly the 2026-11-13 close (Massive). The header uses the 2026-11-16 close ($6.17 in Morningstar; $6.18 in Massive) and a fair value recomputed after the Q3 numbers. The quantitative fair value is a statistical model refreshed daily ("calculated daily and derived from the analyst-driven ratings of a company's peers", report p. 4); it moved 47% (5.65 → 8.33) in three days.
- **Both star ratings follow mechanically from Morningstar's own rule** (p. 4): ln(8.33 / 6.17) = 0.3002, above one uncertainty unit, which the header's star prices imply is 0.2074 (ln(10.25 / 8.33) = ln(8.33 / 6.77) = 0.2074): 5 stars. ln(5.65 / 7.35) = −0.263, between −1 and −0.5 units of a High uncertainty: 2 stars.
- **Morningstar's table does not reconcile with the filings** (we use neither the rating nor its fair value): FY2024 operating income 85.36 vs 70.30 filed; "Avg Shares Outstanding" 102.58 for FY2025 vs 103.00M diluted weighted shares filed (102.58M is the period-end count); market cap $635.59M implies 635.59 / 6.17 = 103.013M shares, the 2024-09-30 count (103,020,816), not today's 102,576,943.

### 2. Cash flow and earnings quality
- **Morningstar FCF does not equal its own OCF − capex in any year**: FY2023 50.64 − 11.21 = 39.43 vs 47.11 shown; FY2024 20.58 − 3.41 = 17.17 vs 64.06; FY2025 24.67 − 2.70 = 21.97 vs 48.50; TTM 102.21 − 3.36 = 98.85 vs 48.57. The FCF line could not be reproduced from filed figures; it is not used.
- **OCF $102.21M (TTM) is filed** (MetricDuck sums of 10-K and 10-Q facts; same as Morningstar). Capex is $2.01M on the filed "purchase of property and equipment" line (MetricDuck); Morningstar's $3.36M likely adds "prepayments for property and equipment" ($888,098 in 9M 2026 alone); the Q4 2025 prepayment figure was not pulled, so this is not confirmed: `[UNVERIFIED - REQUIRES MANUAL FILING CHECK]` (FY2025 10-K cash flow statement, prepayments line).
- **LSEG accruals 43.2% (FY2025) and DSO 106.5 days (FY2025):** consistent with the filings in direction. FY2025 net income $51.05M against OCF $24.67M (conversion 0.48). DSO on our basis at 2026-09-30: trade plus related-party receivables (2,540,219 + 30,931,517) / TTM revenue × 365 = **64.2 days**; adding finance-lease receivables from the clinics (30,591,821) = **122.8 days**. LSEG's 106.5 sits between the two; its exact receivables basis is not disclosed.
- **Franchisee working capital:** receivables from the CEO's relatives' clinics rose $28.03M in 9M 2025 and $3.50M in 9M 2026; finance-lease receivables (equipment leased to the clinics, recognized as sales-type leases, so the equipment spend runs through operating cash flow) rose $9.23M and $4.05M. Related-party receivables plus finance-lease receivables = $61.52M = 32.31% of TTM revenue (working-capital intensity used in the build sheet).

### 3. Share count and market value
| Source | Shares | Market value | Reconciliation |
|---|---|---|---|
| 10-Q Q3 2026 / DEF 14A record date 2026-05-20 | 102,576,943 outstanding | $612.38M at $5.97 | used |
| SmartConsensus 2026-12-01 | 102.8M | $614M | 102.750816M (2024-12-31 count, MetricDuck) × 5.97 = 613.42; 102.8 × 5.97 = 613.72: a stale count |
| LSEG 2026-12-01 | not shown | $603M | 603 / 5.97 = 101.005M shares, or 603 / 102.576943 = $5.8785 a share; matches neither a filed count nor a close: not reproducible |
| Morningstar 2026-11-17 | 102.58 "avg" | $635.59M at $6.17 | 103.013M implied (the 2024-09-30 count) |
| Weighted average (EPS) | 102,576,943 basic and diluted, 3Q and 9M 2026 | | equals outstanding: no change in 2026 |
- **Warrants:** 12,134,375 at $11.50 (11,500,000 public, SBCWW; 634,375 private), 3.05 years left at 2026-09-30 (expiry about October 2029, inside our 3-year horizon); out of the money today; 11.83% of shares; $139.55M of cash if exercised (10-Q Note 15; 10-K Item 5). Engine issuance is at the modelled price, so it cannot show strike-price dilution; the Monte Carlo applies it (treasury method) whenever the year-3 price exceeds $11.50.
- **Equity pay:** Waqoo stock acquisition rights only ($19,541 expense in 9M 2026). No SBC options or RSUs disclosed.
- **Buybacks:** $5.0M program completed July 2025 (Morningstar 2025 buyback yield 1.13%); $20.0M program authorized 2025-12-29, ends 2026-12-31, **nothing bought through 2026-09-30** (10-Q Note 15). February 2025: 860,435 incentive shares issued to Mehana Capital (non-redemption agreements, no proceeds; 10-K Item 5).

### 4. Governance and liquidity
- **Ownership (DEF 14A, as of 2026-05-20, 102,576,943 shares):** Yoshiyuki Aikawa 83,839,460 shares, **81.7%** (78,839,460 direct + 5,000,000 through Aikawa Investment Co., Ltd., wholly owned); Aikawa Equity Management Co., Ltd. 5,284,500 (5.2%; Aikawa owns 8,616 of its shares, equal to 861,600 SBC shares, and disclaims control, Form 4 footnote F2); directors and officers as a group 83,854,460. Free float = 102,576,943 − 83,839,460 − 5,284,500 − 15,000 = **13,437,983 shares (13.1%, $80.23M at $5.97)**. The user's 81.5% (LSEG: 83.8M shares) = 83.8 / 102.8, LSEG's share count; on the filed count it is 81.7%.
- **Controlled company** (DEF 14A): qualifies for Nasdaq exemptions (majority-independent board, independent nominating and compensation committees); says it "does not intend to rely on these exemptions" but "may use these exemptions now or in the future". Board: 3 of 5 directors independent (10-K/A Item 13).
- **Who sets SBC's prices:** the clinics are run by medical corporations whose members (shain) are the CEO's relatives, who "account for two-thirds of the general meeting of members" (10-K risk factors). SBC has "no right to elect the Members, no decision-making ability and no right to receive dividends" (10-Q Note 2(a)). Fee levels were cut from 2025-04-01 (FY2025 revenue −15.5%) and raised from 2026-06-01 and 2026-07-01 (about +$15M a year). Both decisions sit inside one family.
- **Controls:** material weaknesses since FY2024, **not remediated as of 2026-09-30** (10-Q Item 4). FY2025: compensation to the CEO's mother (an officer of a subsidiary, about JPY240M / $1,604,028 per the DEF 14A) was not put to the Audit Committee in time, and a CFO bonus was not approved by the Compensation Committee in time; both ratified in March 2026 (10-K MD&A "Failures of Oversight", Item 9A). The FY2024 10-K reported "employee misconduct and misappropriation of funds at a subsidiary" and a restatement (10-K FY2025 risk factors).
- **Related-party deals (DEF 14A and 10-Q, as printed):** aircraft sold in June 2025 to General Incorporated Association SBC (CEO-controlled), with the price later raised by about $10.35M, recorded as a deemed contribution ($9,682,277 in the 9M 2025 cash flow statement); 989,802 Waqoo shares bought from the CEO on 2025-12-19 at JPY1,445 (JPY1.43B, $9.13M); SBC Kijimadaira Resort sold to SBC Inc. (CEO-controlled) on 2024-12-23 for JPY1, with JPY826M ($5,268,227) of loans "deemed effectively settled"; the company paid about $1.4M of costs for the CEO's April 2026 secondary sale (registration rights agreement, 10-K/A).
- **The CEO sold:** 3,100,000 shares on 2026-04-21 and 465,000 on 2026-04-28 at $3.25 gross ($3.0225 net) in a Maxim-led secondary; the company received nothing (10-Q Note 15; Form 4).
- **Liquidity and volatility:** float $80.23M; 20-day trading $2.65M a day; annualized daily volatility 74.7% (Massive). LSEG (comparison): Risk score 3/10; beta 1.29, downside beta 1.67; best and worst day in 90 days +37.6% / −15.9%.
- **Charter changes (2026-07-09):** "removal only for cause" removed after a Delaware class action (dismissed as moot in October 2026; $50,000 mootness fee), plurality voting removed, DGCL 203 opt-out, officer exculpation added (8-K 2026-07-14; 10-Q Note 19).

### 5. FX (USD/JPY)
- The functional currency is JPY; the USD statements translate revenue and expenses at average rates and the balance sheet at the period-end rate (10-Q Note 2(b)). Period-end JPY:US$1 157.0860 (2026-09-30) and 156.6450 (2025-12-31); 9M averages 158.5070 (2026) and 148.1284 (2025); Q3 averages 159.1066 vs 147.4096.
- **Measured hit:** in Q3 2026 the yen's 7.94% fall against the dollar cut reported revenue by $4,207,735 (7.18% of revenue) and net income by $1,391,504 (10-Q MD&A). Nearly all revenue, costs and cash are yen.
- **Volatility used in the Monte Carlo:** USD/JPY realized volatility **8.97% a year** (Massive `C:USDJPY` daily bars 2024-12-02..2026-11-30, 622 log returns, sqrt(sum of squares / 2 years)); range 140.867 (2025-04-21) to 163.863 (2026-07-28); 159.618 on 2026-11-30; 156.122 on 2025-11-28.
- The engine scenarios hold USD/JPY near today's level (no FX view). A 10% weaker yen lowers every USD figure, cash included, by about 9.1% (1 − 1/1.10): estimate.

## Cybersecurity incident (8-K filed 2026-11-19)
On 2026-11-16 an outside party accessed databases of a website system run by SBC's Japanese subsidiary: basic personal information of 1,624,000 people (2010–2023), reservation requests 255,416, web inquiries 217,769, treatment-monitor records 4,513, reviews 15,007; about 20,000 employee account records; 459 employees' bank and pension data; 14 historical card numbers (expired). Separately, a third-party reservation platform (Tribeau, used by 56 supported clinics) was accessed (12,641 reservations). Reported to Japan's Personal Information Protection Commission on 2026-11-16. "The relevant medical corporations have decided to suspend television and certain other advertising for a limited period"; new patient inquiries may decline; compensation payments may arise; part of the costs may be covered by cyber insurance; **the company "is currently unable to reasonably estimate the financial or other impacts"**. Cost and revenue effect: `MISSING` (not estimable from filings).

## Peers (MetricDuck `compare_companies`, at the 2026-11-30 close; headline figures, before stock pay)
| | SBC | AIRS | TASK | CRAI | WLDN | TRNS |
|---|---|---|---|---|---|---|
| P/E | 11.81x | −7.20x | 8.50x | 28.02x | 17.20x | 214.28x |
| EV/EBITDA | 5.63x | 17.97x | 5.60x | 15.81x | 14.51x | 26.66x |
| FCF yield | 16.35% | −3.75% | 11.59% | 0.66% | 5.91% | 2.34% |
| Operating margin (TTM) | 39.89% | −4.72% | 11.44% | 10.45% | 6.94% | 3.63% |
| ROIC | 17.50% | −3.51% | 12.83% | 16.95% | 17.33% | 2.01% |
Peers are LSEG's "Business Support Services" set (TASK, CRAI, WLDN, TRNS) plus AIRS (US aesthetic surgery). LSEG peer table: average forward P/E 17.4; industry forward P/E 20.4; SBC forward P/E 11.1, "5-year" average 8.1 (SBC has listed only since 2024-09-18, so LSEG's 5-year average covers about 2 years). MetricDuck's 16.35% FCF yield is on TTM OCF − capex ($100.20M), which the FCF section above shows is not representative.

**SBC's own range (EV / trailing net income to SBC, estimate):**
- 2026-05-18 low $2.87: market value $294.40M; net cash about $111.85M (2026-03-31 cash 167.305095 − borrowings 40.435018 − minority interest 15.022510 at 2025-12-31; Q1 10-Q via MetricDuck); EV $182.55M; TTM net income to 2026-03-31 2.458240 + 12.824636 + 14.200291 + 11.308071 = 40.7912; **4.48x**.
- 2026-11-13 high $7.35: market value $753.94M; EV 753.94 − 147.05 = $606.89M; **11.69x** TTM $51.89M.
- Today: **8.97x**.

## Third-party snapshot (comparison only; files supplied by the user)
| Source (date) | Figures |
|---|---|
| LSEG Stock Reports Plus (2026-12-01) | Average Score 8 (Optimized 9; Earnings 10, Fundamental 9, Relative Valuation 6, Risk 3, Price Momentum 4, Insider NR); trailing P/E 11.9, forward P/E 11.1; P/S 3.2; ROE 19.4%; gross margin 72.2%; net margin 27.3%; current ratio 3.7; debt/capital 11.4%; interest coverage 205.7; consensus FY2026 revenue $201.6M / EPS $0.488, FY2027 $223.9M / $0.564 (high $242.3M); 12-month target mean $10.63 (range $8.50–$12.00, 4 analysts); I/B/E/S mean Buy (3 analysts); next expected report 2027-03-25; 52-week range $2.78–$7.39 (intraday) |
| SmartConsensus (2026-12-01) | BUY, upgraded from Hold 2026-11-22; market cap $614M; 102.8M shares; average daily volume 535,193 |
| Morningstar Quantitative (2026-11-17) | TTM revenue $190.40M, operating income $75.95M (39.89%), net income $51.89M, ROIC 17.09%, 2025 buyback yield 1.13%; ratings conflict explained above |
Filed checks: TTM revenue 190.40 ✓, operating income 75.95 ✓, net income 51.89 ✓, gross margin 72.18% ✓ (MetricDuck), net margin 27.26% ✓. The 52-week closing range is $2.87–$7.35 (Massive); LSEG's $2.78–$7.39 are intraday prices.

## 5-year drawdown (`prices.csv`, `watchlist/drawdowns/SBC.csv`)
- Listed on Nasdaq 2024-09-18 (10-K Item 5) after the merger with Pono Capital Two: **`listed_on` 2024-09-18**. Neither feed has a 2024-09-18 close (IEX has no trade that day; Massive's daily bars on our plan start 2024-12-02 and its `/v1/open-close` endpoint is NOT_ENTITLED). First close behind the drawdown: **2024-09-19, $7.11**.
- MetricDuck window 2024-09-18..2024-12-01 (pulled as 2024-08-01..2024-12-05, first row 2024-08-01 as requested; IEX closes); Massive 2024-12-02..2026-11-30.
- `python3 tools/drawdown.py coverage/SBC/prices.csv`: **worst_drawdown_2y −0.7017**, $9.62 (2024-09-27) to $2.87 (2026-05-18), drawdown_since 2024-09-19.
- **Sensitivity, not used:** the SPAC-era prints before 2024-09-18 (IEX high $16.95 on 2024-08-23) would give 2.87 / 16.95 − 1 = −83.07%. Left out: before the merger the share was a claim on the SPAC trust, not on SBC's business.

## Next event
- FY2026 results, **2027-03-26 (est.)**: the FY2025 results 8-K was filed Friday 2026-03-27 (MetricDuck `get_company_events`, 8-K Item 2.02); + 52 weeks = Friday 2027-03-26. LSEG's expected date is 2027-03-25. 116 days after the price date: no implied move needed yet.
- Before it: the OT Midco $5M payment (December 2026), the end of the $20M buyback authorization (2026-12-31), the MEDIROM bond's conversion window (to 2026-12-07) and its maturity (2026-12-25); the cyber-incident cost estimate (no date).

## Ethics searches (2026-12-01; one search per regulator)
| Where (search words, date) | Finding | Date | Deceptive practice? | Counts until |
|---|---|---|---|---|
| 10-Q Q3 2026 Note 19 and 10-K FY2025 Note 22 (legal notes) | Delaware Court of Chancery class action (filed 2026-02-11) over the "remove directors only for cause" charter clause; clause removed 2026-07-09; dismissed as moot October 2026, $50,000 mootness fee. No regulator named. Guarantees of the CEO's and a subsidiary director's debt | 2026-11-13 | No (governance suit, no finding) | — |
| SEC: `"SBC Medical Group" site:sec.gov litigation OR "administrative proceeding"` (web, 2026-12-01) | None found; results were the company's own 10-Q/10-K filings | — | — | — |
| FTC: `"SBC Medical" site:ftc.gov cases` (web, 2026-12-01) | None found | — | — | — |
| CFPB: `"SBC Medical" site:consumerfinance.gov enforcement` (web, 2026-12-01) | None found (results were other companies) | — | — | — |
| State attorneys general: `"SBC Medical Group" "attorney general" settlement deceptive` (web, 2026-12-01) | None found (results were other companies) | — | — | — |
| Japan Consumer Affairs Agency (misleading representations): `湘南美容クリニック 消費者庁 措置命令` and `"Shonan Beauty Clinic" Consumer Affairs Agency order misleading advertising` (web, 2026-12-01) | None found for SBC or Shonan Beauty Clinic (results: a 2024-06-07 stealth-marketing order against a different clinic, 2022 orders against hair-removal salons) | — | — | — |
| Japan Ministry of Health, Labour and Welfare (medical advertising): `湘南美容クリニック 厚生労働省 医療広告 行政指導` (web, 2026-12-01) | None found (results: guidelines and an unrelated 2026-02 improvement order against another clinic) | — | — | — |
| Japan Fair Trade Commission (franchise rules named in the 10-K): `湘南美容クリニック 公正取引委員会 フランチャイズ` (web, 2026-12-01) | None found | — | — | — |
| Money-lending regulators (the patient-loan book): `湘南美容クリニック 医療ローン 貸金業 行政処分` (web, 2026-12-01) | None found | — | — | — |
| Administrative actions, any regulator: `湘南美容クリニック 行政処分 2025 OR 2026` (web, 2026-12-01) | None found | — | — | — |
| Japan Personal Information Protection Commission (named in the 8-K of 2026-11-19) | Incident reported by the company on 2026-11-16; no decision yet | 2026-11-16 | Watch (a report, not a finding; a data-protection finding counts only if it says the company misled people, rule 42) | — |
| Press check: Toyo Keizai Online, 2026-01-28 and 2026-01-29 (Kinichi Ogata; first page of each readable, rest paywalled) | No regulator action in the readable text; 282 franchise clinics in January 2026 | — | — | — |

No regulator finding of deceptive practice in the last 3 years was found. Open question for the user (hold): the patient-loan book (banned-category question, not a deceptive-practice finding).

## Scenario build sheet (written before the first engine run, 2026-12-01)
Base: revenue $190.40M (TTM), fcf0 $31.79M after stock pay and interest (16.70%), net cash $147.05M, 102.576943M shares. Year-3 margin = FCF after stock pay / revenue = net margin (including the minority's share) + D&A − capex and equipment prepayments − growth in clinic receivables and leased equipment − the Waqoo minority's share. Today: D&A 1.92% of revenue (3.6536 / 190.40), capex 1.06% plus prepayments about 0.6% = 1.7%, minority share 0.68% (TTM minority income 0.079604 (FY2025 0.059410 − 9M 2025 −0.020194) + 1.214435 = 1.294; /190.40), working-capital intensity 32.31% of revenue. Multiples are EV / FCF after stock pay (our basis). USD/JPY held flat. Chances and multiples are judgment.

| Scenario | Chance | Revenue path | Year-3 margin build | Year-3 multiple (why) | Shares a year |
|---|---|---|---|---|---|
| Bad | 25% | −15% in year 1 (the family-set fees are cut again, as on 2025-04-01 when revenue fell 15.5%; breach fallout), −3% by year 3 | **11%**: FY2025's 13.40% FCF margin less about 2.4 points for breach compensation and legal costs (estimate; the company cannot estimate them) | **5x**: the market's own trough, 4.48x EV / TTM net income on 2026-05-18 | 0% (buyback lapses) |
| Weak | 20% | +2% in year 1 (advertising paused after the breach; no further fee increases), +3% by year 3 | **18%**: net margin 20% + D&A 1.9 − capex 1.7 − working capital 1.0 (32% × 3%) − minority 0.7 = 18.5, rounded down; about the 8-quarter average (16.70%) | **7x**: between the trough (4.48x) and today (8.97x) | 0% |
| Expected | 40% | +12% in year 1 = full year of the June/July 2026 fee revisions (about +$9M over what TTM holds; 8-K 2026-08-13) + a full year of Waqoo (acquired, not organic) + about 2% organic after the breach; $213.2M, below the Q3 run-rate ($234.3M = 58.58 × 4) and below LSEG's FY2027 consensus ($223.9M); +6% by year 3 (network +36 clinics to 293, visits +9%, spend per visit +4% in the year to 2026-09-30, Issuer-published) | **24%**: net margin 27% (9M 2026 25.80%, Q3 28.02%) + D&A 1.9 − capex 1.7 − working capital 2.4 (32% × 7.5%) − minority 0.7 = 24.1 | **10x**: near today's 8.97x EV / net income and below the 11.69x of 2026-11-13; about 40% under the LSEG peer forward P/E average (17.4) for control, related-party pricing and unremediated material weaknesses | −1% (the $5.0M 2025 program was 1.13% of the stock) |
| Strong | 15% | +20% in year 1 (Q3 run-rate is +23% over TTM; LSEG FY2027 high $242.3M), +10% by year 3 (network growth, longevity and ASEAN; management's claims) | **27%**: net margin 31% (Q3 operating margin 45.09% × (1 − 38.17%) = 27.9% plus operating leverage) + 1.9 − 1.7 − working capital 3.2 (32% × 10%) − 0.7 = 27.3 | **13x**: above the 11.69x reached on 2026-11-13; still below every profitable peer except TASK | −1.5% |

Checks: the Bad case cuts revenue, margin and multiple together, and capex stays tiny in every case (it is about 1% of revenue); the Expected year-1 revenue ($213.2M) is below the only numeric comparison available (LSEG FY2027 consensus $223.9M); the company gives no numeric revenue guidance. Warrants ($11.50) are not in the engine (value-neutral issuance there); the Monte Carlo applies them.

## Engine run 1 (2026-12-01), inputs frozen
`python3 -m engine coverage/SBC/model.json coverage/SBC/projection.csv`: **WATCH**. Year-3 prices Bad $2.77 / Weak $4.98 / Expected $8.68 / Strong $13.25; expected 6.2%/yr, compounded 1.4%/yr, chance of loss 45%, worst case −54% (Bad), buy-below $4.70, trim-above $6.18. Gates failed: price at or below buy-below, compounded return, bad case vs history (−54% vs −70%), analyst hold (the lending question). No buy window: the Bad case is as bad as history only at $9.29 or above; the return gates need $4.70 or below (at $4.70 the Bad case is a −41% fall). With year-3 multiples 20% lower: expected 1.5%/yr, compounded −2.5%/yr, buy-below $4.10, worst −56%. The price assumes FCF growth of 2.9% a year for 10 years at a 10% discount rate. The Expected path alone needs a 25.4% year-3 margin at 10x, or 10.7x at 24.0%, to return 15% a year.

Warrants on the Strong case (not in the engine): treasury method at the engine's Strong price, (13.25 × 98.03 + 11.50 × 12.134375) / (98.03 + 12.134375) = $13.06, −1.45%. The other three year-3 prices are below the $11.50 strike.

`python3 tools/base_rates.py SBC` (r_f 4.85% on 2026-11-25): exit FCF yields 20.00% / 14.29% / 10.00% / 7.69%, all above r_f − 1%; Expected revenue CAGR 9.0% nominal (6.1% real), 70.8% of its size class does at least that (not top-decile); Strong supplies 28% of E[V] (6.2%/yr with it, 0.6%/yr without); **FLAG: Expected FCF margin 16.7% → 24.0% (+730bp)**.

Base rate: the +730bp is a recovery of cash conversion, not an operating-margin expansion. The starting 16.70% is the 8-quarter cash average, held down by the 2025 fee cut, a $28.03M build-up of related-party receivables in 9M 2025 and lumpy Japanese tax payments ($37.56M paid in 9M 2025). Operating margin is already 39.89% (TTM), the 9M 2026 cash margin was 32.50%, and the Expected 24% is built from a 27% net margin (9M 2026: 25.80%). The persistence base rate (r = 0.79 for operating margins) supports a 24% cash margin at today's operating margin. What it cannot support is the fee level itself: the June/July 2026 fee increases are a related-party decision that can be reversed, as the 2025 cut was. That risk sits in the Bad case (25%) and is not a reason to raise the Expected margin. No input changed.

## FCF after stock pay by period (report table)
| Period | OCF − capex − stock pay $M | % of revenue | Computation |
|---|---|---|---|
| FY2024 | 5.00 | 2.43% | 20.582933 − 2.564643 − 13.022692 = 4.995598; / 205.415542 (the $13.02M is the one-off listing warrant) |
| FY2025 | 23.27 | 13.40% | 24.668496 − 1.401012 − 0 |
| 9M 2026 | 49.01 | 32.50% | 50.247388 − 1.214421 − 0.019541 |
| TTM to 2026-09-30 | 100.18 | 52.62% | 102.21131 − 2.011949 − 0.019541 (Q4 2025 stock pay 0) = 100.179820; / 190.396856 |
| 8-quarter average (model) | 32.09 a year | 17.40% of 8-quarter average revenue | 8-quarter revenue: Q4 2024 44.420537 (FY2024 205.415542 − 9M 2024 160.995005) + FY2025 173.607489 + 9M 2026 150.830150 = 368.858176, i.e. 184.429088 a year; 32.086008 / 184.429088 = 17.40%. fcf0 (31.79, after interest) is 16.70% of TTM revenue |

## Market risk (Massive daily closes, `query_data`, 2026-12-01)
- Beta to SPY, daily log returns 2024-12-03..2026-11-30 (499 days): **0.57**; correlation 0.13 (so SPY explains under 2% of SBC's daily moves).
- A slope fitted on the 59 SPY down-1%-or-more days alone (demeaned within those days) gave −0.83, and the last-90-day beta 2.22: downside beta depends on the method, so it is unstable and not a usable risk measure. SBC's risk is company-specific (annualized volatility 74.7%).
- LSEG (comparison): 1-year beta 1.29, downside 1.67, correlation with the S&P 500 45% (last 90 days) and 14% (60 months). The windows differ; our 2-year figures agree with LSEG's long-run 14% correlation.
- **Bars file:** `watchlist/bars_2y/SBC.csv` backfilled 2026-12-01 with Massive daily closes 2024-12-02..2026-11-27 (one call), by checksum (rule 55): 499 rows, sum 2105.9191, position-weighted sum 515110.8012 at the source (`query_data`) and on disk. SBC's 2026-11-27 close ($5.86, day value $0.76M) was added to `watchlist/prices/2026-11-27.csv` (as JKHY's was on 2026-11-28) and `tools/daily_watch.py` re-run on that day (two runs byte-identical; one `history.csv` row added, model_price_date 2026-11-30).
- **`python3 tools/portfolio_stress.py`** (2026-12-01, bars to 2026-11-27): beta 0.57 (498 days), downside beta 0.58 (59 SPY down days, the tool's method); highest correlation with the other 13 valued names 0.13 (RELY): no cluster. Crisis templates (beta / downside beta): 1973-74 −25% / −25%, 2000-02 −24% / −24%, 2008 −29% / −29%, 2022 −12% / −12%; engine Bad case −53% at the 2026-11-27 close (−54% at $5.97); real worst 2-year fall −70%.

## Monte Carlo (`coverage/SBC/monte_carlo.py`, `monte_carlo_summary.json`, run 2026-12-01)
*Superseded 2026-12-02: the one-off script (it needed scipy, which is not in requirements.txt) was retired and its calibration moved unchanged into `model.json` `mc_config`, run by the core `engine/montecarlo.py`; the new run, with the breach reserve and FMV_0, is in "v2.1 inputs and re-run (2026-12-02)" below. The figures in this section are the 2026-12-01 record.*
10,000 paths, `numpy.random.default_rng(42)`, every path valued with `engine.growth.project` on `model.json`'s base (same cash build-up, buybacks and glide paths as the engine), then USD/JPY and the $11.50 warrants. Re-running gives byte-identical `monte_carlo_paths.csv` (md5 176246a14cb330a3582fd819ef49c3b7 both runs).
- Input centres follow the engine's probability-weighted inputs: margin 0.25 × 11% + 0.20 × 18% + 0.40 × 24% + 0.15 × 27% = 20.0% (MC sample mean 19.82%); multiple 0.25 × 5 + 0.20 × 7 + 0.40 × 10 + 0.15 × 13 = 8.6x (MC sample mean 8.76x: the 4.0x–15.0x bounds are asymmetric); year-1 growth 0.25 × −15% + 0.20 × 2% + 0.40 × 12% + 0.15 × 20% = 4.45% (MC sample mean 4.85%); year-3 growth 0.25 × −3% + 0.20 × 3% + 0.40 × 6% + 0.15 × 10% = 2.25% (MC sample mean 3.63%: the triangular keeps a +12% tail); share change 0.40 × −1% + 0.15 × −1.5% = −0.625% a year (MC −0.50%).
- Calibration: FX volatility 8.97% (Massive, above); multiple bounds 4.0x (the 4.48x trough) to 15.0x (below the 17.4 LSEG peer forward P/E average); margin bounds 6%–32% (32.50% was the 9M 2026 cash margin); year-1 growth floor −20% (FY2025 −15.48%).
- **Reconciliation bridge of the mean year-3 price (dollars a share):** engine model at the mean inputs 6.2286 → MC mean at constant FX, no warrants 6.5459 (+0.3173: convexity, Jensen's inequality, with partial correlation) → the same marginals drawn comonotonically (rank correlation 1, as in the engine's four scenarios) 6.9720 (+0.4261) → engine E[V] 7.1495 (+0.1775 = 7.1495 − 6.9720: four discrete points vs continuous distributions). The MC's actual mean adds FX +0.0856 (6.6315 − 6.5459; mean FX factor 1.0135, the convexity of a zero-median lognormal) and warrants −0.0123, giving 6.6192.
- **Median vs the engine's Base (Expected) case:** MC median $6.158 vs $8.68 (−2.522); the Expected case sits at the 79th percentile of the MC distribution, because each of its inputs is above the probability-weighted mean (the Bad case carries the downside). MC median 3-year CAGR 1.04% vs the Expected case's 13.3%.
- **Tail:** 1 path in 10,000 (0.01%) falls as far as the real −70.17%: like the Bad case, the MC credits the full $147.05M of net cash and floors the multiple at 4.0x. The 2026-05-18 trough shows the market applied a deeper discount than that (EV / net income 4.48x with about $111.85M of net cash), so the MC's left tail understates the governance risk (judgment).

## Position arithmetic
- Engine: size limit 2% (Small-Cap Tier); worst case at that size costs the portfolio −1.1% (2% × −54%).
- The real worst fall at the same size: 2% × 70.17% = 1.40% of the portfolio (estimate).

## Kill switches (judgment thresholds, set 2026-12-01)
1. SBC Core management services revenue below **$12M** in any 2027 quarter (Q3 2026 $16.40M after the June/July 2026 fee revisions; Q3 2025 $9.46M): the related-party fee increase reversed. First check: Q1 2027 10-Q (about mid-May 2027, est.).
2. SBC Core revenue below **$48M** in Q1 2027 (Q3 2026 $53.03M), or disclosed cyber-incident costs above **$10M**: the breach is doing lasting damage. First check: FY2026 results, 2027-03-26 (est.).
3. FY2026 OCF below **70%** of net income (9M 2026 129%; FY2025 48%), or related-party receivables plus finance-lease receivables above **40%** of TTM revenue (now 32.31%): cash is staying with the clinics. First check: FY2026 10-K.

## Changes after the first run
None. (The Monte Carlo, the beta and the kill switches above were added after the run; they change no model input.)

## v2.1 inputs and re-run (2026-12-02)
User brief 2026-12-02: re-value SBC on the v2.1 engine (dollar / multiple trough floor for Gate 4, present-day FMV_0 waterfall, core Monte Carlo). **No scenario input changed** (chances, growth, margins, multiples and share changes are the frozen 2026-12-01 build sheet); the blocks below are new inputs, each with its source or a JUDGMENT / MISSING / MODELLED label. Price basis unchanged: $5.97 on 2026-11-30 (Massive); 102,576,943 shares.

### Gate 4 trough (`historical_trough`)
- Trough **$2.87 on 2026-05-18** (`prices.csv`, Massive; the low of the worst 2-year fall).
- Net cash per share then **1.0904** = $111.85M (111.847567 = 167.305095 − 40.435018 − 15.022510, "SBC's own range" above) ÷ 102.576943; now 1.4336 = 147.05 ÷ 102.576943; change **+0.3432**. Basis note: the trough figure leaves out time deposits, finance leases and the OT Midco commitment that today's $147.05M includes (about $1.15M, 0.01 a share): immaterial.
- Floor = (2.87 + 0.3432) × 1.05 = **3.3738**; Bad case year-3 value $2.77: passes (engine).
- Trough multiple 4.48x is EV / TTM net income, not the model's EV / FCF after stock pay, so the engine reports the multiple path as n/a. No EV / FCF trough multiple is computed (the 8-quarter FCF at 2026-03-31 was not built).
- Loss budget (`config/framework.yaml` `max_single_name_loss` 2.5%, JUDGMENT set 2026-12-02, open for the user): 2% × −53.59% = **−1.07%**: passes.

### FMV_0 waterfall (`fmv_config`)
| Input | Value | Source or basis |
|---|---|---|
| Cash and equivalents | $198,428,275 | 10-Q Q3 2026 balance sheet (above) |
| Other cash (time deposits) | $4,000,000 | same; haircut like cash |
| Debt | $33,603,133 | borrowings, same |
| Other claims | $21,775,310 = 150,948 finance leases + 5,000,000 OT Midco + 16,624,362 Waqoo minority | same; with 0% haircut the waterfall's net cash is the model's $147.05M |
| Cash haircut | **40%** base; 0% and 60% sensitivity | user brief; JUDGMENT: a controlled company that has declared no dividend keeps the cash in Japan, and minority holders have no say in its use |
| Haircutted net cash | $66.08M at 40% (= 202.428275 × 0.60 − 55.378443); $25.59M at 60% | computed |
| Tax rate | 38.17% | 9M 2026 effective rate (above) |
| EV / EBIT | scenario multiple × (1 − 0.3817): Bad 3.09x, Weak 4.33x, Expected 6.18x, Strong 8.04x | the same multiple on after-tax operating profit; today EV / TTM operating income = 465.33 ÷ 75.95 = 6.13x |
| EBIT weight | 50% EV / EBIT, 50% EV / FCF | JUDGMENT (brief: both bases) |
| Contingent reserve | **$5M base / $15M bear / $25M P95: MODELLED STRESS RANGE, not a filed figure** | user brief; the 8-K of 2026-11-19 says the company "is currently unable to reasonably estimate" the impact of the 2026-11-16 breach (1,624,000 people's basic data) and the clinics' TV advertising pause. Skipped in Bad, whose 11% margin already carries about 2.4 points for it. Monte Carlo: lognormal, median $5M, P95 $25M (sigma 0.9785 = ln 5 ÷ 1.6449) |
| Warrants | 12,134,375 at $11.50, about October 2029 | 10-Q Note 15 (above); treasury stock method only where the year-3 price is above $11.50 |
| r_f | **4.93%** | 10-year Treasury on 2026-11-30 (Massive `/fed/v1/treasury-yields`, `macro/snapshots.csv`, recorded 2026-12-01) |
| Beta | **1.0** | JUDGMENT: market beta; the measured 0.57 rests on a 0.13 correlation and the downside beta is unstable (Market risk, above) |
| ERP | **5.0%** | Kroll recommended US ERP 5.0%, reaffirmed for year-end 2025 (kroll.com, "Recommended US Equity Risk Premium and Corresponding Risk Free Rates"); this framework's own r_f + 5% (tools/base_rates.py) |
| Small-cap premium | **0.0% added: MISSING** | no published size premium retrieved on 2026-12-02 (Kroll CRSP decile 10 is behind the Cost of Capital Navigator); see the Ke +2pp sensitivity |
| Governance spread | **250bp** | user brief (control, related-party pricing, unremediated weaknesses) |
| **Ke** | **12.43%** = 4.93% + 1.0 × 5.00% + 0.00% + 2.50% | computed |
| FMV buy-below factor | (1.1243 ÷ 1.15)³ = 0.9344 | the price that earns 15% a year if value compounds at Ke |

**Year-3 EBIT margins (JUDGMENT, anchored on filed operating margins):** FY2023 36.51% (70.66 ÷ 193.54), FY2024 34.22% reported and 47.89% before the $15.06M impairment and $13.02M warrant expense ((70.30 + 15.06 + 13.02) ÷ 205.42), FY2025 38.87% (67.49 ÷ 173.61, the year of the 2025-04-01 fee cut), 9M 2026 41.84% (63.10 ÷ 150.83), Q3 2026 45.09%.
| Scenario | EBIT margin | Build |
|---|---|---|
| Bad | 30% | 9M 2026's 41.84% less another fee cut the size of 2025's (47.89% → 38.87% = −9.02 points) less about 2.4 points of breach costs = 30.42%, rounded down |
| Weak | 36% | no further fee rise and paused advertising: between FY2023 (36.51%) and FY2025 (38.87%), rounded down |
| Expected | 42% | 9M 2026 (41.84%) held: the full-year fee revisions offset by the breach |
| Strong | 45% | Q3 2026 (45.09%) held |

**5-year owner-earnings DCF (`fmv_config.dcf`):** terminal growth **2.0%** (JUDGMENT: below the 10-year inflation expectation of 2.67%, Massive `model_10_year` 2.6663096 for 2026-11-01, for a yen business with a shrinking home population); ROIC now **17.50%** (MetricDuck `compare_companies`, Peers above); sector median ROIC **12.83%** (median of the five peers' ROIC in the same table, SBC's own 17.50% left out: −3.51, 2.01, 12.83, 16.95, 17.33); terminal value 50% Gordon, 50% exit multiple (the scenario's year-3 multiple).

### Waqoo, cash and dividends (read 2026-12-02 for "Inside Management's Mind")
- **Tender offer** (8-K filed 2025-12-15, [0001193125-25-318331](https://www.sec.gov/Archives/edgar/data/1930313/000119312525318331/0001193125-25-318331-index.htm), Item 8.01; also 10-K FY2025 "Recent Developments"): SBC Medical Group Co., Ltd. offered **¥1,900 a share** for Waqoo (TSE Growth 4937), 2025-11-14 to 2025-12-12, maximum 575,000 shares; 637,817 tendered, 575,052 bought pro rata (24.93% of voting rights); "a special related party, the largest shareholder of Waqoo" transferred all its remaining shares off-market on 2025-12-19, taking SBC above 50%. That block is the 989,802 shares bought from the CEO at **¥1,445** (DEF 14A, above): **23.9% below** the price offered to public holders (1,445 ÷ 1,900 − 1 = −0.2395).
- **Cash kept:** $198,428,275 at 2026-09-30 vs $163,773,838 at 2025-12-31, **+$34,654,437 in nine months**; working capital $199,190,891 (10-Q Q3 2026, MD&A Liquidity).
- **Dividends:** none declared; the Q3 2026 10-Q says the company "continues to evaluate alternative methods for deployment of capital, including in the form of dividends to stockholders and repurchases" (MD&A Liquidity). The 10-K's Item 5 dividend paragraph was not extracted by MetricDuck: its exact wording is MISSING.

### Report arithmetic (2026-12-02)
- Secondary-offering costs paid by SBC vs market value: 1.4 ÷ 612.38 = 0.229% (about 0.23%).
- Monte Carlo CVaR 5% as a loss: 2.633077 ÷ 5.97 − 1 = −55.9% (about −56%).
- Monte Carlo FMV_0 P50 vs price: 5.97 ÷ 4.222298 − 1 = +41.4% (margin of safety −41.4%, `monte_carlo_summary.json` `fmv0_vs_price`).

### Engine run (v2.1, 2026-12-02)
`python3 terminal.py value SBC --mc --pdf`: **WATCH**; every scenario price, return, buy-below ($4.70) and trim-above ($6.18) as on 2026-12-01. Gate 4 now passes (floor 3.37 vs Bad 2.77); the loss budget passes; still failing: buy-below (5.97 vs 4.70), compounded return (1.4%/yr vs 5%) and the analyst hold. Buy window: **at or below $4.70** (no lower bound on the v2.1 floor). FMV_0: deterministic base (Expected) $5.96, scenario-weighted $4.87; margin of safety −0.1% / −22.7%; FMV buy-below $5.57 / $4.55. 5-year DCF: $5.43 (−9.0% vs FMV_0) / $4.59 (−5.7%).

### Core Monte Carlo (v2.1, `engine/montecarlo.py`, 2026-12-02)
10,000 paths, `numpy.random.default_rng(42)`, the 2026-12-01 calibration from `mc_config`, plus the breach reserve; two runs byte-identical. Regression: with the reserve off, the first four paths' FX-translated year-3 prices equal the retired one-off's (9.132555, 3.630084, 16.931068, 4.501645) to 5e-7 (`tests/test_v21.py`). Results: `monte_carlo_summary.json`. **CALIBRATION WARNING:** the Expected case sits at percentile 80.2 of the simulated year-3 prices (79.8 of FMV_0).

### Changes after the first run
None to the scenarios. 2026-12-02: `historical_trough`, `fmv_config`, `mc_config` and `_hold_toggle` added (new v2.1 inputs, not changes to any 2026-12-01 input); the rating stays WATCH.

## User decisions and loan-book terms (2026-12-02)
- **Decisions (user, 2026-12-02):** the v2.1 judgment inputs stay: 40% cash haircut, beta 1.0, small-cap premium MISSING (0 added) with the +2pp Ke sensitivity shown; the 2.5% single-name loss budget is the repo default (a name that fails it at 5% is sized down to 2-3% with `size_cap`, never re-budgeted). SBC passes the budget at its 2% Small-Cap cap. No input changed.
- **Patient-loan terms, as filed** (10-Q Q3 2026, [0001193125-26-459250](https://www.sec.gov/Archives/edgar/data/1930313/000119312526459250/sbc-20260930.htm), Note 2(f) "Customer Loans Receivable"; read 2026-12-02 through MetricDuck):
  - started February 2023 for "certain customers of the related-party MCs ('End Customers')"; "unsecured, interest-bearing, and due in three months to five years, depending on the End Customers' choice of the loan service term"; repaid in monthly installments; SBC paid the transaction amount "directly in cash to the MC on behalf of the End Customer in the month following the purchase";
  - recorded "at gross loan receivables less unamortized costs of issuance fees or discounts, which are amortized over the life of the loan to interest income";
  - interest income (in revenue): $178,363 in Q3 2026 vs $326,049 in Q3 2025; $638,221 in 9M 2026 vs $914,692 in 9M 2025;
  - credit losses: provision $22,517 in Q3 2026 and $22,211 in Q3 2025; for nine months a reversal of $22,236 (2026) and a provision of $375,963 (2025); a loan "is charged off against the allowance after all means of collection have been exhausted and the potential for recovery is considered remote";
  - "The loan services were suspended in November 2025, no new loans have been originated since then, and all related payables to MCs were settled by December 31, 2025."
  - **MISSING:** the interest rate or APR, the size of the issuance fees, the allowance balance and any charge-off amounts. Neither the 10-Q note nor the FY2025 10-K accounting-policy note states a rate (MetricDuck `search_sec_filings` "End Customers" "interest rate", 10-K and 10-Q since 2023-06-01: no loan-rate passage). The rule 57 question stays with the user on these terms.

### v3 (2026-12-02): fair value vs price
The system now has one measurement (user brief, 2026-12-02): fair value today = the model's 3-year value per share ÷ (1 + cost of equity)³ + adjustments, with one Monte Carlo (`engine/value.py`). The v2.1 blocks (`historical_trough`, `fmv_config`, `mc_config`) were removed from `model.json`; the judgment inputs above moved, unchanged, into v3 fields: `beta` 1.0, `premiums.governance` 0.025 (cost of equity 4.93% + 1.0 × 5.0% + 2.5% = 12.43%; small-cap premium still MISSING), `adjustments` −$80.97M (40% haircut on cash and time deposits, 202.428275 × 0.40), `contingent` $5M median / $25M 95th percentile (modelled stress range, not a filed figure), `warrants` 12.134375M at $11.50 and `fx_vol` 0.0897. No scenario input changed. Result at $5.97 (2026-11-30): median fair value $3.47, 80% range $1.35–$7.27, 20% chance worth more than the price, **OVERVALUED** (`fair_value.md`). The ethics question (`hold_reason`) is still open.

## Ethics review (2026-12-02, user request: "look into SBC's ethics")
Research only. The decision on the loan book is the user's (rule 24); the evidence and my reading are below.

### The patient-loan book, from the filings
| Item | Value | Source |
|---|---|---|
| Who lent | **Medical Payment Co., Ltd.** (Japan, incorporated 2022-06-30, 75% owned, principal activity "Loan services") | 10-K FY2025 Note 1, subsidiaries table ([0001193125-26-127557](https://www.sec.gov/Archives/edgar/data/1930313/000119312526127557/sbc-20251231.htm)) |
| What | From February 2023, loans "to finance an End Customer's purchase" at the related-party clinics; unsecured, interest-bearing, 3 months to 5 years at the customer's choice, monthly installments; issuance fees or discounts amortized into interest income. To January 2025 SBC settled each purchase with an interest-free promissory note to the clinic; from January 2025 in cash the next month. "The loan services were suspended in November 2025"; **no reason given** | 10-K FY2025 Note 2(k); 10-Q Q3 2026 Note 2(f) |
| Purchases financed | $15,396,709 (2023, from February), $20,524,499 (2024), $14,219,401 (2025; the Q3 2025 10-Q shows $14,362,902 for nine months, so the two filings differ slightly) | XBRL `IssuanceOfPromissoryNotesToRelatedPartiesInConnectionWithLoanServicesProvided` (FY2024 10-K) and `PayablesToRelatedPartiesInConnectionWithLoanServicesProvided` (FY2025 10-K, Q3 2026 10-Q) |
| Book, net of allowance (current + non-current) | $14,928,778 (2023-12-31), $22,715,387 (2024-09-30), $15,406,088 (2024-12-31), $13,429,607 (2025-03-31), $16,487,259 (2025-06-30), $13,530,976 (2025-12-31), $6,291,820 (2026-09-30) | XBRL `ContractWithCustomerReceivableAfterAllowanceForCreditLossCurrent` / `...Noncurrent`, each period's 10-Q / 10-K |
| Interest income (in revenue) | $1,075,094 (2024), $1,212,626 (2025), $638,221 (9M 2026) = 0.52%, 0.70% and 0.42% of revenue ($205.42M, $173.61M, $150.83M) | 10-K FY2025 Note 2(k); 10-Q Q3 2026 Note 2(f); revenue table above |
| Credit-loss provision | $169,968 (2024), $375,963 (2025), a $22,236 reversal (9M 2026) | same notes |
| Rate charged to patients (APR) | **MISSING**: not in any filing (MetricDuck `search_sec_filings`, 2023-2026) and not on a public web page found (searches below) | — |
| Licence | **MISSING**: whether Medical Payment Co., Ltd. was registered as a money lender (Money Lending Business Act) or a credit-purchase intermediary (Installment Sales Act). The FSA and METI registries are form searches this session cannot run; web searches for the company name found no record either way, so this is a gap, not evidence of no licence | searches below |

**Estimates from the filed figures (my arithmetic, not disclosed figures):**
- **Implied yield** = interest income ÷ average book (net of allowance): 2024 **7.1%** (average of the two year-ends, $15,167,433) or 6.1% (adding 2024-09-30, $17,683,418); 2025 **8.2%** (four quarter-ends, $14,713,482); 9M 2026 annualized ($638,221 × 365/272 = $856,436) **8.6%** (average $9,911,398). Range **about 6-9% a year**. This is SBC's net yield after amortized issuance costs; the patients' APR could be somewhat higher by those costs (size not disclosed).
- **Credit-loss provisions** ÷ average book: about **1.0-1.1%** (2024) and **2.6%** (2025), with a reversal in 2026.
- **Legal ceiling for comparison:** Japan's Interest Rate Restriction Act (Art. 1) voids interest above 20% a year on principal under ¥100,000, 18% from ¥100,000 to under ¥1M and 15% from ¥1M ([Japanese Law Translation, MOJ](https://www.japaneselawtranslation.go.jp/en/laws/view/4046/ja)).

### Searches (2026-12-02; one per regulator or question, rule 41)
| Where (search words) | Finding |
|---|---|
| SEC filings, SBC only: `"loan services" suspended`; `"Money Lending Business Act" OR "money lending business" OR "Installment Sales Act"`; `"Medical Payment"` (MetricDuck, 2023-2026) | The notes above; no licence, rate or reason for the suspension in any filing |
| Web: `湘南美容クリニック 医療ローン 金利 実質年率`; `湘南美容クリニック 自社ローン OR SBCローン OR 湘南ローン 金利`; `s-b-c.net お支払い方法 医療ローン` | No page states the clinics' own loan rate; results were other clinics' credit-company loans |
| Web: `"メディカルペイメント株式会社" 貸金業 登録`; `登録個別信用購入あっせん業者一覧 経済産業省 メディカルペイメント`; `"メディカルペイメント" SBC 相川 OR 湘南` | No registry record or company page found (see Licence above) |
| Web: `湘南美容クリニック ローン 停止 2025年11月` | Nothing on why lending stopped; results were the 2026-11 data breach |
| Japan Consumer Affairs Agency: `消費者庁 措置命令 美容クリニック 2026年11月` | No order against a cosmetic clinic in November 2026 (the 2026-11-17 order was against UNI SOUND, a buy-back business: [caa.go.jp](https://www.caa.go.jp/notice/entry/048138/)) |
| Personal Information Protection Commission: `個人情報保護委員会 湘南美容クリニック 不正アクセス 2026` | No published PPC action on the 2026-11-16 breach. Press: passwords in the breached system were stored unencrypted ([TechnoEdge, 2026-11-19](https://www.techno-edge.net/article/2026/11/19/5773.html)); 1,624,000 people's basic data (8-K of 2026-11-19, above). A security failing, not a deceptive-practice finding (rule 42) |
| National Consumer Affairs Center: `国民生活センター 美容医療 ローン 契約 トラブル 2026` | Industry-wide warnings, no clinic named in the summaries read: same-day contracts on 3-year installment plans after cheap hair-removal ads ([2026-01-20](https://www.kokusen.go.jp/news/data/n-20260120_1.html); [2026-07-16, No. 233](https://www.kokusen.go.jp/mimamori/kmj_mailmag/kmj-support233.html)); 10,744 cosmetic-medicine consultations in FY2024 (figure from the search summary; the page it came from was not confirmed). Search summaries; the pages were not read in full |
| Web, English: `SBC Medical Group "loan" patients Shonan Beauty Clinic financing short seller OR investigation` | No short-seller report, regulatory probe or patient-loan complaint found |

### Reading (judgment, for the user's decision)
- **Against the exclusion:** SBC is not a lender by business (interest income at most 0.7% of revenue); the implied yield (about 6-9%) sits well under Japan's 15-20% legal ceilings; credit-loss provisions of about 1-3% do not look like lending to people who cannot repay; the program stopped in November 2025 and is running off; no regulator finding was found.
- **For caution:** this was point-of-sale credit for elective cosmetic treatment, sold by clinics the CEO's family controls (whose sales drive SBC's fees), in a sector where Japan's consumer centre warns about same-day contracts paid over years; the APR, fees, licence and reason for stopping are all undisclosed.
- **Options:** (a) clear the hold, re-opening it if lending restarts, if a regulator or court finds against the clinics' sales or credit practices, or if a patient APR above the legal ceiling comes to light; (b) exclude SBC as a precaution.
- **No practical effect today:** at $5.95 the card is OVERVALUED (20% chance worth more than the price); the stock would have to fall to about $2.08 to be UNDERVALUED.
- **Other ethics points, not exclusion triggers under the current rules** (already priced through the 2.5% governance premium and the 40% cash haircut): 81.7% founder control; related-party deals (resort sold to the CEO for ¥1 with ¥826M of loans deemed settled, aircraft price raised after the sale, Waqoo shares bought from the CEO); material weaknesses not remediated; FY2024 misappropriation at a subsidiary; the breach above.

## Monte Carlo audit (2026-12-02, user request)
Scripts run from the scratchpad on the engine's own functions (`engine/value.py`), price $5.95 (2026-12-01 close); not part of the repo.
- **Convergence:** 30 seeds × 10,000 paths: median fair value $3.51 average, standard deviation $0.04 (range $3.43-$3.59); P(fair value > price) 20.7% average, standard deviation 0.5 points (19.8%-21.8%). 200,000 paths: median $3.50, P 20.6%. Seed noise does not move the verdict.
- **The ladder is unbiased:** with correlation 1, no FX shock and no warrants, the simulated mean ($4.15) is within 1% of the scenario-weighted fair value ($4.19). The published mean ($3.93) is lower mainly because correlation 0.6 makes "everything goes right at once" rarer than the Strong scenario implies.
- **Sensitivity (one change at a time; P = chance worth more than $5.95):**

| Change | Median | P | Verdict |
|---|---|---|---|
| Card as published (correlation 0.6, Ke 12.43%, 40% cash haircut) | $3.47 | 20% | OVERVALUED |
| Input correlation 0 / 0.3 / 0.8 / 1.0 | $3.33 / $3.35 / $3.58 / $3.72 | 9% / 14% / 24% / 27% | OVERVALUED except FAIRLY VALUED at 1.0 |
| No governance premium (Ke 9.93%) | $3.77 | 24% | OVERVALUED |
| Small-cap premium +2pp (Ke 14.43%) | $3.25 | 17% | OVERVALUED |
| Measured beta 0.57 (Ke 10.28%) | $3.73 | 24% | OVERVALUED |
| Cash haircut 0% / 100% | $4.26 / $2.29 | 28% / 11% | FAIRLY VALUED / OVERVALUED |
| No FX shock / no contingent cost / no warrants | $3.49 / $3.56 / $3.47 | 20% / 21% / 20% | OVERVALUED |
| Contingent cost ×3 (median $15M, P95 $75M) | $3.32 | 19% | OVERVALUED |
| 10pp of chance Bad → Expected / Bad → Strong / Expected → Bad | $4.07 / $4.30 / $2.89 | 24% / 29% / 16% | OVERVALUED / FAIRLY VALUED / OVERVALUED |
| Year-3 multiples +2 turns in every scenario | $4.09 | 28% | FAIRLY VALUED |
| All of: no haircut, no governance premium, correlation 1 | $4.83 | 38% | FAIRLY VALUED |
| ... and multiples +2 turns | $5.52 | 46% | FAIRLY VALUED |
| ... and 10pp Bad → Strong | $6.58 | 56% | FAIRLY VALUED |

- **Reading:** the price sits above the median fair value in every single change tested, and the chance of being undervalued never passes 50% unless four favourable judgments are stacked. "Priced above most of its fair value range" is robust; "OVERVALUED" rather than "FAIRLY VALUED" is a boundary call (P 20% vs the 25% line), and it rests on the correlation, the cash haircut and the scenario chances. Verdict prices on the published card: UNDERVALUED at or below $2.08, OVERVALUED above $5.44.
- **Change made:** every card now shows the chance at input correlation 0 and 1 and says whether the verdict holds; the board marks verdicts that do not with \*. Across the 14 companies at the 2026-12-01 closes only SBC and TROW change (both FAIRLY VALUED at correlation 1).

## Ethics decision (2026-12-03, user: "clear all ethics questions for SBC")
- **Cleared:** the patient-loan question (rule 57) and the other ethics points in the 2026-12-02 review. `hold_reason` removed from `model.json`; the board no longer flags SBC (⚑).
- **Re-open triggers** (also in `model.json` `ethics_cleared`): patient lending restarts; a regulator or court finds against the clinics' sales or credit practices; a patient APR above Japan's 15-20% legal ceiling comes to light; a deceptive-practice finding or data-protection order follows the 2026-11-16 breach.
- **Unchanged valuation inputs:** governance premium 2.5% and the 40% cash haircut price control, related-party dealing and weak controls into the fair value. They are not ethics holds.
- **Re-valued** at the 2026-12-01 close $5.95 (was $5.97 on 2026-11-30), Monte Carlo v3.1, cost of equity 5.06% + 1.0 × 5.0% + 2.5% = 12.56%.

## Deeper look (2026-12-03, user: "look deeper, I believe it's undervalued")
No SBC filing since the 2026-11-19 breach 8-K (MetricDuck `list_filings`), so no input is stale.

**Engine flaw found and fixed (v3.2, every growth model):** today's net cash was carried 3 years at 0% and then discounted at the cost of equity, so $1 in the bank counted as $0.70 at SBC's 12.56%. On top of the 40% haircut that left SBC's $147.05M net cash worth about $22M (= 147.05 / 1.4263 − 80.97). The v2.1 waterfall the haircut came from applied it to face cash ($66.08M). Net cash now counts at face (`cash_at_face`), the haircut stays: $66.08M, as in v2.1. Effect: median $3.48 → $3.90, chance 21% → 24%.

**Each judgment lever alone, after the fix** (engine, 10,000 paths, price $5.95; script in the session scratchpad, not in the repo):

| Change | Median | Chance worth more | Verdict |
|---|---|---|---|
| Model as is | $3.90 | 24% | OVERVALUED |
| No cash haircut (keep 2.5% governance premium) | $4.69 | 33% | FAIRLY VALUED |
| No governance premium (keep 40% haircut) | $4.14 | 28% | FAIRLY VALUED |
| Haircut 20% instead of 40% | $4.30 | 28% | FAIRLY VALUED |
| Neither haircut nor premium | $4.93 | 37% | FAIRLY VALUED |
| Year-3 multiples +2 turns (7/9/12/15) | $4.51 | 33% | FAIRLY VALUED |
| Year-1 growth on the full Q3 fee step-up (−5/+8/+18/+25%) | $4.21 | 28% | FAIRLY VALUED |
| Bad 15% (was 25%), Expected 50% (was 40%) | $4.51 | 30% | FAIRLY VALUED |
| No breach reserve | $3.98 | 25% | OVERVALUED |
| No haircut + multiples +2 + Bad 15% together | $5.99 | 51% | FAIRLY VALUED |

**Reading:** no single lever, and not the most generous combination, gets to UNDERVALUED (75%). The gap is cash conversion: SBC earns $51.89M (TTM net income) but its 8-quarter FCF after stock pay is $31.79M, because related-party receivables and leased equipment absorb cash; the Expected case already assumes FCF reaches 24% of revenue. The current model reaches UNDERVALUED at about $2.10. What would have to be true for $5.95 to be cheap: FCF converts near net income (about 27% of revenue) and holds there, the market pays 12x or more in 3 years, and the cash is treated as fully the minority's (no haircut). Each is possible; none is shown in the filings yet. Inputs not changed: they were set before the first run and user-confirmed on 2026-12-02.
