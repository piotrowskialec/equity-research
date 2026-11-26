# SEIC: sources (as of 2026-11-24)

| Figure | Value | Source |
|---|---|---|
| Operating cash flow TTM | $691.73M | MetricDuck |
| Capex TTM | $26.27M | MetricDuck |
| Stock pay TTM | $58.38M | MetricDuck |
| Interest on cash, after tax | ~$12.6M (est.) | computed |
| FCF after stock pay | ~$594.5M | computed |
| Revenue TTM | $2.53bn (+12.8%) | MetricDuck |
| Shares | 118,942,181 | 10-Q |
| Goodwill | $392.2M | 10-Q XBRL |
| Price | $102.8 | Massive close 2026-11-24 |
| 20-day average trading | $65.2M | Massive daily bars |
| Worst 2-year drawdown | -23.3% | Massive daily bars |
| Next report | ~2027-01-27 (est.) | 8-K last year 2026-01-28 |
| Filing | [latest 10-Q](https://www.sec.gov/Archives/edgar/data/350894/000035089426000058/seic-20260930.htm) | SEC |

## 5-year drawdown (2026-11-26)
Worst 2-year fall -25.58% since 2021-11-24: key closes in `prices.csv` (MetricDuck/IEX before 2024-11-26, Massive after); `python3 tools/drawdown.py coverage/SEIC/prices.csv` reproduces it. The Bad case was already at least this bad; no scenario changed.

## Audit 2026-11-26: ethics hold
| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | none → adds the incomplete ethics check | The skill requires separate SEC, FTC, CFPB and state attorney general searches; this name's ethics section has none of them | Blocks a BUY until done; rating unchanged (WATCH) |
