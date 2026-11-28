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

## Ethics searches (2026-11-26, all required searches)
| Where (search words, date 2026-11-26) | Finding | Date | Deceptive practice? | Counts until |
|---|---|---|---|---|
| 10-Q Q3 2026 legal note | Routine proceedings only | 2026-10-29 | — | — |
| SEC (`"Slide Insurance" ... site:sec.gov ...`) | None | — | — | — |
| FTC (`"Slide Insurance" site:ftc.gov`) | None | — | — | — |
| CFPB (`"Slide Insurance" site:consumerfinance.gov`) | None | — | — | — |
| State attorneys general (`"Slide Insurance" "attorney general" settlement deceptive`) | None | — | — | — |
| Florida OIR (`"Slide Insurance" consent order OR fine OR penalty ...`) | **$250,000 consent order, 2025-10-29**, after a market-conduct exam of Hurricane Ian and Idalia claims: in 53 claims it used adjusters not properly appointed; in 105 it gave no required disclosure statement with a preliminary or partial estimate; in 70 none with a payment that was not full or final ([OIR, 2025-11-03](https://floir.gov/home/2025/11/03/commissioner-yaworsky-penalizes-two-more-companies-for-misconduct-during-hurricanes-ian---idalia); [Insurance Business](https://www.insurancebusinessmag.com/us/news/risk-compliance-legal/insurers-slapped-with-quarter-million-dollar-fines-over-hurricane-claims-handling-555515.aspx)) | 2025-10-29 | **Question for the user**: claims-handling violations, including disclosures to policyholders left out. The coverage doesn't say Slide misled anyone; the order itself couldn't be read | 2028-10-29 if it counts |
| FDA | Not applicable | — | — | — |

One regulator finding within 3 years; whether it counts is a question for the user. The model holds the name until then.

| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | “Ethics check incomplete: the SEC, FTC, CFPB and st…” → “Ethics question for the user: Florida OIR's $250,0…” | Ethics searches done | Rating unchanged (WATCH) |

## User decision (2026-11-26): not deceptive practice
The user decided that Florida OIR's $250,000 consent order (2025-10-29) is **not** a deceptive-practice finding. The rule's precedent: claims-handling procedure violations (late acknowledgements, required disclosures left out) and GDPR legal-basis or transparency findings do not count unless the decision says the company misled people.

| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | ethics question → removed | User decision | Rating unchanged (WATCH) |
