# TROW: sources (as of 2026-11-24)

| Figure | Value | Source |
|---|---|---|
| Operating cash flow TTM | $1.87bn | MetricDuck |
| Capex TTM | $267.8M | MetricDuck |
| Stock pay TTM | $218.2M | MetricDuck |
| Interest on $3.77bn cash, after tax | ~$119M (est.) | computed |
| FCF after stock pay | ~$1,265M | computed |
| Revenue TTM | $7.70bn (+6.9%) | MetricDuck |
| Shares | 213,325,929 (2026-10-27) | 10-Q cover |
| Dividend payout | ~90% of FCF (est. from 0.52 of net income) | computed |
| Price | $103.09 | Massive close 2026-11-24 |
| 20-day average trading | $236.7M | Massive daily bars |
| Worst 2-year drawdown | -35.6% | Massive daily bars |
| Next report | ~2027-02-03 (est.) | 8-K last year 2026-02-04 |
| Filing | [latest 10-Q](https://www.sec.gov/Archives/edgar/data/1113169/000111316926000005/trow-20260930.htm) | SEC |

## 5-year drawdown and changes after the first run (2026-11-26)
Worst 2-year fall -57.41% since 2021-11-24: key closes in `prices.csv` (MetricDuck/IEX before 2024-11-26, Massive after); `python3 tools/drawdown.py coverage/TROW/prices.csv` reproduces it.

| Date | Field | Old -> new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | worst_drawdown_2y, drawdown_since | measured on 2 years of Massive closes -> -0.5741 since 2021-11-24 | 5-year history now required by gate 4 | — |
| 2026-11-26 | Bad growth_y1, growth_y3, margin_y3, multiple_y3, share_change | growth_y1 -0.12, growth_y3 0.0, margin_y3 0.12, multiple_y3 10, share_change 0.0 -> growth_y1 -0.2, growth_y3 -0.05, margin_y3 0.08, multiple_y3 7, share_change 0.0 | The real worst 2-year fall is -57.4% (2021-11-24 -> 2023-10-27, the 2022-23 bear market with outflows from active funds), not -35.6%. New Bad case: a bear market cuts revenue 20% and outflows continue (-5%); FCF after stock pay falls to 8% of revenue; 7x | Bad price $54.74 -> $31.97; expected 4.8% -> 3.3%/yr; compounded 3.2% -> -0.2%/yr; buy below $78.05 -> $74.61; rating WATCH -> WATCH (a change away from BUY) |

## Audit 2026-11-26: ethics hold
| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | none → adds the incomplete ethics check | The skill requires separate SEC, FTC, CFPB and state attorney general searches; this name's ethics section has none of them | Blocks a BUY until done; rating unchanged (WATCH) |

## Ethics searches (2026-11-26, all required searches)
| Where (search words, date 2026-11-26) | Finding | Date | Deceptive practice? | Counts until |
|---|---|---|---|---|
| 10-Q Q3 2026 legal note | Ordinary claims, including employment claims; none material | 2026-10-29 | — | — |
| SEC (`"T. Rowe Price" SEC order OR settlement OR penalty 2023 ...`; also its 2024 off-channel communications sweep) | None found | — | — | — |
| FTC (`"T. Rowe Price" site:ftc.gov`) | None | — | — | — |
| CFPB (`"T. Rowe Price" site:consumerfinance.gov`) | None | — | — | — |
| State attorneys general (`"T. Rowe Price" "attorney general" settlement deceptive`) | None | — | — | — |
| FDA | Not applicable | — | — | — |

No finding of deceptive practice. (A 2021 401(k) class settlement of $7M was a private suit.)

| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | “Ethics check incomplete: the SEC, FTC, CFPB and st…” → removed | Ethics searches done | Rating unchanged (WATCH) |
