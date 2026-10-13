# Fundamentals: 2026-10-13

Research and education only. The Fundamentals Analyst agent stopped at the account's session limit before writing output, and Bigdata.com credits ran out before company tearsheets could be pulled. This file is the orchestrator's reduced version: it uses the coverage grid (`data/snapshots/2026-10-13/coverage_grid.csv`, Bigdata.com portfolio tearsheet, 16:01 UTC) and the memos. **No deep dives, filings or FCF-yield comparisons this cycle:** `DATA MISSING: company tearsheets and filings; Bigdata.com credits exhausted, MetricDuck not connected`.

## Coverage grid
| Ticker | Price | 1D | Last EPS vs est. | Target median | vs price | Sentiment |
|---|---|---|---|---|---|---|
| NVDA | $226.00 | -0.1% | 2.22 vs 2.09 (+6.2%) | $325 | +44% | neutral |
| AMD | $593.17 | -0.2% | 1.66 vs 1.62 (+2.5%) | $641 | +8% | neutral |
| MSFT | $545.05 | +0.7% | 4.74 vs 4.24 (+11.8%) | $572.50 | +5% | neutral |
| GOOGL | $355.82 | +0.9% | 9.11 vs 2.87 (+217%, likely one-offs) | $425 | +19% | down |
| META | $762.10 | +2.6% | 6.18 vs 7.19 (-14.1%) | $800 | +5% | down |
| AAPL | $344.57 | +1.1% | 2.02 vs 1.89 (+6.9%) | $357.50 | +4% | neutral |
| IBM | $231.24 | +1.9% | 2.93 vs 2.93 | $250 | +8% | neutral |
| PLTR | $207.47 | -0.7% | 0.41 vs 0.34 (+19%) | $207.50 | 0% | neutral |
| IONQ | $34.77 | -4.1% | -0.33 vs -0.29 | $70 | +101% | neutral |
| TSLA | $376.08 | -0.5% | 0.33 vs 0.50 (-34%) | $435 | +16% | neutral |
| MP | $41.98 | -3.2% | -0.01 vs -0.01 | $81 | +93% | neutral |
| VRT | $233.68 | -2.4% | 1.52 vs 1.42 (+7.0%) | $357.50 | +53% | neutral |
| RIOT | $16.01 | -2.8% | -0.68 vs -0.30 | $30 | +87% | down |
| INTU | $307.58 | +0.5% | 4.03 vs 3.58 (+12.6%) | $400 | +30% | neutral |
| ADSK | $231.55 | -0.9% | 3.30 vs 3.12 (+5.8%) | $302.50 | +31% | neutral |

Analyst targets are cross-checks only (docs/methodology.md). Large gaps to target (IONQ, MP, RIOT) sit on loss-making companies, where targets are least reliable.

## Memo reconciliation
| Ticker | Memo level | Today | Status |
|---|---|---|---|
| INTU | Tranche 1 at or below $310 | $307.58 | **Price condition met.** The desk's ethics gate excludes the name until 2027-01-22: the FTC found deceptive "free" TurboTax advertising on 2024-01-22 (memo section 7). Whether to start the long-term position is your decision, as the memo says. |
| ADSK | Add at or below $166 | $231.55 | Wait |
| NVDA | Accumulate at or below $162 | $226.00 | Wait |

## Rate sensitivity
With the 10-year at 5.24%, the long-duration names (no current earnings, value far in the future) are the most exposed to further rate rises: IONQ, RIOT, MP and PLTR. This is a qualitative ranking; FCF yields were not available this cycle.

## Ethics flags
- **INTU:** FTC deceptive-advertising finding (2024); fails the 3-year gate.
- **RIOT:** a bitcoin miner with high energy use, fully dependent on the BTC price, and losing money. Not proposed.
- **TSLA:** governance concentration around its CEO. Noted, not proposed.

## Candidates
VRT (watch only until its Oct 21 results), and INTU (dropped at the pre-screen by the ethics gate): see `candidates/fundamentals.json`.
