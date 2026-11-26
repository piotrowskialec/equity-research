# HCI: sources (as of 2026-11-24)

| Figure | Value | Source |
|---|---|---|
| Equity attributable to HCI | $1,121.28M | 10-Q 2026-09-30 |
| Shares outstanding | 12,437,958 | 10-Q |
| Book per share | $90.15 | computed |
| Exzeo shares owned | 75,000,000 of 89,715,825 (83.6%) | 10-Q XBRL |
| Exzeo stake at $14.64 | ~$1.10bn | computed |
| TTM net income | $328.36M | MetricDuck |
| Price | $189.69 | Massive close 2026-11-24 |
| 20-day average trading | $33.0M | Massive daily bars |
| Worst 2-year drawdown | -27.8% | Massive daily bars |
| Next report | ~2027-02-24 (est.) | 8-K last year 2026-02-25 |
| Filing | [latest 10-Q](https://www.sec.gov/Archives/edgar/data/1400810/000119312526449880/hci-20260930.htm) | SEC |

## 5-year drawdown and changes after the first run (2026-11-26)
Worst 2-year fall -75.92% since 2021-11-24: key closes in `prices.csv` (MetricDuck/IEX before 2024-11-26, Massive after); `python3 tools/drawdown.py coverage/HCI/prices.csv` reproduces it.

| Date | Field | Old -> new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | worst_drawdown_2y, drawdown_since | measured on 2 years of Massive closes -> -0.7592 since 2021-11-24 | 5-year history now required by gate 4 | — |
| 2026-11-26 | Bad roe_y1, roe_y3, price_to_book_y3, share_change | roe_y1 0.05, roe_y3 0.1, price_to_book_y3 1.1, share_change 0.0 -> roe_y1 -0.15, roe_y3 0.05, price_to_book_y3 0.55, share_change 0.0 | The real worst 2-year fall is -75.9% (2021-11-24 -> 2022-10-24, the 2022 Florida hurricane and reinsurance crisis), not -27.8%. New Bad case: a major Florida hurricane gives a loss year (ROE -15%), returns stay low (5%) and the market prices the book at 0.55x | Bad price $121.59 -> $41.92; expected 9.3% -> 6.3%/yr; compounded 6.3% -> -2.8%/yr; buy below $163.03 -> $149.76; rating WATCH -> WATCH (a change away from BUY) |

## Audit 2026-11-26: ethics hold
| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | “HCI owns 83.6% of Exzeo; book value misprices the stake; sum…” → adds the incomplete ethics check | The skill requires separate SEC, FTC, CFPB and state attorney general searches; this name's ethics section has none of them | Blocks a BUY until done; rating unchanged (WATCH) |

## Ethics searches (2026-11-26, all required searches)
| Where (search words, date 2026-11-26) | Finding | Date | Deceptive practice? | Counts until |
|---|---|---|---|---|
| 10-Q Q3 2026 legal note (Note 19) | Ordinary litigation, examinations and inquiries; none material | 2026-11-05 | — | — |
| SEC (`"HCI Group" ... site:sec.gov ...`) | None | — | — | — |
| FTC (`"HCI Group OR TypTap" site:ftc.gov`) | None | — | — | — |
| CFPB (`"HCI Group OR TypTap" site:consumerfinance.gov`) | None | — | — | — |
| State attorneys general (`"HCI Group OR TypTap" "attorney general" settlement deceptive`) | None | — | — | — |
| Florida OIR (`"HCI Group" OR "Homeowners Choice" OR "TypTap" consent order OR fine OR penalty ...`) | **TypTap Insurance (HCI subsidiary): $150,000 consent order, 2025-08-18**, for Hurricane Ian and Idalia claims: in 27 cases it did not acknowledge claim communications within 14 days, and it left out required disclosures with preliminary or partial estimates ([OIR, 2025-09-02](https://floir.gov/home/2025/09/02/commissioner-yaworsky-penalizes-companies-over--2-million-due-to-misconduct-during-past-hurricanes); [WPTV](https://www.wptv.com/money/real-estate-news/american-coastal-typtap-sutton-national-fined-thousands-by-floridas-office-of-insurance-regulation)). Homeowners Choice: $10,000 in 2010 (reinsurance notice), long expired | 2025-08-18 | **Question for the user**: claims-handling violations, including disclosures left out; the coverage doesn't say TypTap misled anyone; the order couldn't be read | 2028-08-18 if it counts |
| FDA | Not applicable | — | — | — |

One regulator finding within 3 years; whether it counts is a question for the user.

| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | “HCI owns 83.6% of Exzeo; book value misprices the …” → “HCI owns 83.6% of Exzeo; book value misprices the …” | Ethics searches done | Rating unchanged (WATCH) |

## User decision (2026-11-26): not deceptive practice
The user decided that Florida OIR's $150,000 consent order against TypTap (2025-08-18) is **not** a deceptive-practice finding. The rule's precedent: claims-handling procedure violations (late acknowledgements, required disclosures left out) and GDPR legal-basis or transparency findings do not count unless the decision says the company misled people.

| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | ethics question → sum-of-parts check only | User decision | Rating unchanged (WATCH) |
