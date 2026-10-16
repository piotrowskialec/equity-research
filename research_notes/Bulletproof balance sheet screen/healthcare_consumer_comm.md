# Cluster 2c: Non-pharma healthcare, consumer brands and services, communication/media. Bulletproof balance sheet screen (US-listed, $300M to $15B)

**As of:** prices are the 2026-10-14 close, the last close on or before 2026-10-15 (MetricDuck `get_company_overview` / `get_stock_price`). Fundamentals are TTM to the latest 10-Q or 10-K, mostly periods ending 2026-06-30. Each overview cites its source as the issuer's SEC EDGAR filings (e.g. `https://www.sec.gov/edgar/browse/?CIK=<cik>`).
**Data source:** MetricDuck MCP (SEC XBRL plus filing text). There is no web-sourced number anywhere in this file.
**Labels:** "est." marks a derived or estimated figure. "gap" means the figure was not retrieved.
**Protocol:** Gates A–E exactly as specified in `00_research_plan.md`. "ROIC" is MetricDuck's computed ROIC.

---

## Which names pass all five gates? Near-misses and why?

### Takeaway
**One name passes every gate cleanly: DECK** (Deckers Brands: HOKA and UGG).
- **PRDO** (Perdoceo Education) passes the numeric gates, with three caveats:
  - Gross margin can't be computed from XBRL (no COGS line), so it relies on an estimate.
  - Growth clears the TTM ≥10% test only with help from the 2024 University of St. Augustine (USAHS) acquisition.
  - It carries two unquantified False Claims Act suits.
- **Near-misses that fail one gate each:**
  - **LRN** fails D/E: 0.256 on debt alone, 0.335 including finance leases.
  - **CARG** fails lease coverage: cash $122.1M is below lease liabilities of $185.1M.
  - **LOPE** fails growth: about 7%. It also has 89.4% single-customer concentration.
- **YETI, LULU, FIZZ, YELP, IPAR, DUOL and EVER** fail on growth, balance sheet or moat history.
- MetricDuck's mechanical "all-gate" screen in HEALTH returned **only pharma names** (excluded) **plus SBC Medical** (revenue shrinking).

### Final ranked table (finalists; coordinator re-score columns; percentages as decimals)

Score is 0–100: balance sheet /30, moat /25, valuation /25, runway /20. Ranked by score. The verdict reflects the gates and is independent of the score.

| rank | ticker | price | price_date | mkt_cap_m | net_cash_incl_leases_m | current_ratio | de | fcf_pos_years_of_5 | intang_pct_equity | roic_ttm | roic_5y_median | gross_margin | top_customer_pct | moat_quality | ev_owner_fcf | pe | rev_growth_3y | rev_growth_ttm | driver | red_flags | gates_passed | score (BS/M/V/R) | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | DECK | 82.82 | 2026-10-14 | 11324 | 1130 | 2.75 | 0.00 (0.21 incl. op leases) | 5 | 0.013 | 0.356 | 0.340 | 0.578 | <0.10 (top-10 = 0.237) | narrow | 9.5 | 11.65 | 0.147 | 0.079 | moderate | fashion/brand cycle (UGG); HOKA competition; tariffs; Q1 FY27 op income −6% YoY; US sales flat FY26 (+0.15%) | A,B,C,D,E | 85 (28/20/23/14) | PASS ALL |
| 2 | CARG | 30.02 | 2026-10-14 | 2680 | −63 | 1.85 | 0.00 (0.70 incl. op leases) | 5 | 0.116 | 0.512 | 0.182 | 0.923 | n/a (dealer base; gap) | narrow | 10.4 | 16.05 | ~0.14 (est., continuing ops) | 0.139 | moderate | **cash < leases**; buybacks of $369M TTM drained cash; AI/search disintermediation; dealer cyclicality; CarOffer discontinued-ops losses | A,C,D,E (B fails) | 73 (18/20/21/14) | NEAR MISS |
| 3 | PRDO | 33.55 | 2026-10-14 | 2100 | 629 | 5.06 (FY25) | 0.06 debt-like only (0.10 incl. leases) | 5 | 0.353 | 0.154 | 0.142 | ~0.77 (est., proxy; no COGS tag) | gap (Title IV federal aid dependence) | narrow | 7.1 | 12.00 | 0.068 | 0.117 | weak | two qui tam False Claims Act suits (treble damages, unestimated); Title IV/regulatory; Q2 revenue only +1.8%, enrollments +0.7%; growth acquisition-aided | A,B,C*,D,E* | 72 (26/13/24/9) | PASS ALL (conditional*) |
| 4 | LRN | 82.55 | 2026-10-14 | 3420 | 412 | 5.94 | **0.256** (0.335 incl. leases) | 5 | gap | 0.174 | 0.129 | 0.378 | gap (state/school-district funding) | narrow | 13.9 (company FCF) / 7.7 (MetricDuck FCF) | 10.43 | 0.111 (est., derived) | 0.047 | moderate | D/E > 0.25; convertible notes $418.0M; General Education revenue −9.7% in Q4; Lone Star Online Academy non-renewal; CEO succession; A/R build (−$121.4M FY26) | A,C,D,E (B fails on D/E) | 70 (22/15/21/12) | NEAR MISS |
| 5 | LOPE | 160.23 | 2026-10-14 | 4200 | 170 | 2.82 | 0.00 (0.16 incl. leases) | 5 | 0.460 | 0.249 | 0.230 | n/a (no COGS tag) | **0.894** (Grand Canyon University) | narrow | 17.6 | 19.32 | 0.067 | 0.070 | moderate | 89.4% one-customer concentration; growth below 8%; GW+intangibles at 46% of equity; buybacks above FCF | A,B,C,D (E fails) | 65 (24/12/16/8)…see note | NEAR MISS |

