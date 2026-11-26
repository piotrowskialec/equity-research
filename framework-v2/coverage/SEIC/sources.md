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

## Ethics searches (2026-11-26, all required searches)
| Where (search words, date 2026-11-26) | Finding | Date | Deceptive practice? | Counts until |
|---|---|---|---|---|
| 10-Q Q3 2026 legal note (Note 11) | Rubicon Wealth Management fraud: suits against SEI's trust company as custodian, pending (the fraud was by Rubicon's founder, now in prison). A 401(k) class action being settled ($2.75M reported). Names one regulator: the UK FCA | 2026-10-26 | No: private suits | — |
| UK FCA (named in the note) | Outside "skilled person" review of SEI's UK arm's governance and controls (2024-07-31); review closed 2026-07-29; limit on new clients lifted 2026-10-22. A 2013 FCA fine (£900,200, client money) is long expired | 2024–2026 | No: supervisory review of controls, not a finding that anyone was misled | — |
| SEC (`"SEI Investments" SEC order OR settlement OR "administrative proceeding" 2023 ...`) | None since 2023; a 2018 SEC order (money-market fund pricing) is older than 3 years | 2018 | — | — |
| FTC (`"SEI Investments" site:ftc.gov`) | None | — | — | — |
| CFPB (`"SEI Investments" site:consumerfinance.gov`) | None | — | — | — |
| State attorneys general (`"SEI Investments" "attorney general" settlement deceptive`) | None | — | — | — |
| FDA | Not applicable | — | — | — |

No finding of deceptive practice within 3 years. Watch the Rubicon suits.

| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | “Ethics check incomplete: the SEC, FTC, CFPB and st…” → removed | Ethics searches done | Rating unchanged (WATCH) |
