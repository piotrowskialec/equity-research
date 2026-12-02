# Connector check 2026-12-01 (scheduled run, New York 2026-12-02 08:13; market date 2026-12-01 Tuesday from `tools/market_date.py`)

| # | Call | Result |
|---|---|---|
| 1 | MetricDuck `get_stock_price("MSFT")` | ✅ 2026-12-01 close $475.285 (IEX last regular-hours trade) |
| 2 | MetricDuck `get_financials("MSFT", cashflow, 1y)` | ✅ Q1 FY2027 cash flow with filing links (10-Q 0001193125-26-436133) |
| 3 | Massive `/v2/aggs/ticker/MSFT/prev` | ✅ bar t=1796115600000 (2026-12-01), close 475.46 |
| 4 | Web search | ✅ (used for the HALO trial check) |

Both connectors passed. `git fetch origin claude/gifted-mayer-dma6a6` failed again (`couldn't find remote ref`): the branch is gone; `claude/cool-brown-mganav` and `main` were fetched and merged (already up to date, both at 8e8d12c).

Massive calls this run (10): grouped bars 2026-12-01 and 2026-11-30 (12,670 and 12,674 rows; both tables dropped), MSFT prev, 8-K Disclosures (4 rows), five `/fed/v1/*` Economy calls. All endpoints were already in `tools/connector_playbook.md`.
