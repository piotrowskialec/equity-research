# Batch valuation screen: 2026-10-12

**Winner: NVDA**

| Metric | NVDA | Survivor median |
|---|---|---|
| P/E (TTM, at $226.51) | 28.51x | 24.4x |
| PEG | 0.23 | 0.44 |
| ROE | 121.3% | 48.7% |
| P/B | 23.89x | 11.8x |
| D/E | 0.15 | 0.31 |

## Universe
- **Source:** the Yahoo Finance portfolio tracker PDF (2026-10-12, intraday quotes). It lists 30 symbols.
- **Removed:** 4 ETFs (XLK, VGT, VOO, SCHD) and the pharma names excluded by `CLAUDE.md` (JNJ, VRTX, ZTS).
- **Screened:** 23 stocks.

## Method
- **Data:** TTM P/E, PEG, ROE, P/B and D/E come from MetricDuck's SEC filing data (`inputs.csv`, valued at the 2026-10-09 close).
- **Repricing:** `screen.py` re-prices P/E, P/B and PEG to the PDF's quotes. It loads the data into SQLite, applies the filters and ranks the survivors. Output is in `ranking.txt`. Run it from this directory with `python3 screen.py`.
- **Exclusions:** PEG > 1.5, D/E > 2 or negative, ROE ≤ 0, or a missing metric. This covers foreign private issuers with no TTM data, negative-equity companies, and negative-growth companies.
- **Composite score:** 40% low PEG, 35% high ROE, 25% low P/E relative to sector peers (z-scores across the survivors).
- **Telemetry gate on the top 3** (`telemetry.csv`, from [Bigdata.com](https://bigdata.com)):
  - **Fail for sentiment:** media sentiment momentum below zero with a 1-month z-score of −1.0 or lower.
  - **Fail for institutional selling:** a net reduction in 13F shares held.
  - **Fail for talent migration:** negative YoY job postings.

## Results
| Rank | Ticker | Composite score | Gate result |
|---|---|---|---|
| 1 | MU | 1.01 | **Fail:** sentiment shock (z-score −1.25) from news of CXMT's denser DRAM design |
| 2 | NVDA | 0.90 | **Pass** |
| 3 | SNDK | 0.86 | **Fail:** 13F shares held down 1.94%, with put value exceeding call value |

## Limitations
- **Apollo.io:** engineering headcount was not pulled, because each lookup costs 1 credit and needs approval. Job-posting counts from Bigdata.com (LinkUp, all roles) were used instead.
- **PEG:** it uses trailing EPS growth, which flatters chip companies near a cyclical peak.
- **Relative vs absolute value:** the screen is relative. The absolute valuation in `memos/NVDA-foundation-memo-2026-10-12.md` still rates NVDA Foundation Watch, with accumulation at or below $162.
