# Bulletproof balance sheet screen: US software, internet, IT services, data and fintech platforms (USD 300M to 15B), as of Oct 15, 2026

**Data and conventions**
- **Source.** MetricDuck MCP: SEC XBRL, filing text, and end-of-day prices from its market-data feed.
- **Prices.** The latest available close is **2026-10-14**, used for "as of Oct 15, 2026". Market cap, P/E and EV come from get_company_overview at that close. Screener-only values (marked "scr") use a stale snapshot market cap and are indicative only.
- **Owner FCF.** Owner FCF = TTM FCF − TTM SBC. TTM SBC = FY2025 SBC + H1-2026 − H1-2025, computed from XBRL.
- **EV.** "EV (lease-adj)" adds operating lease liabilities to MetricDuck's EV.
- **ROIC.** 5-yr median ROIC is the median of FY2021 to FY2025 values from MetricDuck.
- **Labels.** Every estimate is marked "est." and every single-source item is marked "single-source".

## Which names pass all five gates? Near-misses and why?

### Takeaway
**No company in this cluster passes all five gates (A to E) under the strict protocol.** Gate B (net cash including leases and converts, plus 4 of 5 years of positive FCF) and the Gate C 5-year median ROIC ≥ 12% did most of the eliminating. Most cheap, high-ROIC names only became profitable in 2024–25, so their 5-year ROIC medians are negative.

The closest miss is **CarGurus (CARG)**. It passes A, C, D and E, but fails one leg of B: cash of $122.1M is below its $185.1M operating lease liabilities, after $369M of buybacks in the TTM. The next tier of near misses fails on a single gate:
- **EverQuote (EVER):** fails C (5-yr median ROIC) and the B FCF test.
- **Pegasystems (PEGA):** fails C (5-yr median ROIC), and the E growth test is unverified.
- **Qualys (QLYS):** fails D (P/E 32.7x).
- **Jack Henry (JKHY):** fails B (net debt of $28M) and E (+7.1% growth).

### Cited Findings: names that cleared the quantitative pre-screen (ROIC ≥ ~15%, P/E 0 to 25, GM ≥ 35%) and were checked in depth