\*PRDO caveats: the C test is met on a gross-margin proxy only, and the E test only on TTM growth (+11.7%) inflated by the USAHS acquisition (closed August 2024). The 3-yr CAGR is 6.8%.

Note on the LOPE score: 24+12+16+8 = 60. The table's "65" is a typo; **the correct score is 60**.

**Calculation basis (for re-scoring):**
- EV including leases = market cap − (cash + short-term investments) + debt + finance and operating leases.
- Owner FCF = TTM FCF − SBC. For SBC, the latest fiscal year is used where TTM was not retrieved.

| Ticker | Owner-FCF calculation |
|---|---|
| DECK | EV 11,324 − 1,602.6 + 472.3 = 10,194; owner FCF 1,120 − 44.8 = 1,075 |
| CARG | EV 2,680 − 122.1 + 185.1 = 2,743; owner FCF 315.2 − 50.4 = 264.8 |
| PRDO | EV 2,100 − 734.0 + 104.9 = 1,471; owner FCF 218.0 − 11.7 = 206.3 |
| LRN | EV 3,420 − 958 + 546 = 3,008; owner FCF on the company-defined basis 257.2 − 40.3 = 216.9. On the MetricDuck basis it is 433.2 − 40.3 = 392.9. |
| LOPE | EV 4,200 − 274.5 + 104.2 = 4,030; owner FCF 242.6 − 13.6 = 229.0 |

### Cited findings: mechanical screens (MetricDuck `screen_companies`, latest snapshot, run 2026-10-15)

**Strict gates, HEALTH sector** (cap $0.3–15B, ROIC ≥15%, GM ≥35%, CR ≥1.5, D/E ≤0.25, 0 < P/E ≤25): 6 hits.
- HRMY, SLNO, ZVRA, RIGL and PBYI are all drug developers or manufacturers, so they are **excluded (pharma)**.
- SBC (SBC Medical, Japanese aesthetic clinics; $536M at $5.23): passes C and D but **fails E** (revenue −6.92% TTM).
- [SBC EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001930313)

