# Phase 3a: Universe-wide red-flag sweep (2026-10-15)

Tool: MetricDuck `screen_filing_signals`. These signals are LLM-classified from 10-K/10-Q/8-K text, not computed facts.

## Coverage limits (why this is a backstop, not the main control)
- **No signal for material weakness, going concern or auditor change.** MetricDuck's signal catalogue doesn't have them. Those checks are done per finalist from filing text: Item 9A, the auditor's report, and 8-K Item 4.01. That work belongs to the cluster researchers and the Phase 3b reconciliation.
- **Results are capped at 50 and sorted by recency**, so a universe sweep is not exhaustive. Phase 3b re-runs every signal **ticker by ticker** for each finalist, which is exhaustive for the names that matter.
- **`earnings_accrual_concerning` returned an API error** (HTTP 400 validation error on a null ticker). It will be retried per ticker in Phase 3b.

## Results (last 365 days)

**covenant_risk / debt_maturity_near (50 most recent matches).** The matches are mostly large or levered companies outside the $300M–$15B net-cash universe: MRSH, DPZ, MU, DAL, KBH, LEN, CTAS, COST, KR, ADBE, THO, CPB, GIS and others.
- In-range names that touch the screen: CMTL (current debt $128M; Comtech), WS (Worthington Steel, $542M short-term borrowings), ODC (Oil-Dri notes payable), HELE, SCHL, MLKN, CNXC.
- **Any of these appearing as a finalist must be disqualified or explained.**
- The only covenant breach found: ZONE (Zone Frontier; missed note payments), a micro-cap outside the universe.

**customer_concentration_high (TECH/OTHER/IND/HEALTH; 34 matches).** In-range names flagged:

| Ticker | Concentration |
|---|---|
| CRDO | 33% one customer |
| AMBA | WT Microelectronics ≥10% distributor |
| GHM | 19% + 16% |
| SSTI | NYC 27% |
| QUIK | 70% one customer |
| NN | 79% one customer |
| HLIT | Top-2 concentration |
| DMRC | — |
| MHH | — |
| PL | — |
| DY | — |

**Use in Phase 4:** customer concentration is a risk flag, not an exclusion. Above 30% from one customer it costs points in the moat score.

## Sources
- MetricDuck signal screens run 2026-10-15. Per-row EDGAR links are in the tool output, e.g. [CMTL 10-K](https://www.sec.gov/Archives/edgar/data/23197/000002319726000114/0000023197-26-000114-index.htm), [CRDO 10-K](https://www.sec.gov/Archives/edgar/data/1807794/000162828026043303/0001628280-26-043303-index.htm), [AMBA 10-Q](https://www.sec.gov/Archives/edgar/data/1280263/000119312526253198/0001193125-26-253198-index.htm).
