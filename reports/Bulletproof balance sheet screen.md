# Bulletproof balance sheet screen

*US-listed companies, $300M–$15B market cap, as of the 2026-10-15 close. Data: SEC filings via MetricDuck (XBRL and filing text). Method: `research_notes/Bulletproof balance sheet screen/00_research_plan.md`. Scoring: `screens/bulletproof-2026-10-15/score.py`.*

## Answer
**Deckers Brands (DECK) is the best risk-adjusted buy among about 250 companies screened across five sector clusters.**

| Measure | Value |
|---|---|
| Net cash after leases | $1.13B (no funded debt) |
| ROIC | 34–36% |
| EV / owner FCF | ~10x |
| Revenue growth, 3-year | 14.7% a year |
| Probability-weighted fair value | $94–103 vs $86.58 |

The full underwriting is in [`memos/DECK-foundation-memo-2026-10-16.md`](../memos/DECK-foundation-memo-2026-10-16.md).

- **Only five companies passed all five gates.** The bar is strict: net cash *after* leases and converts, ROIC ≥15% with a 5-yr median ≥12%, EV/owner-FCF ≤20, P/E ≤25 and ≥8–10% growth.
- **None is a high-growth tech name.** Every clean-balance-sheet AI/semis name failed on price (P/E 38–90x). Every software name either failed the 5-year ROIC history test or carries leases or converts bigger than its cash.
- **The earlier candidates all failed this screen:**
  - KLIC: P/E 38x, ROIC 11%.
  - PLAB: gross margin 34%, no growth.
  - CARG: cash below leases.
  - SIMO: ROIC 10%, weak FCF.

That is the honest result: in October 2026, *cheap + moat + bulletproof* exists, but not alongside explosive growth.

*Research and analysis, not personalized financial advice.*

## The five gates (applied identically to every cluster)

| Gate | Test |
|---|---|
| A, size | Market cap $300M–$15B |
| B, bulletproof | Cash + short-term investments ≥ debt + converts + leases (verified in filing notes, not just XBRL tags); D/E ≤ 0.25; current ratio ≥ 1.5; FCF positive in ≥ 4 of 5 years; goodwill + intangibles < 50% of equity; no going concern, material weakness or auditor change |
| C, moat | ROIC ≥ 15% TTM and 5-yr median ≥ 12%; sector gross-margin floor; named moat source |
| D, cheap | EV / owner FCF (after SBC) ≤ 20; 0 < P/E ≤ 25 |
| E, runway | Revenue 3-yr CAGR ≥ 8% or TTM ≥ 10%, plus a structural driver |
| Exclusions | Pharma, conglomerates, low-margin retail, fossil fuels, weapons, gambling, tobacco; banks and insurers |

## Funnel by cluster

| Cluster | Names logged | Pass all | Closest misses (gate failed) | Notes file |
|---|---|---|---|---|
| Semis / hardware | ~70 | 0 | CRUS (E: +1.7% 3-yr; Apple 91%), LOGI (E), NSSC (D: P/E 30) | `semis_hardware.md` |
| Software / internet | ~70 | 0 | CARG (B: cash $122M < leases $185M), EVER (B, C), QLYS (D: P/E 33) | `software_internet.md` |
| Healthcare / consumer / comm | ~45 | **DECK**, **PRDO** (conditional) | LRN (B: D/E 0.34 incl. leases), LOPE (E; one partner 89%) | `healthcare_consumer_comm.md` |
| Industrials / materials | ~55 | **GNTX**, **MLI** (caveats) | USLM (D: EV/FCF 28), POWL (B, D) | `industrials_materials.md` |
| Foreign private issuers | ~45 | **ITRN** | YALA (E: shrinking), DLO (B: CR 1.47), NICE (B: intangibles 78%), CHKP (B: $2B convert) | `foreign_issuers.md` |

## Final ranking (deterministic re-score after independent reconciliation)

| # | Ticker | Gates | Score | Bal. sheet /30 | Moat /25 | Value /25 | Runway /20 | Key facts (10-14/15 prices) | Main risk |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **DECK** | ABCDE | **74** | 22 | 21 | 19 | 12 | $86.58; net cash $1,130M; ROIC 35.6%; EV/owner FCF 10.0; P/E 12.2; 3-yr growth 14.7% | Brand fade (HOKA); US flat; tariffs |
| 2 | PRDO | ABCDE | 72 | 27 | 14 | 22 | 9 | $33.87; net cash **$620M** (corrected); EV/owner FCF 7.3; P/E 12.1 | False Claims Act suits; Title IV; **ethics** |
| 3 | GNTX | ABCDE | 65 | 21 | 13 | 22 | 9 | $21.11; net cash $232M (+~$103M LT bonds uncounted); EV/owner FCF 9.2; P/E 11.2 | Growth −1% in Q2; auto cycle; 3 OEMs ≈ 39% |
| 4 | ITRN | ABCDE | 60 | 19 | 16 | 8 | 17 | $49.96; net cash $104M; ROIC 29%; EV/FCF 16.1 (pre-SBC/leases) | Growth gate on one quarter; Israel; family pay |
| 5 | MLI | ABCDE | 59 | 27 | 12 | 11 | 9 | $60.60; net cash $1,395M; ROIC 25% | Growth is copper price; normalized EV/FCF 21 |
| 6 | YALA | ABCD | 70 | 28 | 15 | 25 | 2 | Cash $824M; EV/FCF 6.7 | Revenue shrinking |
| 7 | CARG | ACDE | 62 | 14 | 17 | 19 | 12 | ROIC 51%; EV/owner FCF 10.4 | Cash < leases after buybacks |
| 8 | USLM | ABCE | 61 | 27 | 15 | 4 | 15 | Net cash $403M | EV/FCF 28 |
| 9 | NSSC | ABCE | 61 | 27 | 18 | 4 | 12 | — | P/E 30; history unverified |
| 10 | CRUS | ABCD | 58 | 24 | 10 | 19 | 5 | Net cash $757M; P/E 12.8 | Apple 91%; no growth |
| 11 | LOGI | ABCD | 52 | 22 | 16 | 12 | 2 | Net cash $1.66B | No growth |