**Strict gates, CONS_DISC/CONS_STAPLES/COMM:** 4 hits.
- FIVE, DDS and URBN are **excluded (retail)**.
- FIZZ fails E. Revenue TTM is −1.80%; the stock trades at 17.95x P/E and 18.7x EV/FCF; the company paid a $304M special dividend on 7/30/26. [FIZZ EDGAR](https://www.sec.gov/edgar/browse/?CIK=0000069891)

**Strict gates, all sectors.** MetricDuck's sector tags are unreliable here: LULU and YETI are tagged IND, MTCH, CARG, YELP and EVER are tagged TECH, and IPAR is tagged MAT. In-cluster hits:
- LULU (fails E: TTM revenue +1.74%; comps −9% in Q2)
- YETI (fails B and E)
- IPAR (fails B: net debt −$101.2M; fails E: +2.93%)
- CARG
- FIZZ
- YELP (fails E: +1.50%)
- NUTX (fails C and E)
- EVER (fails B and C)
- SBC
- MTCH (negative equity; fails B)

Sources: [LULU EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001397187), [IPAR EDGAR](https://www.sec.gov/edgar/browse/?CIK=0000822663), [YELP EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001345016), [NUTX EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001479681).

**Relaxed screens, which find near-misses:**
- **Valuation-only fails** (P/E 25–60, all other gates met): WING (P/E 39, negative equity), IRMD (P/E 49.7, EV/FCF 43.4).
- **ROIC 8–15% with the other gates met:** SHOO (ROIC 11.3%), plus retail names OLLI, ASO and AEO (excluded), and CYH (hospital operator, negative equity).

**Education names lack a COGS tag**, so they drop out of any gross-margin screen. PRDO, LRN, LOPE, STRA and ATGE (now indexed as CVSA) were therefore checked one by one.

### Cited findings: per-company screen log (price on 2026-10-14; TTM to the latest 10-Q/10-K)

| Ticker | Mkt cap | Key values | Failed gate(s) / verdict | Source |
|---|---|---|---|---|
| DECK | $11.32B | P/E 11.65; EV/FCF 8.70; ROIC 35.6%; GM 57.8%; revenue +7.85% TTM, 3-yr CAGR 14.7%; no debt | **PASS ALL** | [10-Q 6/26](https://www.sec.gov/Archives/edgar/data/910521/000091052126000022/0000910521-26-000022-index.htm) |
| PRDO | $2.10B | P/E 12.0; EV/FCF 6.26; ROIC 15.36%; revenue +11.68%; cash and investments $734M | **PASS (conditional)** | [10-Q 6/26](https://www.sec.gov/Archives/edgar/data/1046568/000119312526337926/0001193125-26-337926-index.htm) |
| LRN | $3.42B | P/E 10.43; ROIC 17.4%; GM 37.75%; D/E 0.26; revenue +4.7% TTM, about 11% 3-yr | NEAR MISS (B: D/E) | [10-K FY26](https://www.sec.gov/Archives/edgar/data/1157408/000110465926090515/0001104659-26-090515-index.htm) |
| CARG | $2.68B | P/E 16.05; EV/FCF 8.12; ROIC 51.2%; GM 92.3%; revenue +13.9%; cash $122M below leases $185M | NEAR MISS (B: lease coverage) | [10-Q 6/26](https://www.sec.gov/Archives/edgar/data/1494259/000119312526338067/0001193125-26-338067-index.htm) |
| LOPE | $4.20B | P/E 19.3; EV/FCF 16.2; ROIC 24.9%; revenue +6.97%; GCU 89.4% of revenue | NEAR MISS (E) | [10-Q 6/26](https://www.sec.gov/Archives/edgar/data/1434588/000110465926088674/0001104659-26-088674-index.htm) |
| YETI | $2.96B | P/E 17.4; ROIC 19.85%; GM 59.2%; revenue +6.24%; debt $100.8M vs cash $59.8M (7/4/26); Q2 GM includes $42.6M IEEPA tariff refunds | NEAR MISS (B, E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001670592) |
| LULU | $10.03B | P/E 7.70; EV/FCF 6.38; ROIC 22.9%; revenue +1.74%; Q2 included $134.5M tariff refunds | FAIL (E; B lease coverage not verified) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001397187) |
| FIZZ | $3.14B | P/E 17.95; ROIC 26.4%; GM 36.2%; revenue −1.8% | FAIL (E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0000069891) |
| YELP | $1.07B | P/E 9.15; EV/FCF 3.93; ROIC 16.1%; revenue +1.5%; advertising −3% in Q2 | FAIL (E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001345016) |
| IPAR | $3.67B | P/E 21.9; ROIC 16.4%; GM 63.8%; debt $142.8M vs cash $41.6M; revenue +2.9% | FAIL (B, E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0000822663) |
| EVER | $726M | P/E 6.46; ROIC TTM 47.8% but FY21–25 median −23.6%; FCF positive in 3 of 5 years; FY25 tax benefit of $38.4M | FAIL (B, C) | [10-K FY25](https://www.sec.gov/Archives/edgar/data/1640428/000119312526066957/0001193125-26-066957-index.htm) |
| DUOL | $6.53B | P/E 15.8, inflated by a tax-benefit-boosted net income of $410.8M against a 13.7% operating margin; ROIC 14.98% (8Q median 10.1%); revenue +29.4% | FAIL (C; D on a normalized basis) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001562088) |
| NUTX | $1.35B | P/E 7.56; ROIC 53.4%; Q2 revenue −13.6%; prior-year results relied on IDR arbitration; contract-services cut of $52.3M "may not be sustainable" | FAIL (C 5-yr, E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001479681) |
| SBC | $536M | P/E 10.9; revenue −6.9% | FAIL (E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001930313) |
| IRMD | $1.15B | P/E 49.7; EV/FCF 43.4; ROIC 21.4%; GM 75.9%; no debt | FAIL (D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001325618) |
| LMAT | $1.89B | P/E 28.6; ROIC 10.4%; D/E 0.40 (converts) | FAIL (B, C, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001158895) |
| UFPT | $2.25B | GM 28.5%; net debt −$108M; P/E 31.1 | FAIL (B, C, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0000914156) |
| CRVL | $4.07B | P/E 35.65; GM about 26% | FAIL (C, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0000874866) |
| DOCS | $5.38B | P/E 33.25; ROIC 14.3%; Q1 FY27 net income −54% | FAIL (C, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001516513) |
| TMDX | $2.62B | D/E 0.92; ROIC 11.1%; EV/FCF 33.1 | FAIL (B, C, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001756262) |
| INMD (FPI) | n/a (withheld) | cash and investments $501.1M; Q2 revenue flat; US FY25 −18.8%; GAAP operating margin 13% vs 24% | FAIL (E; C not computable) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001742692) |
| ATGE→CVSA | $4.41B | P/E 18.0; ROIC 14.15%; D/E 0.46; net debt −$256.5M | FAIL (B, C) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0000730464) |
| STRA | $1.80B | ROIC 7.5%; revenue +3.5% | FAIL (C, E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001013934) |
| HIMS | $6.47B | loss-making; D/E 4.21; GM falling to 64%; compounded GLP-1 exposure | FAIL (B, C, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001773751) |
| MMSI | $5.20B | P/E 35.6; ROIC 6.5%; D/E 0.44 | FAIL (B, C, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0000856982) |
| PGNY | $2.15B | GM 24.6%; P/E 28.7; revenue +5.5% | FAIL (C, D, E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001551306) |
| HQY | $7.45B | D/E 0.47; ROIC 8.6%; P/E 32.2 | FAIL (B, C, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001428336) |
| NRC | $452M | D/E 13.75; P/E 82 | FAIL (B, C, D, E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0000070487) |
| ATRC | snapshot only | ROIC 2.0% | FAIL (C, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001323885) |
| NVCR | snapshot only | ROIC −20% | FAIL (C, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001645113) |
| OMCL | snapshot only | ROIC 2.6% | FAIL (C, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0000926326) |
| NEOG | snapshot only | ROIC −0.2%; revenue −0.3% | FAIL (C, D, E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0000711377) |
| CNMD | snapshot only | ROIC 4.0%; revenue +3.4% | FAIL (C, E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0000816956) |
| ICUI | snapshot only | ROIC 2.6%; revenue −9% | FAIL (C, E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0000883984) |
| BLFS | snapshot only | ROIC 1.0% | FAIL (C, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0000834365) |
| ITGR | snapshot only | GM 25.7%; ROIC 5.5% | FAIL (C, E; B debt) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001114483) |
| MEDP | $17.21B | — | FAIL (A, size) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001668397) |
| IDXX | $41.73B | — | FAIL (A, size) | MetricDuck `get_stock_price` |
| PODD | $9.29B | ROIC 16.1%; GM 71.1%; revenue +29.4% | Not completed: valuation and debt not retrieved (snapshot only) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001145197) |
| TXRH | $10.93B | ROIC 16.6%; revenue +9.9% | Not completed (snapshot only). Restaurant leases and gross margin under 35% are likely fails, **unverified** | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001289460) |
| CPRX | — | — | EXCLUDED (pharma) | — |
| CROX | $5.65B | debt $1.31B; D/E 0.94; revenue −2% | FAIL (B, E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001334036) |
| SHOO | $3.27B | ROIC 11.3%; revenue +18% (Kurt Geiger acquisition) | FAIL (C) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0000913241) |
| CELH | $6.88B | P/E 116; ROIC 7.4%; D/E 0.56 | FAIL (B, C, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001341766) |
| BOOT | $3.42B | ROIC 12.4%; EV/FCF 28.1; store leases (retail) | FAIL (C, D; retail) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001610250) |
| ARHS | snapshot only | ROIC 7.6%; revenue +5.4% | FAIL (C, E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001875444) |
| WING | about $4.5B | P/E 39; negative equity (securitized debt) | FAIL (B, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001636222) |
| CAVA | snapshot only | ROIC 4.8%; restaurant GM 24.6% | FAIL (C, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001639438) |
| SHAK | snapshot only | ROIC 2.8%; TTM FCF −$11.7M | FAIL (B, C, D) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001620533) |
| TRIP | snapshot only | ROIC 1.5%; revenue −1.6% | FAIL (C, D, E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001526520) |
| CARS | snapshot only | ROIC 5.75%; revenue +1.1% | FAIL (C, E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001683606) |
| ZD | snapshot only | ROIC 3.4%; revenue −0.7% | FAIL (C, E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001084048) |
| IRDM | snapshot only | ROIC 6.8%; revenue +3.3% | FAIL (C, E; B debt) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001418819) |
| ANGI | snapshot only | ROIC −15.8%; revenue −8.8% | FAIL (C, D, E) | [EDGAR](https://www.sec.gov/edgar/browse/?CIK=0001705110) |

### Inferences
- **The mechanical screen understates candidates in this cluster.** Two problems compound:
  - MetricDuck's sector tags put consumer brands and internet names in IND, TECH and MAT.
  - Education and services firms have no COGS tag, so a gross-margin filter silently drops them.
- **Every cross-sector "all-gate" hit in HEALTH except SBC is a drug company.** For an ethical, non-pharma mandate, the healthcare sub-cluster produces **no clean passer**. The nearest are IRMD (too expensive) and LMAT (leveraged by converts, ROIC too low).
- **The 2026 "tariff refund" boost inflates TTM gross margin** at YETI (+$42.6M), LULU (+$134.5M) and BOOT. Any screen pass driven by Q2 2026 margins at importers should be normalized.

### Gaps
- PODD and TXRH were not fully screened (snapshot only). Their gate B and gate D verdicts are unverified.
- LULU's lease liabilities were not retrieved. The gate B lease test for LULU is unverified, though it already fails E.
- **Auditor-change check (8-K Item 4.01, last 2 years) was not performed for any finalist.** No tool signal exists; it should be done in Phase 3b.

---

## Forensic check of the top 3–6 (lease notes, contingencies, controls, auditor)

### Takeaway
**DECK has the cleanest balance sheet in the cluster:**
- $1,602.6M cash
- zero borrowings, with revolvers undrawn and covenants in compliance
- $472.3M of operating leases
- goodwill plus intangibles at 1.3% of equity
- no material weakness
- ordinary-course litigation only

**PRDO** has real net cash (about $629M after a $57.2M failed sale-leaseback liability and $47.7M of leases). Its risk sits **off** the balance sheet: two qui tam False Claims Act suits and Title IV dependence.

**The other three fail one gate each on inspection:**
- LRN's $418.0M convertible debt plus $116.9M of finance leases breach D/E.
- CARG's lease liabilities exceed its cash.
- LOPE is 89% dependent on one customer.

### Cited findings
**DECK (FY ends March)**

Balance sheet:
- Cash was $1,602,589K at 6/30/26 ($1,907,249K at 3/31/26).
- "no borrowings or repayments" under the primary and China revolving facilities; "in compliance with all financial covenants." [DECK 10-Q Q1 FY27, MD&A Liquidity](https://www.sec.gov/Archives/edgar/data/910521/000091052126000022/0000910521-26-000022-index.htm)
- Operating lease liabilities were $73,358K current plus $398,976K non-current, totalling **$472.3M** at 6/30/26, up from $375.2M at 3/31/26. The increase is $120.1M of new ROU assets in Q1. [DECK XBRL, 10-Q](https://www.sec.gov/Archives/edgar/data/910521/000091052126000022/deck-20260630.htm#f-78)
- Current assets were $2,922.0M against current liabilities of $1,063.6M, a current ratio of 2.75.
- Goodwill was $13.99M and intangibles $15.63M, against equity of $2,301.7M. [DECK 10-Q balance sheet](https://www.sec.gov/Archives/edgar/data/910521/000091052126000022/0000910521-26-000022-index.htm)

Cash flow and returns:
- FCF FY22–FY26: $121.3M / $456.4M / $943.8M / $958.4M / $1,097.3M (5 of 5 positive).
- SBC FY26 was $44.8M. Buybacks FY26 were $1,075.1M.
- Revenue grew from $3,627.3M in FY23 to $5,472.3M in FY26. [DECK 10-K FY26](https://www.sec.gov/Archives/edgar/data/910521/000162828026037664/0001628280-26-037664-index.htm)
- ROIC by fiscal year: FY21 25.3%, FY22 27.4%, FY23 28.0%, FY24 34.0%, FY25 36.8%, FY26 35.9%. [MetricDuck metric history; 10-K FY26](https://www.sec.gov/Archives/edgar/data/910521/000162828026037664/0001628280-26-037664-index.htm)

Controls, concentration, litigation:
- Material weakness: No. The 10 largest customers were 23.7% of FY25 revenue. [DECK filing index, 10-Q](https://www.sec.gov/Archives/edgar/data/910521/000091052126000022/0000910521-26-000022-index.htm)
- Legal proceedings cover only IP enforcement and ordinary-course claims, including product liability. Management says these are not expected to be material. [DECK 10-Q Item 1](https://www.sec.gov/Archives/edgar/data/910521/000091052126000022/0000910521-26-000022-index.htm)

Working capital:
- Inventory was $807.6M at 6/30/26, against $849.4M at 6/30/25 (−4.9% YoY) while Q1 revenue rose 5.7%.
- Receivables were $378.3M against $376.5M a year earlier. [DECK quarterly balance sheets](https://www.sec.gov/Archives/edgar/data/910521/000091052126000022/0000910521-26-000022-index.htm)
- The quarter-on-quarter jump from $487.0M is seasonal UGG build.

**PRDO**

Cash, debt and leases:
- Cash plus short-term investments were $734.0M. Available-for-sale debt securities were $571.1M at 6/30/26.
- Operating lease liabilities were $8.5M current plus $39.2M non-current.
- The failed sale-leaseback financing liability was **$57.2M**, with $151.5M of undiscounted future payments. [PRDO 10-Q Q2 2026 XBRL](https://www.sec.gov/Archives/edgar/data/1046568/000119312526337926/0001193125-26-337926-index.htm)

Balance sheet and cash flow (FY25):
- Goodwill $265.7M plus intangibles $77.9M, against equity of $972.4M.
- Current ratio 5.06.
- FCF FY21–FY25: $180.7M / $135.6M / $105.6M / $157.0M / $216.7M.
- SBC FY25: $11.7M. Buybacks FY25: $120.8M.
- Revenue: FY22 $695.2M, FY24 $681.3M, FY25 $846.1M. [PRDO 10-K FY25](https://www.sec.gov/Archives/edgar/data/1046568/000119312526059331/0001193125-26-059331-index.htm)
- ROIC FY21–FY25: 17.6% / 12.9% / 14.2% / 13.7% / 14.2%. [MetricDuck metric history](https://www.sec.gov/Archives/edgar/data/1046568/000119312526059331/0001193125-26-059331-index.htm)

Contingencies:
- **U.S. ex rel. Fiorisce LLC v. Perdoceo & CTU.** False Claims Act claims over credit-hour compliance tied to the learning management system. DOJ declined to intervene.
- **U.S. ex rel. Peters v. Perdoceo, CTU & CEC Employee Group.** False Claims Act claims over incentive compensation and misrepresentation under Title IV. DOJ declined to intervene; the motion to dismiss was fully briefed by 6/15/26.
- Both suits seek treble damages. The company "cannot reasonably estimate a range of potential loss."
- The legal accrual is only $2.6M. [PRDO 10-Q Q2 2026, Note 8](https://www.sec.gov/Archives/edgar/data/1046568/000119312526337926/0001193125-26-337926-index.htm)

Controls and recent trading:
- Material weakness: No (10-Q Q1 2026). [PRDO filing index](https://www.sec.gov/Archives/edgar/data/1046568/000119312526211837/0001193125-26-211837-index.htm)
- Q2 2026 revenue was $213.35M (+1.8%); total enrollments 46.83K (+0.7%); segment revenue CTU +0.9%, AIUS −1.8%, USAHS +10.2%. [PRDO filing index (earnings release Q2 2026)](https://www.sec.gov/Archives/edgar/data/1046568/000119312526211837/0001193125-26-211837-index.htm)

**LRN (FY ends June)**
- At 6/30/26, long-term debt was $417,995K, finance lease liability (Banc of America Leasing) $116,932K, and operating leases $11,053K.
- Current assets were $1,716.1M against current liabilities of $288.9M. [LRN 10-K FY26 XBRL](https://www.sec.gov/Archives/edgar/data/1157408/000110465926090515/0001104659-26-090515-index.htm)
- FCF on MetricDuck's basis (PP&E capex only), FY22–FY26: $197.1M / $198.8M / $276.5M / $431.0M / $433.2M.
- The change in receivables was −$121.4M in FY26 and −$102.2M in FY25. [LRN 10-K FY26](https://www.sec.gov/Archives/edgar/data/1157408/000110465926090515/0001104659-26-090515-index.htm)
- The company's own FY26 FCF figure is **$257.2M**, after $78.8M of capex including capitalized software and curriculum. [LRN filing index / Q4 FY26 release](https://www.sec.gov/Archives/edgar/data/1157408/000110465926090515/0001104659-26-090515-index.htm)
- Material weakness: No. Accounting aggressiveness is rated neutral (LLM). [LRN filing index](https://www.sec.gov/Archives/edgar/data/1157408/000110465926090515/0001104659-26-090515-index.htm)
- ROIC FY22–FY26: 9.8% / 9.4% / 12.9% / 15.6% / 17.5%. [MetricDuck metric history](https://www.sec.gov/Archives/edgar/data/1157408/000110465926090515/0001104659-26-090515-index.htm)

**CARG**
- At 6/30/26, cash was $122.1M and operating lease liabilities were $9.8M current plus $175.3M non-current. [CARG 10-Q Q2 2026 XBRL](https://www.sec.gov/Archives/edgar/data/1494259/000119312526338067/0001193125-26-338067-index.htm)
- Debt was $0. Goodwill was $27.9M and intangibles $2.7M, against equity of $264.4M. Current ratio 1.85. [CARG 10-Q balance sheet](https://www.sec.gov/Archives/edgar/data/1494259/000119312526338067/0001193125-26-338067-index.htm)
- FCF FY21–FY25: $90.6M / $250.2M / $100.0M / $180.3M / $288.9M.
- Discontinued-operations (CarOffer) losses: −$55.5M in FY23, −$107.8M in FY24, −$40.8M in FY25. [CARG 10-K FY25](https://www.sec.gov/Archives/edgar/data/1494259/000119312526059435/0001193125-26-059435-index.htm)
- ROIC FY21–FY25: 19.5% / 10.3% / 10.8% / 18.2% / 35.6%.
- Material weakness: No.

**LOPE**
- At 6/30/26, lease liabilities were $104.2M; goodwill $160.8M; intangibles $147.3M; current assets $331.5M against current liabilities of $117.6M.
- **Grand Canyon University was 89.4% of revenue** in 1H26. [LOPE 10-Q Q2 2026 XBRL](https://www.sec.gov/Archives/edgar/data/1434588/000110465926088674/0001104659-26-088674-index.htm)
- FCF FY21–FY25: $284.2M / $185.6M / $199.1M / $252.7M / $238.6M. Revenue FY22 $911.3M against FY25 $1,106.1M. [LOPE 10-K FY25](https://www.sec.gov/Archives/edgar/data/1434588/000110465926017047/0001104659-26-017047-index.htm)

### Inferences
- **DECK** is "bulletproof" in the full sense: no debt, more than 3x lease cover, and negligible goodwill. Its balance-sheet risk is limited to inventory and fashion obsolescence, not liabilities.
- **PRDO** has strong on-balance-sheet net cash.
  - Its tail risk is legal and regulatory. False Claims Act treble damages on Title IV funds are open-ended in principle.
  - Net cash of about $629M is a meaningful cushion, roughly 30% of market cap.
- **LRN's FCF quality is lower than MetricDuck's FCF implies.** Capitalized software and curriculum (about $78M) are recurring. Receivables are also growing faster than revenue. EV/owner-FCF is about 14x, not about 8x.
- **CARG** would pass B if it slowed buybacks for one or two quarters. The breach comes from the company's capital-allocation choice, not from solvency, but the protocol is strict.

### Gaps
- Auditor identity and any change within 2 years (8-K Item 4.01) were not verified for any finalist.
- PRDO's Title IV share of revenue and its 90/10 percentage were not retrieved.
- LRN's goodwill and intangibles, and its largest-customer (state or district) share, were not retrieved.
- The LRN convertible notes' maturity date was not retrieved. It is commonly cited as 2027, which is **unverified**.
- DECK's purchase obligations (Note 6/8) were not quantified. Management says there were "no material changes outside the ordinary course."

---

## Growth driver and thesis-killer for each finalist

### Takeaway
- **DECK** has the strongest runway: HOKA (+15.9% in FY26) and international growth (+26.8%). That runway has to offset a flat US business and the UGG fashion cycle.
- **PRDO's growth is mostly inorganic**, with only USAHS growing.
- **LRN's driver is Career Learning (+19%),** while General Education shrinks.
- **CARG's driver is AI dealer products and international (+27.7%).**
- **LOPE's driver is partner enrollment growth (+7.6%),** but it has a single-customer structure.

### Cited findings
- **DECK:**
  - FY26 brand revenue: UGG $2.74B (+8.19%), HOKA $2.59B (+15.86%), Other −33.9%. Domestic $3.19B (+0.15%), non-US $2.28B (+26.79%).
  - Q1 FY27 revenue was $1.020B (+5.7%); operating income was $155.3M, down from $165.3M.
  - FY27 EPS guidance was raised to $7.35–7.50. [DECK overview / Q1 FY27 earnings release](https://www.sec.gov/edgar/browse/?CIK=0000910521)
- **PRDO:** USAHS revenue +10.2% versus CTU +0.9% and AIUS −1.8% in Q2 2026. CTU operating income fell 5.1%, attributed to legal fees. [PRDO earnings release Q2 2026 via filing index](https://www.sec.gov/Archives/edgar/data/1046568/000119312526211837/0001193125-26-211837-index.htm); [PRDO overview](https://www.sec.gov/edgar/browse/?CIK=0001046568)
- **LRN:**
  - FY26 Career Learning revenue was $1.04B (+19%) on 109,700 enrollments (+14%).
  - General Education revenue was $1.42B (−2%); Q4 General Education was −9.7%.
  - On the call, management guided FY27 revenue per enrollment flat to slightly up. Analysts asked about the Lone Star Online Academy non-renewal and CEO succession. [LRN Q4 FY26 transcript (issuer-published)](https://viewer.metricduck.com/?doc=/filings/0001157408/0001171843-26-005202/transcript.html); [10-K](https://www.sec.gov/Archives/edgar/data/1157408/000110465926090515/0001104659-26-090515-index.htm)
- **CARG:**
  - Q2 2026 revenue was $251.0M (+13.1%): US $226.3M (+11.7%), international $24.7M (+27.7%).
  - Paying dealers rose 5% and QARSD 7%.
  - Q3 guidance is revenue of $254–259M. [CARG filing index / Q2 release](https://www.sec.gov/Archives/edgar/data/1494259/000119312526338067/0001193125-26-338067-index.htm)
- **LOPE:** Q2 service revenue was $264.0M (+6.7%) on partner enrollments +7.6%. Revenue per student declined. [LOPE overview](https://www.sec.gov/edgar/browse/?CIK=0001434588)

### Inferences
**Thesis-killers (estimates of mechanism, not probabilities):**

| Name | Thesis-killer | What would confirm it |
|---|---|---|
| DECK | HOKA growth falls below about 10% while UGG cycles down, giving negative operating leverage | Q1 FY27 operating income was already −6% |
| PRDO | An adverse False Claims Act judgment or settlement, or a federal rule change (gainful employment, 90/10, borrower defense) cutting Title IV eligibility | Enrollments are flat now |
| LRN | State funding or charter-renewal losses (the Lone Star type) spreading, combined with General Education decline outpacing Career Learning | — |
| CARG | AI agents or search engines disintermediating listings traffic; dealer-margin compression cutting subscriptions | — |
| LOPE | Any regulatory or financial event at Grand Canyon University. One partner is 89% of revenue, so this is binary. | — |

- **Ethical screen:** none of the five is in an excluded category.
- **Concentration:** LOPE (GCU 89.4%) breaches the >30% one-customer flag.
- **GLP-1 exposure:** none of the five. HIMS (failed) has compounded-GLP-1 exposure.
- **CMS reimbursement risk:** not applicable to these five. It is relevant to NUTX, which failed (IDR/No Surprises Act dependence).

### Gaps
- No analyst-consensus or long-range market-size data were retrieved; MetricDuck has no estimates. Driver strength is a qualitative judgement from filed segment growth.

---

## Distortion check (net income vs OCF, one-offs, tax, working capital, SBC, share count)

### Takeaway
- **DECK and PRDO show clean earnings conversion:** OCF is at or above net income in all 3 recent years, SBC is small, and share counts are falling.
- **LRN's receivables build and capitalized software** reduce its cash quality.
- **CARG's FY25 GAAP net income is depressed by discontinued operations.**
- **DUOL, EVER and TMDX** (all failed) have TTM net income inflated by tax valuation-allowance releases.

### Cited findings
**DECK:**
- Net income FY24–FY26: $759.6M / $966.1M / $1,024.1M. OCF: $1,033.2M / $1,044.5M / $1,182.0M.
- SBC was $44.8M, about 4% of FCF.
- Diluted shares fell from 160.1M (FY23) to 145.8M (FY26), and the period-end count was 136.7M at 6/30/26 (−7.96% YoY).
- Q2-type tariff refunds were **not** cited for DECK. [DECK 10-K FY26](https://www.sec.gov/Archives/edgar/data/910521/000162828026037664/0001628280-26-037664-index.htm)

**PRDO:**
- Net income FY23–FY25: $147.7M / $147.6M / $159.9M. OCF: $112.0M / $161.6M / $225.2M.
- SBC $11.7M. Diluted shares fell from 67.8M to 66.2M, with a period-end count of 62.5M.
- D&A rose to $41.6M in FY25 from $14.6M in FY24, driven by acquisition amortization (USAHS). [PRDO 10-K FY25](https://www.sec.gov/Archives/edgar/data/1046568/000119312526059331/0001193125-26-059331-index.htm)

**LRN:**
- OCF FY26 was $433.8M against net income of $338.2M.
- Receivables rose $121.4M in FY26 on revenue growth of +4.7%.
- Deferred tax added +$40.0M to OCF.
- SBC rose to $40.3M. [LRN 10-K FY26](https://www.sec.gov/Archives/edgar/data/1157408/000110465926090515/0001104659-26-090515-index.htm)

**CARG:**
- FY25 continuing-operations net income was $196.7M against $155.9M total; OCF was $295.3M.
- Deferred tax added +$27.7M.
- SBC $50.4M; diluted shares fell from 114.2M (FY23) to 100.4M (FY25). [CARG 10-K FY25](https://www.sec.gov/Archives/edgar/data/1494259/000119312526059435/0001193125-26-059435-index.htm)

**LOPE:**
- Net income FY23–FY25: $205.0M / $226.2M / $216.2M. OCF: $243.7M / $290.0M / $273.5M.
- SBC $13.6M; diluted shares fell from 30.1M to 28.0M. [LOPE 10-K FY25](https://www.sec.gov/Archives/edgar/data/1434588/000110465926017047/0001104659-26-017047-index.htm)

**Failed names with distorted earnings:**
- **EVER:** FY25 deferred tax of −$38.4M boosted net income to $99.3M against operating income of $58.3M. [EVER 10-K FY25](https://www.sec.gov/Archives/edgar/data/1640428/000119312526066957/0001193125-26-066957-index.htm)
- **DUOL:** TTM net income of $410.8M against an operating margin of 13.7% on $1.15B revenue. [DUOL overview](https://www.sec.gov/edgar/browse/?CIK=0001562088)
- **TMDX:** net income of $151.7M against a 12.2% operating margin on $668.5M revenue. [TMDX overview](https://www.sec.gov/edgar/browse/?CIK=0001756262)

### Inferences
- DUOL's and TMDX's tax-benefit attribution is inferred from the gap between net income and operating income. It was **not** confirmed in the tax footnote; it is confirmed for EVER only.
- On a normalized tax basis, DUOL's P/E would be well above 25. The precise multiple is not computed here.

### Gaps
- TTM SBC was not retrieved; the latest fiscal-year SBC is used in owner-FCF.
- PRDO's one-off items (for example tax-reserve releases of 1.1–1.2% of the effective tax rate in 1H26) were not fully quantified.
