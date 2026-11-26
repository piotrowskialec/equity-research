# AII: sources (as of 2026-11-24)

| Figure | Value | Source |
|---|---|---|
| Equity | $391.16M | 10-Q 2026-09-30 |
| Shares (basic, weighted) | 19.58M | MetricDuck |
| Book per share | $19.98 (no goodwill found) | computed |
| TTM net income | $103.28M | MetricDuck, 4 quarters |
| Payout | 0.19 (dividends) | MetricDuck |
| ROE on book | 26.4% | computed |
| Price | $29.79 | Massive close 2026-11-24 |
| 20-day average trading | $6.8M | Massive daily bars |
| Worst 2-year drawdown | -37.5% | Massive daily bars |
| Next report | ~2027-02-24 (est.) | IR calendar: last year 2026-02-25 |
| Filing | [latest 10-Q](https://www.sec.gov/Archives/edgar/data/2007587/000200758726000136/aii-20260930.htm) | SEC |

## 5-year drawdown (2026-11-26)
Worst 2-year fall -37.53% since 2025-05-08 (listed 2025-05-08): key closes in `prices.csv` (MetricDuck/IEX before 2024-11-26, Massive after); `python3 tools/drawdown.py coverage/AII/prices.csv` reproduces it. The Bad case was already at least this bad; no scenario changed.

## Audit 2026-11-26: ethics hold
| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | none → adds the incomplete ethics check | The skill requires separate SEC, FTC, CFPB and state attorney general searches; this name's ethics section has none of them | Blocks a BUY until done; rating unchanged (WATCH) |

## Ethics searches (2026-11-26, all required searches)
| Where (search words, date 2026-11-26) | Finding | Date | Deceptive practice? | Counts until |
|---|---|---|---|---|
| 10-Q Q3 2026 legal note | No material pending proceedings; routine claims litigation | 2026-11-12 | — | — |
| SEC (`"American Integrity Insurance" ... site:sec.gov litigation OR "administrative proceeding"`) | None | — | — | — |
| FTC (`"American Integrity Insurance" site:ftc.gov`) | None | — | — | — |
| CFPB (`"American Integrity Insurance" site:consumerfinance.gov`) | None | — | — | — |
| State attorneys general (`"American Integrity Insurance" "attorney general" settlement deceptive`) | None | — | — | — |
| Florida OIR, the home-state insurance regulator (`"American Integrity Insurance" Florida Office of Insurance Regulation consent order OR fine OR penalty`) | Not among the 10 insurers OIR fined in 2025 for Hurricane Ian and Idalia claims handling ([OIR, 2025-09-02](https://floir.gov/home/2025/09/02/commissioner-yaworsky-penalizes-companies-over--2-million-due-to-misconduct-during-past-hurricanes); [OIR, 2025-11-03](https://floir.gov/home/2025/11/03/commissioner-yaworsky-penalizes-two-more-companies-for-misconduct-during-hurricanes-ian---idalia)). A 2024 targeted market-conduct exam report (findings not read; no penalty found). A 2026 consent order lets it take policies from Citizens (not a penalty) | 2024–2026 | No finding found | — |
| FDA | Not applicable | — | — | — |

No finding of deceptive practice. The 2024 exam report's text was not read (Florida's site can't be fetched from here); no penalty from it was found.

| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | “Ethics check incomplete: the SEC, FTC, CFPB and st…” → removed | Ethics searches done | Rating unchanged (WATCH) |
