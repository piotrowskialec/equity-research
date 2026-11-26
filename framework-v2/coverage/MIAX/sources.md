# MIAX: sources (as of 2026-11-24)

| Figure | Value | Source |
|---|---|---|
| Operating cash flow TTM | $253.70M | MetricDuck |
| Capex TTM | $33.55M | MetricDuck |
| Stock pay TTM | $33.06M | MetricDuck stock_comp |
| Interest on $699M cash, after tax | ~$22M (est.) | computed |
| FCF after stock pay | ~$165M | computed |
| Revenue TTM | $1.50bn (gross, includes rebates) | MetricDuck |
| Shares | 99,945,378 | 10-Q |
| Net cash | $697.3M | MetricDuck |
| Price | $37.75 | Massive close 2026-11-24 |
| 20-day average trading | $43.6M | Massive daily bars |
| Worst 2-year drawdown | -48.0% | Massive daily bars |
| Next report | ~2027-02-24 (est.) | 8-K last year 2026-02-25 |
| Filing | [latest 10-Q](https://www.sec.gov/Archives/edgar/data/1438472/000162828026068667/miax-20260930.htm) | SEC |

## 5-year drawdown and changes after the first run (2026-11-26)
Worst 2-year fall -48.01% since 2025-08-14 (listed 2025-08-14): key closes in `prices.csv` (MetricDuck/IEX before 2024-11-26, Massive after); `python3 tools/drawdown.py coverage/MIAX/prices.csv` reproduces it.

| Date | Field | Old -> new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | worst_drawdown_2y, drawdown_since | measured on 2 years of Massive closes -> -0.4801 since 2025-08-14 | 5-year history now required by gate 4 | — |
| 2026-11-26 | Bad growth_y1, growth_y3, margin_y3, multiple_y3, share_change | growth_y1 0.0, growth_y3 0.0, margin_y3 0.09, multiple_y3 10, share_change 0.02 -> growth_y1 -0.15, growth_y3 0.0, margin_y3 0.07, multiple_y3 8, share_change 0.02 | The real worst fall since listing (2025-08-14) is -48.0% (2026-05-14 -> 2026-10-13); the old Bad case (-34%) was milder, as the 2026-11-25 handoff noted. New Bad case: options volumes fall 15% and fee competition cuts FCF after stock pay to 7% of revenue; 8x; share issuance 2% a year | Bad price $25.07 -> $16.90; expected 13.5% -> 12.4%/yr; compounded 10.3% -> 7.4%/yr; buy below $36.28 -> $35.21; rating WATCH -> WATCH (a change away from BUY) |