*Weights: balance sheet 30 / moat 25 / valuation 25 / runway 20. Ranked by gates passed, then score. Inputs: `screens/bulletproof-2026-10-15/finalists.csv`; output: `ranking.txt`.*

### Why not the runners-up
- **PRDO (#2):** the numbers pass, but it is a for-profit education company with two whistleblower False Claims Act suits seeking treble damages (unestimated) and full dependence on federal student aid. For an ethical, downside-aware investor, the regulatory and reputational binary outweighs a 2-point score gap. **Excluded on the ethics gate.**
- **GNTX (#3):** the cheapest clean balance sheet (P/E 11) and a near-monopoly in auto-dimming mirrors (moat source per cluster notes). But Q2 sales fell 1%, growth is partly acquired (VOXX), and gross margin was flattered by one-off tariff refunds. **A strong value alternative; the best second holding.**
- **ITRN (#4):** high quality (ROIC 29%), but the growth gate rests on a single +23.8% quarter, it carries Israel and BRL risk, and family related-party pay is ~17% of net income.
- **MLI (#5):** a fortress balance sheet, but growth is copper prices and the normalized EV/FCF is 21x.

## Independent controls (what makes this "no mistakes" as far as data allows)

1. **Phase 3b reconciliation** (`03b_reconciliation.md`). Every finalist's cash, debt, leases, shares and price was re-pulled by the coordinator.
   - **Corrections made:** PRDO net cash $629M → **$620M** (missed finance leases); DECK repriced +4.5% to the 10-15 close; ITRN Q2 growth corrected to +23.8%.
   - **Breaks above threshold:** none remain.
2. **Red-flag signals per finalist** (covenant, maturity, concentration, accruals, dilution, guidance cuts).
   - DECK's accrual flag was traced to the normal seasonal inventory build (inventory −4.9% YoY).
   - GNTX's flags are immaterial ($3.7M loan; opex/capex guide).
3. **Auditor-change search:** no Item 4.01 8-K at DECK, GNTX, MLI or PRDO since 2024-10. ITRN's 20-F matches are the standard Item 16F heading.
4. **The universe sweep is a backstop only** (`03a_red_flag_sweep.md`). MetricDuck has no material-weakness or going-concern signal, so those checks are per-filing, done by the cluster researchers.

## Known data issues the screen worked around
- **Silent drops.** MetricDuck's screener drops companies with no debt tag when a D/E filter is applied, and its sector codes are unreliable (semis in OTHER, apparel in IND). Every named ticker was therefore also checked individually.
- **Stale market caps.** Screener market caps are stale, so gating used dated overview prices.
- **Foreign issuers.** Valuation is withheld for FPIs, so their market caps were computed by hand. ADS ratios were unverified for YALA, NICE and UMC.
- **Not individually pulled:** ~28 semis names (WOLF, ENTG, TER, CRDO, ALAB, SMCI and others), PODD and TXRH (snapshot only), PERI and PRO (no coverage). These are listed as gaps in the cluster notes.

## Recommendation
- **Buy DECK in stages.** 40% of a 3–4% target position at ≤ $90 now; add after Q2 FY27 results if HOKA growth is ≥ 10% and inventory growth stays below revenue growth; add again at ≤ $78. Full plan, exit triggers and ethics gate are in the memo.
- **GNTX is the preferred second name** for anyone who wants two holdings: lowest multiple, cleanest balance sheet, different industry.
- **Re-run the screen after Q3 earnings season (Nov 2026).** CRUS, LOGI and CARG are each one quarter or one buyback pause from passing.

## Sources
- Cluster notes with per-figure EDGAR links: `research_notes/Bulletproof balance sheet screen/` (semis_hardware, software_internet, healthcare_consumer_comm, industrials_materials, foreign_issuers, 03a_red_flag_sweep, 03b_reconciliation).
- DECK filings: [10-Q Q1 FY27](https://www.sec.gov/Archives/edgar/data/910521/000091052126000022/0000910521-26-000022-index.htm), [10-K FY26](https://www.sec.gov/Archives/edgar/data/910521/000162828026037664/0001628280-26-037664-index.htm).
- GNTX [10-Q Q2-26](https://www.sec.gov/Archives/edgar/data/355811/000035581126000048/0000355811-26-000048-index.htm); PRDO [10-Q Q2-26](https://www.sec.gov/Archives/edgar/data/1046568/000119312526337926/0001193125-26-337926-index.htm); MLI [10-K FY25](https://www.sec.gov/Archives/edgar/data/89439/000008943926000008/0000089439-26-000008-index.htm); ITRN [20-F FY25](https://www.sec.gov/Archives/edgar/data/1337117/000117891326002205/0001178913-26-002205-index.htm).