**CARG, CarGurus (closest miss, fails B on leases only)**
- Price and valuation:
  - Price $30.02 (2026-10-14), market cap $2.68B, EV $2.56B, P/E 16.05x, EV/FCF 8.12x — [MetricDuck overview / EDGAR CIK 1494259](https://www.sec.gov/edgar/browse/?CIK=0001494259)
  - 5-yr medians: P/E 18.92x and EV/FCF 12.44x, so the stock trades below its own history — same source.
- Profitability and cash flow:
  - TTM revenue $967.3M (+13.93% YoY). Gross margin 92.32%, ROIC TTM 51.23%, net income $175.9M, OCF $318.7M, FCF $315.2M — same source.
  - Annual ROIC FY2021–FY2025: 19.54%, 10.30%, 10.83%, 18.24%, 35.55%, so the **5-yr median is 18.24%** — [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1494259/000119312526059435/0001193125-26-059435-index.htm)
  - FCF FY2021–FY2025: $90.6M, $250.2M, $100.0M, $180.3M, $288.9M (**5 of 5 positive**). SBC: $53.5M, $54.8M, $63.7M, $62.3M, $50.4M — [FY2025 10-K cash flow](https://www.sec.gov/Archives/edgar/data/1494259/000119312526059435/0001193125-26-059435-index.htm)
- Balance sheet at 2026-06-30:
  - Cash $122.1M, no debt, current assets $202.6M against current liabilities $109.5M (**current ratio 1.85**), goodwill $27.9M, intangibles $2.7M, equity $264.4M — [Q2-26 10-Q](https://www.sec.gov/Archives/edgar/data/1494259/000119312526338067/0001193125-26-338067-index.htm)
  - Cash fell from $190.5M at FY2025 — same source.
  - Operating lease liabilities: $9.846M current and $175.296M non-current (**$185.1M total**) — [Q2-26 10-Q XBRL](https://www.sec.gov/Archives/edgar/data/1494259/000119312526338067/carg-20260630.htm#F_84ffcadd-d4f2-4d25-b8d2-a63ca5e837cf)
- SBC: H1-26 $26.63M vs H1-25 $25.93M, so TTM SBC ≈ $51.1M — [Q2-26 10-Q XBRL](https://www.sec.gov/Archives/edgar/data/1494259/000119312526338067/carg-20260630.htm#F_5869a65c-5149-4b1a-bf24-e1d2abedfb91)
- Capital return: TTM buybacks $369.5M and share count −9.72% YoY — [MetricDuck overview](https://www.metricduck.com/company/carg/factsheet)
- Concerns flagged in Q2-26 filings: impairments of $20.2M in H1-26, and H1 GAAP net income from continuing operations down 11% — same source.
- Controls and debt: no material weakness found, and the debt footnote shows total debt $0 with covenants compliant — [MetricDuck filing index, Q2-26 10-Q](https://www.sec.gov/Archives/edgar/data/1494259/000119312526338067/0001193125-26-338067-index.htm)

**EVER, EverQuote (fails B on FCF years and C on the 5-yr median)**
- Price $20.61, market cap $726.3M, EV $534.0M, P/E 6.46x, EV/FCF 5.61x. TTM revenue $755.2M (+22.75%), GM 97.65%, ROIC TTM 47.77%, FCF $95.1M, cash $192.3M, no debt — [MetricDuck overview / EDGAR CIK 1640428](https://www.sec.gov/edgar/browse/?CIK=0001640428)
- FCF FY2021–FY2025: $4.3M, −$20.1M, −$6.7M, $62.5M, $90.3M (**3 of 5 positive, fails**). SBC: $30.0M, $29.0M, $24.1M, $20.6M, $24.3M — [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1640428/000119312526066957/0001193125-26-066957-index.htm)
- FY2025 deferred tax was a $38.4M benefit (likely a valuation-allowance release; inferred, not read in the note) — same source.
- ROIC FY2021–FY2025: −23.6%, −25.7%, −55.8%, 27.8%, 39.1%, so the **5-yr median is −23.6%** — same source.
- Q2-26 balance sheet: current assets $277.7M against current liabilities $83.4M (**ratio 3.33**). Operating leases total $1.9M — [Q2-26 10-Q XBRL](https://www.sec.gov/Archives/edgar/data/1640428/000119312526332775/0001193125-26-332775-index.htm)
- **Customer A was 35% of H1-26 revenue and 39% of H1-25** (exceeds the 30% concentration flag) — [Q2-26 10-Q XBRL](https://www.sec.gov/Archives/edgar/data/1640428/000119312526332775/ever-20260630.htm#F_fbb90612-bff4-4413-bf3c-01fa006eb72d)
- SBC: H1-26 $10.8M vs H1-25 $12.0M — same source.

**PEGA, Pegasystems (fails C on the 5-yr median; E unverified; major litigation)**
- Price $33.83, market cap $5.56B, EV $5.20B, P/E 17.62x, EV/FCF 10.55x. TTM revenue $1.74B (+3.6% YoY), GM 75.57%, ROIC TTM 32.17%, FCF $492.5M, cash $361.9M. MetricDuck tagged no borrowings — [MetricDuck overview / EDGAR CIK 1013857](https://www.sec.gov/edgar/browse/?CIK=0001013857)
- 5-yr medians: P/E 18.14x and EV/FCF 21.27x — same source.
- ROIC FY2021–FY2025: −5.04%, −15.80%, 7.29%, 7.26%, 28.50%, so the **5-yr median is 7.26% (fails)** — [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1013857/000101385726000017/0001013857-26-000017-index.htm)
- FCF FY2021–FY2025: $28.7M, −$13.0M, $201.0M, $338.2M, $490.7M (**4 of 5**). SBC: $115.9M, $122.2M, $143.4M, $142.7M, $155.2M. FY2025 deferred tax was a −$170.8M benefit (likely a valuation-allowance release; inferred) — same source.
- Q2-26: current assets $761.7M against current liabilities $719.3M (**ratio 1.06**; subscription deferred revenue, net cash). Current operating leases $15.0M. SBC H1-26 $82.0M vs H1-25 $78.2M — [Q2-26 10-Q](https://www.sec.gov/Archives/edgar/data/1013857/000101385726000050/0001013857-26-000050-index.htm)
- No material weakness flagged — same source.
- **Appian v. Pegasystems:**
  - A 2022 jury awarded $2,036,860,045, and judgment was entered at $2,060,479,287 with 6% post-judgment interest.
  - The Virginia Court of Appeals reversed it and ordered a new trial. The Supreme Court of Virginia unanimously affirmed that on Jan 8, 2026.
  - **The retrial is set to begin Jan 11, 2027.** The $25M letter of credit was released on Jun 29, 2026. Pega says it cannot estimate possible damages.
  - Pega also accrued $9.75M for a derivative-suit settlement.
  - Source: [Q2-26 10-Q legal proceedings](https://www.sec.gov/cgi-bin/viewer?action=view&cik=0001013857&accession_number=000101385726000050&xbrl_type=v)

**NRDS, NerdWallet (fails C on the 5-yr median)**
- Price $9.55, market cap $610.0M, EV $548.0M, P/E 10.34x, EV/FCF 3.35x. TTM revenue $860.0M (+11.51%), GM 93.5%, ROIC 17.07%, FCF $163.4M. Cash $62.0M, no borrowings tagged. SMB revenue fell 11% in Q2-26 on organic-search pressure — [MetricDuck overview / EDGAR CIK 1625278](https://www.sec.gov/edgar/browse/?CIK=0001625278)
- ROIC FY2021–FY2025: −16.8%, −3.2%, 0.5%, 3.2%, 12.4%, so the **5-yr median is 0.5%** — [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1625278/000162527826000014/0001625278-26-000014-index.htm)

**OSPN, OneSpan (fails C and E)**
- Price $17.59, market cap $647.0M, P/E 9.73x, EV/FCF 15.23x. TTM revenue $246.4M (**+2.39%**), GM 73.58%, ROIC 21.25%. Cash $43.3M against debt of $5.0M — [MetricDuck overview / EDGAR CIK 1044777](https://www.sec.gov/edgar/browse/?CIK=0001044777)
- ROIC FY2021–FY2025: −11.9%, −15.0%, −17.0%, 29.5%, 25.0%, so the **5-yr median is −11.9%** — [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1044777/000104477726000008/0001044777-26-000008-index.htm)

**QLYS, Qualys (fails D)**
- Price $189.63, market cap $6.57B, EV $6.14B, **P/E 32.70x**, EV/FCF 19.57x (before SBC). 5-yr median P/E is 38.42x.
- TTM revenue $703.0M (+10.35%), GM 83.33%, ROIC 34.73%, cash $426.3M. MetricDuck tagged no borrowings.
- Source: [MetricDuck overview / EDGAR CIK 1107843](https://www.sec.gov/edgar/browse/?CIK=0001107843)

**JKHY, Jack Henry (fails B and E)**
- Price $155.26, market cap $10.89B, P/E 22.19x, EV/FCF 15.71x.
- TTM revenue $2.54B (**+7.12%**), GM 43.65%, ROIC 22.35%.
- **Debt $40.0M exceeds cash of $12.1M.**
- Source: [MetricDuck overview / EDGAR CIK 779152](https://www.sec.gov/edgar/browse/?CIK=0000779152)

### Full screen log (every name evaluated; gate failed). Prices are as of 2026-10-14; sources are each company's [MetricDuck/EDGAR] overview.

| Ticker | Mkt cap | Key values | Gates failed | Verdict |
|---|---|---|---|---|
| CARG | $2.68B | ROIC 51%/5y med 18%; P/E 16.1; GM 92%; +13.9% | B (cash $122M < leases $185M) | NEAR MISS |
| EVER | $726M | ROIC 48%/med −24%; P/E 6.5; +22.8% | B (FCF 3/5), C (median); 35% customer | NEAR MISS |
| PEGA | $5.56B | ROIC 32%/med 7%; P/E 17.6; +3.6% TTM | C (median); E unverified; Appian retrial | NEAR MISS |
| QLYS | $6.57B | ROIC 35%; P/E 32.7; EV/FCF 19.6 pre-SBC | D | NEAR MISS |
| JKHY | $10.89B | ROIC 22%; P/E 22.2; +7.1%; GM 44% | B (net debt), E | NEAR MISS |
| NRDS | $610M | ROIC 17%/med 0.5%; P/E 10.3; +11.5% | C (median) | NEAR MISS |
| OSPN | $647M | ROIC 21%/med −12%; P/E 9.7; +2.4% | C, E | FAIL |
| PCTY | $8.48B | ROIC 22%; **P/E 31.9**; EV/FCF 16.7; +11.0% | D | FAIL |
| PAYC | $10.59B | **Debt $900M vs cash $198M**; D/E 1.57; P/E 25.5 | B, D (marginal) | FAIL |
| DOCS | $5.38B | ROIC 14.3%; P/E 33.3 | C, D | FAIL |
| DUOL | $6.53B | ROIC 14.98%; P/E 15.8 (NI includes a tax-benefit distortion; inferred) | C | FAIL |
| CART | $11.51B | ROIC 16%; P/E 26.0; no 5-yr history | C (median unproven), D | FAIL |
| RELY | $4.97B | ROIC 23%; P/E 16.2, but Q2-26 NI includes a **$140.6M valuation-allowance release**; 8Q ROIC median 5.7% | C, D (ex-release) | FAIL |
| UPWK | $1.05B | **Converts/debt $721M > cash $614M**; ROIC 7.9%; +1.9% | B, C, E | FAIL |
| YELP | $1.07B | ROIC 16%; P/E 9.2; **+1.5%** (cash mis-tagged as $0 in XBRL) | E | FAIL |
| XZO | $1.43B | ROIC 41%; P/E 15.8; recent IPO, no 5-yr history; HCI-related customer concentration (unquantified) | B/C unverifiable | FAIL (insufficient history) |
| IDCC | $8.41B | Debt $389M (converts), D/E 0.32; P/E 27.8; revenue −11.7% | B, D, E | FAIL |
| ADEA | $2.38B | Net debt $249M; D/E 0.81 | B | FAIL |
| YOU | n/a (MetricDuck could not resolve share count) | ROIC 94%; no GM; equity $206M | D unverifiable | FAIL (data) |
| ESTC | $9.68B | ROIC −1.6%; D/E 0.44 (converts) | B, C | FAIL |
| PATH | $6.80B | ROIC 9.9% | C | FAIL |
| MANH | scr ~$8.1B | ROIC 78%; P/E 38.6 (scr) | D | FAIL |
| DBX | — | Negative equity; revenue −0.05% | E (B by protocol) | FAIL |
| BOX | — | Negative equity; converts outstanding (not quantified here) | B (needs net-cash test) | FAIL |
| NTNX | ~$19B (est. from price × shares) | ROIC 21%; converts | A (size, est.) | FAIL |
| HUBS | $9.06B scr | ROIC 5.7%; P/E 61.7 | C, D | FAIL |
| TWLO | ~$41B est. | ROIC 4%; GM 48.5% | A, C | FAIL |
| PRGS | — | ROIC 8.0%; converts and term debt | B, C | FAIL |
| CVLT | — | ROIC 5.6% | C | FAIL |
| TENB | — | ROIC 2.5% | C | FAIL |
| VRNS | — | ROIC −16% | C | FAIL |
| ALRM | — | ROIC 8.8%; converts | B, C | FAIL |
| BL | — | ROIC 1.6% | C | FAIL |
| CWAN | — | ROIC −0.2%; stale price feed | C | FAIL |
| ZETA | — | ROIC 1.35%; GM 59.5% | C | FAIL |
| G | — | ROIC 15.2%; GM 36%; +6.5% | E (B unverified) | FAIL |
| TTEC | — | ROIC −13%; revenue −4.8%; price $1.64 | B, C, E | FAIL |
| MITK | — | ROIC 7.1% | C | FAIL |
| AGYS | — | ROIC 12.1% | C | FAIL |
| ALKT | — | ROIC −5.4% | C | FAIL |
| NCNO | — | ROIC 4.6% | C | FAIL |
| DOCN | — | ROIC 12.0%; GM 57%; converts | B, C | FAIL |
| SEMR | — | ROIC −10%; stale data | C | FAIL |
| IAS | — | ROIC 4.4%; data stale since 2025 (taken private / delisted, inferred) | C | FAIL |
| PERI | — | No XBRL metrics (20-F/6-K filer) | n/a | NOT SCREENABLE |
| PRO | — | No MetricDuck coverage | n/a | NOT SCREENABLE |
| QNST | — | GM 11.3%; ROIC 13.6% | C | FAIL |
| GRND (scr) | $2.50B | Negative equity; P/E 26.1 | B, D | FAIL |
| PAYS (scr) | $462M | P/E 29.3 | D | FAIL |
| MTCH (scr) | $8.75B | Negative equity, large debt | B | FAIL |
| TDC (scr) | $3.22B | Current ratio 0.91 | B | FAIL |
| EXLS (scr) | $3.92B | D/E 0.44 | B | FAIL |
| MGNI (scr) | $2.72B | ROIC 10.7%; D/E 0.37 | B, C | FAIL |
| SPSC (scr) | $2.07B | P/E 26.5 | D | FAIL |
| DV (scr) | $1.68B | P/E 29.4 | D | FAIL |
| APPF (scr) | $5.68B | P/E 36.1 | D | FAIL |
| INOD (scr) | $2.60B | P/E 55.9 | D | FAIL |
| CSGS (scr) | $2.28B | P/E 35.8 | D | FAIL |
| WK (scr) | $2.62B | Negative equity; P/E 55.8 | B, D | FAIL |
| AVPT (scr) | $2.37B | ROIC 12.5%; P/E 33.2 | C, D | FAIL |
| YEXT (scr) | $542M | D/E 4.14 | B | FAIL |
| TTD (scr) | $8.49B | ROIC 13.6% | C | FAIL |
| DOCU (scr) | $10.32B | P/E 31.3 | D | FAIL |
| GDDY, RNG, PRTH, CCSI, BLKB (scr) | — | Leveraged or negative equity | B | FAIL |
| FTDR | — | Home-warranty (insurance-like) | Excluded | EXCLUDED |
| NUTX, LOGI, CRUS, AOS, AYI, NVEC | — | Not software or internet | Out of cluster | EXCLUDED |

Screen sources: MetricDuck screen_companies runs on TECH/COMM (ROIC ≥ 10%, P/E 0 to 35, GM ≥ 30%; 79 hits), on all sectors (ROIC ≥ 15%, P/E 0 to 25; 92 hits), and on the saas_enterprise tag (FCF yield ≥ 3%; 56 hits). A FIN-sector screen for transaction-fee fintechs returned **no matches**.

### Inferences
- Under these rules the cluster has **no unconditional PASS ALL**. The binding constraint is history, not price. Software multiples have compressed hard (HUBS −55% over 1 yr, DUOL −57%, PEGA −44%), but most of the newly cheap, high-ROIC names only reached GAAP profitability in 2024–25. That leaves 5-yr ROIC medians below zero (EVER, PEGA, NRDS, OSPN).
- The lease test is decisive for CARG. Including leases, net cash is **−$63M** ($122.1M − $185.1M), and lease-adjusted D/E is about 0.70. CARG has no funded debt and earns about $315M of FCF a year, so this is a protocol failure rather than a solvency risk.
- Reported P/Es for RELY, PEGA, EVER and DUOL are flattered by tax-valuation-allowance releases, so ex-release P/Es are materially higher.

### Gaps
- No live market caps for screener-only names (marked "scr"). NTNX and TWLO sizes are estimates.
- Gaps on the listed sub-checks:
  - BOX convert and lease amounts: not pulled.
  - G net cash: not pulled.
  - YOU market cap: MetricDuck could not resolve the share count.
- PERI and PRO have no MetricDuck coverage. No web fallback was run (none was needed for gate verdicts, since both are unscreenable here).

## Forensic check of the top 3–6 (debt/convertible/lease notes, commitments, controls, auditor)

### Takeaway
CARG has the cleanest forensic profile:
- zero funded debt and no converts, with covenants compliant;
- no material weakness;
- FCF positive in 5 of 5 years;
- OCF of $318.7M well above net income of $175.9M;
- SBC of about 5.3% of revenue, with the share count down 9.7%.

Its only blemish is a $185.1M HQ lease against a cash pile that buybacks have shrunk.

EVER's balance sheet is spotless ($192.3M cash, $1.9M leases, current ratio 3.33), but it has a 35% single-customer concentration and only 2 years of positive FCF.

PEGA's balance sheet carries a contingent liability that dwarfs it: the Appian retrial on Jan 11, 2027, where the original verdict was $2.04B against $362M of cash.

### Cited Findings
- **CARG**
  - Total debt $0 and covenants compliant (credit facility undrawn; inferred from the $0 debt) — [Q2-26 10-Q](https://www.sec.gov/Archives/edgar/data/1494259/000119312526338067/0001193125-26-338067-index.htm)
  - Operating lease liabilities $185.1M — [XBRL](https://www.sec.gov/Archives/edgar/data/1494259/000119312526338067/carg-20260630.htm#F_8d5f8609-0eb0-4978-9e6c-c3037003a2ca)
  - Material weakness: No. LLM-assessed accounting aggressiveness: neutral — [MetricDuck filing index](https://www.sec.gov/Archives/edgar/data/1494259/000119312526338067/0001193125-26-338067-index.htm)
  - FY2023–24 cash flows were recast in the FY2025 10-K for the CarOffer discontinued operation — [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1494259/000119312526059435/0001193125-26-059435-index.htm)
  - FY2024 capex was $75.2M (one-off; HQ build-out, inferred) — same source.
- **EVER**
  - No debt; leases $1.9M; current ratio 3.33; Customer A at 35% of H1-26 revenue and 27% of receivables — [Q2-26 10-Q XBRL](https://www.sec.gov/Archives/edgar/data/1640428/000119312526332775/0001193125-26-332775-index.htm)
  - FY2025 deferred tax benefit of $38.4M (likely a valuation-allowance release; inferred) — [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1640428/000119312526066957/0001193125-26-066957-index.htm)
- **PEGA**
  - No material weakness — [Q2-26 10-Q](https://www.sec.gov/Archives/edgar/data/1013857/000101385726000050/0001013857-26-000050-index.htm)
  - Appian retrial on Jan 11, 2027; original verdict $2,036,860,045; Pega cannot estimate possible damages — [legal proceedings](https://www.sec.gov/cgi-bin/viewer?action=view&cik=0001013857&accession_number=000101385726000050&xbrl_type=v)
  - FY2022 FCF −$13.0M; FY2025 deferred tax −$170.8M — [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1013857/000101385726000017/0001013857-26-000017-index.htm)
- **Distortion checks (computed from the figures above)**

| Ticker | TTM NI | TTM OCF | SBC % of revenue | Share count YoY | Note |
|---|---|---|---|---|---|
| CARG | $175.9M | $318.7M | 51.1/967 = 5.3% | −9.7% | |
| EVER | $114.5M | $100.7M | 23.1/755 = 3.1% | −3.5% | NI exceeds OCF because of the tax benefit |
| PEGA | $324.0M | $513.0M | 159.1/1,740 = 9.1% | −3.9% | |

### Inferences
- **CARG.** Auditor continuity was not checked here (gap). The lease shortfall would reverse with roughly 3 months of FCF if buybacks paused.
- **PEGA.** An adverse retrial verdict near the original award would exceed PEGA's market cap by about 37% (on the original award amount; any new award is uncertain). This alone disqualifies it from a "bulletproof" label until about Q1 2027.
- **EVER.** The quality of earnings is fine on cash, but the customer concentration (one insurance carrier, its identity not disclosed in XBRL) is a single-point failure risk.

### Gaps
- Auditor identity and changes in the last 2 years: not retrieved for any finalist; needs the 10-K Item 9 / Item 14 or the DEF 14A.
- Gaps by company:
  - PEGA: non-current lease liabilities and credit-facility terms not pulled; confirmation that the 2025 converts were fully retired not pulled.
  - CARG: purchase/cloud commitments not pulled.
  - EVER: commitments not pulled.
- Going-concern language was not explicitly searched. None is expected given the cash generation, but it is unverified.

## Growth driver and thesis-killer for each finalist; ranked table

### Takeaway
On the 0–100 rubric (balance sheet 30, moat 25, valuation 25, runway 20):

| Rank | Ticker | Score | Note |
|---|---|---|---|
| 1 | CARG | 80 | |
| 2 | EVER | 66 | |
| 3 | QLYS | 64 | Fails D |
| 4 | PEGA | 55 | |
| 5 | NRDS | 52 | |
| 6 | JKHY | 52 | |

None is PASS ALL. CARG is the only name a coordinator could reasonably promote under a "leases excluded" variant of Gate B.

### Ranked table (decimals for percentages; est. = estimate; n/a = not available)

| ticker | price | price_date | mkt_cap_m | net_cash_incl_leases_m | current_ratio | de | fcf_pos_years_of_5 | intang_pct_equity | roic_ttm | roic_5y_median | gross_margin | top_customer_pct | moat_quality | ev_owner_fcf | pe | rev_growth_3y | rev_growth_ttm | driver | red_flags | verdict | score |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CARG | 30.02 | 2026-10-14 | 2680 | -63.0 | 1.85 | 0.00 (0.70 incl leases) | 5 | 0.116 | 0.512 | 0.182 | 0.923 | n/a (fragmented dealers; none disclosed) | narrow | 10.4 (lease-adj EV 2,745 / owner FCF 264.1) | 16.05 | n/a (CarOffer recast) | 0.139 | moderate | Cash < leases after $369M buybacks; $20.2M H1-26 impairments; AI-search disintermediation | NEAR MISS (fails B lease test) | 80 |
| EVER | 20.61 | 2026-10-14 | 726 | 190.4 | 3.33 | 0.00 | 3 | n/a (small, est.) | 0.478 | -0.236 | 0.977 | 0.35 | narrow | 7.4 (534 / 72.0) | 6.46 | n/a | 0.228 | strong | Customer A 35%; NI boosted by $38.4M FY25 tax benefit; cyclical carrier ad budgets | NEAR MISS (fails B-FCF, C) | 66 |
| QLYS | 189.63 | 2026-10-14 | 6570 | n/a (cash 426.3; leases not pulled) | n/a | 0.00 (none tagged) | 5 (est.) | n/a | 0.347 | n/a (est. >0.30) | 0.833 | n/a | wide | n/a (19.57 pre-SBC) | 32.70 | n/a | 0.104 | moderate | P/E above 25; billings deceleration | NEAR MISS (fails D) | 64 |
| PEGA | 33.83 | 2026-10-14 | 5560 | n/a (cash 361.9 − leases, current 15.0 + non-current n/a) | 1.06 | 0.00 (none tagged; verify converts retired) | 4 | n/a (est. ~0.15) | 0.322 | 0.073 | 0.756 | n/a | narrow | 15.6 (5,200 / 333.4) | 17.62 | n/a | 0.036 | moderate | **Appian retrial Jan 2027 ($2.04B original verdict)**; NI boosted by $170.8M FY25 tax benefit; Q2-26 NI −56% | NEAR MISS (fails C) | 55 |
| NRDS | 9.55 | 2026-10-14 | 610 | n/a (cash 62.0; leases not pulled) | n/a | 0.00 (none tagged) | n/a | n/a | 0.171 | 0.005 | 0.935 | n/a | none | n/a (3.35 pre-SBC) | 10.34 | n/a | 0.115 | weak | Organic-search/AI traffic pressure; SMB −11% | NEAR MISS (fails C) | 52 |
| JKHY | 155.26 | 2026-10-14 | 10890 | -27.9 (pre-lease) | n/a | 0.02 | 5 (est.) | n/a | 0.224 | n/a (8Q median 0.218) | 0.437 | n/a | wide | n/a (15.71 pre-SBC) | 22.19 | n/a | 0.071 | weak | Net debt; growth below 10% | NEAR MISS (fails B, E) | 52 |

Score breakdown (balance sheet / moat / valuation / runway):

| Ticker | Balance sheet | Moat | Valuation | Runway |
|---|---|---|---|---|
| CARG | 22 | 22 | 23 | 13 |
| EVER | 20 | 10 | 25 | 11 |
| QLYS | 27 | 23 | 6 | 8 |
| PEGA | 14 | 12 | 20 | 9 |
| NRDS | 20 | 7 | 22 | 3 |
| JKHY | 18 | 20 | 12 | 2 |

### Cited Findings
- **CARG**
  - Driver: AI products for dealers, the consumer "Guru" AI layer, and international expansion. International paying dealers +11% and international revenue +27.67% YoY, with Q3-26 revenue guidance of $254–259M — [Q2-26 earnings release via MetricDuck](https://www.sec.gov/Archives/edgar/data/1494259/000119312526338067/0001193125-26-338067-index.htm)
  - Thesis-killer: US paying dealers grew only +3%. Disintermediation by OEM/dealer direct channels or AI search would hit the subscription base — same source.
- **EVER**
  - Driver: auto and home insurance carrier ad spend. Q2-26 revenue +25%, auto +23%, home +35% — [MetricDuck overview](https://www.metricduck.com/company/ever/factsheet)
  - Thesis-killer: a pullback by Customer A (35%), or a carrier underwriting-cycle reversal — [Q2-26 10-Q XBRL](https://www.sec.gov/Archives/edgar/data/1640428/000119312526332775/ever-20260630.htm#F_fbb90612-bff4-4413-bf3c-01fa006eb72d)
- **PEGA**
  - Driver: Pega Cloud +22% YoY on a $926.3M base (period as labelled in the Q2-26 release) — [MetricDuck filing index](https://www.sec.gov/Archives/edgar/data/1013857/000101385726000050/0001013857-26-000050-index.htm)
  - Thesis-killer: the Appian retrial on Jan 11, 2027 — [legal proceedings](https://www.sec.gov/cgi-bin/viewer?action=view&cik=0001013857&accession_number=000101385726000050&xbrl_type=v)
- **QLYS**
  - Driver: the unified risk-management platform. FY26 revenue guidance was raised to $732–738M — [MetricDuck overview](https://www.metricduck.com/company/qlys/factsheet)
  - Thesis-killer: valuation (P/E 32.7x) and platform-consolidation competition — same source.
- **NRDS**
  - Thesis-killer: organic-search traffic erosion from AI answers — [MetricDuck overview](https://www.metricduck.com/company/nrds/factsheet)
- **JKHY**
  - Driver: payments +7.16% and complementary +8.27% — [MetricDuck overview](https://www.metricduck.com/company/jkhy/factsheet)

### Inferences
- **Seat-based AI-disruption risk:** low for CARG, EVER and NRDS (marketplace/lead-gen pricing, not seats), moderate for PEGA (case-management seats), and moderate for PCTY and PAYC (HCM per-employee pricing).
- **CARG valuation.** CARG trades at about 10x lease-adjusted EV/owner FCF, against a 5-yr EV/FCF median of 12.4x and P/E of 16.1x vs 18.9x. On owner FCF of $264M and a market cap of $2.68B, the owner FCF yield is about 9.9%.

### Gaps
- 3-yr revenue CAGRs were not computed (they needed FY2022/FY2023 revenue pulls, and CARG's figures are distorted by the CarOffer recast). Every name was judged on TTM YoY instead.
- QLYS and JKHY owner FCF were not computed (TTM SBC not pulled).
- Moat quality grades are analyst judgment, not sourced data.
