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

## Sum of parts (2026-11-27, `tools/sotp_check.py coverage/HCI`; inputs in `coverage/HCI/sotp.json`)

| Input | Value | Source |
|---|---|---|
| Exzeo shares owned | 75,000,000 of 89,715,825 outstanding (83.6%) at 2026-09-30 | HCI 10-Q filed 2026-11-05, 0001193125-26-449880, footnote_equity ("HCI Group, Inc. owned 75,000,000 of the 89,715,825 shares of Exzeo's outstanding common stock") |
| XZO close | $14.74 on 2026-11-27 (half-day session) | Massive grouped daily bar (`watchlist/prices/2026-11-27.csv`) |
| HCI close and shares | $185.13 on 2026-11-27; 12,437,958 shares at 2026-09-30 | Massive; MetricDuck period-end balance sheet |
| Consolidated cash | $743.5 million (insurance subsidiaries, Exzeo and parent together) | 10-Q, mda_liquidity |
| Revolving credit facility | $36.0 million outstanding (capacity $150.0 million, to 2030-11-05) | 10-Q, mda_liquidity |
| Promissory notes | $31,776 thousand principal (4.55%, 5.50%, 5.65%) | 10-Q, mda_liquidity |
| Holding-company (parent-only) cash and debt | MISSING: not disclosed in the 10-Q; no holding-company net cash is counted as separable (it stays in the stub) | 10-Q, mda_liquidity (no parent-only figures) |
| Tax basis of the Exzeo stake | MISSING: not disclosed in the 10-Q. Basis taken as 0, so the 21% tax (user brief) falls on the whole value: conservative; state tax not added | — |
| Exzeo total equity | $298,103 thousand at 2026-09-30 | XZO 10-Q, 0001193125-26-449861 |
| Segment pre-tax income, 9 months 2026 ($ thousands) | Insurance Operations 245,705; Exzeo 88,842; Reciprocal Exchange 18,379; Real Estate 923; Corporate/Other -10,465; eliminations -734; consolidated 342,650 | 10-Q, table_segment_reporting |
| Exzeo revenue from non-affiliates, 9 months 2026 | $17,296 thousand of $177,662 thousand: most of Exzeo's revenue is service fees from HCI's own insurers, already a cost in Insurance Operations | 10-Q, table_segment_reporting |

**Judgment (labelled):** Exzeo price band -25% / +25% around the close; holding-company discount 30% / 20% / 10% (XZO's 20-day trading was $4.3M, `master.csv`, against a $1.1bn stake: years of volume to sell); stub earnings = 9-month 2026 pre-tax income of Insurance Operations + Real Estate + Corporate/Other + eliminations, x 4/3 = $313.9M (est.: one season's run rate, not through-the-cycle; the reciprocal exchange is left out because its income is consolidated but may largely belong to its subscribers: not checked).

| Per case | Bear | Base | Bull |
|---|---|---|---|
| Exzeo stake, gross $M | 829.1 | 1,105.5 | 1,381.9 |
| After 21% tax $M | 655.0 | 873.3 | 1,091.7 |
| Holding-company discount | 30% | 20% | 10% |
| Separable value $M | 458.5 | 698.7 | 982.5 |
| Separable value per share | $36.86 | $56.17 | $78.99 |
| Implied stub value $M (market value 2,302.6M minus separable) | 1,844.1 | 1,604.0 | 1,320.1 |
| Implied stub per share | $148.27 | $128.96 | $106.14 |
| Implied stub multiple (pre-tax, 9M 2026 x 4/3, est.) | 5.9x | 5.1x | 4.2x |
| Market value backed by the stake | 19.9% | 30.3% | 42.7% |

Cross-checks (computed): Exzeo's equity attributable to HCI = 298.103 x 75/89.715825 = $249.21M, so core equity ex-Exzeo = 1,121.28 - 249.21 = $872.07M (equity attributable to HCI from the 2026-11-24 row above; goodwill inside Exzeo's equity not checked). Base-case stub $1,603.96M / $872.07M = 1.84x core equity. The base-case separable value exceeds the stake's carrying value by 698.68 - 249.21 = $449.47M = $36.14 per share, so book value understates HCI by about that much after tax and discount (book per share adjusted for it: $126.29; price / adjusted book 1.47x).

## Hold cleared (2026-11-28, user decision)
The sum-of-parts check that `hold_reason` named is done (section above; `coverage/HCI/sotp.json`, `python3 tools/sotp_check.py coverage/HCI`). The user decided on 2026-11-28 to clear the hold. No scenario, chance, multiple or other input changed, so buy-below, trim-above and every scenario price are unchanged; the engine still rates HCI WATCH on the price gates (2 and 3), and no price opens a buy window under the strict Gate 4. Update report: `report-2026-11-28.md`.

| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-28 | `hold_reason` | “HCI owns 83.6% of Exzeo; book value misprices the stake; sum-of-parts check not done” → removed | Sum of parts measured 2026-11-27 (stub $128.96 a share, 5.1x pre-tax, base case); user decision | Gate 6 passes; rating unchanged (WATCH on Gates 2 and 3; no buy window) |
