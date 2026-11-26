# SLDE: sources (as of 2026-11-24)

| Figure | Value | Source |
|---|---|---|
| Equity | $1.30B | 10-Q 2026-09-30 |
| Shares (basic, weighted) | 119.82M | MetricDuck |
| Book per share | $10.85 | computed |
| TTM net income | $582.99M | MetricDuck |
| Buyback yield | 7.0% | MetricDuck at 2026-11-23 |
| ROE on book | 44.8% | computed |
| Price | $25.09 | Massive close 2026-11-24 |
| 20-day average trading | $35.1M | Massive daily bars |
| Worst 2-year drawdown | -45.3% | Massive daily bars |
| Next report | ~2027-02-23 (est.) | 8-K last year 2026-02-24 |
| Filing | [latest 10-Q](https://www.sec.gov/Archives/edgar/data/1886428/000119312526437802/slde-20260930.htm) | SEC |

## 5-year drawdown (2026-11-26)
Worst 2-year fall -45.32% since 2025-06-18 (listed 2025-06-18): key closes in `prices.csv` (MetricDuck/IEX before 2024-11-26, Massive after); `python3 tools/drawdown.py coverage/SLDE/prices.csv` reproduces it. The Bad case was already at least this bad; no scenario changed.

## Audit 2026-11-26: ethics hold
| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | none → adds the incomplete ethics check | The skill requires separate SEC, FTC, CFPB and state attorney general searches; this name's ethics section has none of them | Blocks a BUY until done; rating unchanged (WATCH) |
