# MSFT: sources (as of 2026-11-25)

Filings are SEC (via MetricDuck, linked). Prices are Massive daily bars. "Issuer-published" = Microsoft's own earnings-call transcript, a claim, not a filed figure.

## Price and trading
| Figure | Value | Source |
|---|---|---|
| Price | $496.13, close 2026-11-24 | Massive daily bars (`prices.csv`) |
| Shares outstanding | 7,427M at 2026-09-30 | [10-Q Q1 FY27](https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm) |
| Market value | $3,684.8bn | computed: 7,427M × $496.13 |
| 20-day average trading | $16,041.7M a day (2026-10-28 to 2026-11-24) | Massive, volume × VWAP |
| 20-day price change | −6.6% ($531.33 → $496.13) | `prices.csv` |
| Worst fall, 2 years of data | −34.91%: $542.07 (2025-10-28) → $352.83 (2026-06-25) | `prices.csv`. **Only 2 years available**: Massive returned bars from 2024-11-25 for a 5-year request (plan limit) |

## Growth (allowed-universe check)
| Figure | Value | Source |
|---|---|---|
| Revenue FY2023 / FY2024 / FY2025 / FY2026 | $211.915bn / $245.122bn / $281.724bn / $331.839bn | 10-Ks ([FY26](https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/msft-20260630.htm)) |
| Growth FY2024 / FY2025 / FY2026 | +15.7% / **+14.9%** / +17.8% | computed |
| Revenue TTM to 2024-09-30 / 2025-09-30 / 2026-09-30 | $254.190bn / $293.812bn / **$346.445bn** | MetricDuck TTM, filing-linked |
| TTM growth, last two years | +15.6% / +17.9% | computed. Passes the 15% rule on a trailing basis; FY2025 alone misses by 0.07 points (see lessons) |
| Goodwill | $119.62bn → $119.65bn over the last 4 quarters | 10-Qs: no acquired growth |

## Free cash flow after stock pay (TTM to 2026-09-30)
| Line | $bn | Source |
|---|---|---|
| Operating cash flow (Q2 FY26 to Q1 FY27: 35.758 + 46.679 + 55.441 + 58.000) | 195.878 | 10-Qs / 10-K |
| Cash capex, property and equipment (29.876 + 30.876 + 35.802 + 39.367) | −135.921 | same |
| New finance-lease assets (FY26 24.608 − Q1 FY26 9.147 + Q1 FY27 5.192) | −20.653 | XBRL `RightOfUseAssetObtainedInExchangeForFinanceLeaseLiability` |
| Stock pay | −12.556 | `get_metric_history stock_comp` TTM |
| **FCF after stock pay** | **26.748** | computed; 7.7% of revenue |
| Interest on cash | not stripped | Issuer-published: "interest income will be more than offset by interest expense, which includes the interest payments related to datacenter finance leases" (call, 2026-10-28). Net interest ≈ 0. Interest income itself: `MISSING` (no XBRL fact found) |

Why finance leases are capex here: Microsoft leases much of its data-center capacity. Management says "we recognize the full principal value of finance leases in capex at the time of lease commencement", with $7.4bn in Q1 (Issuer-published). XBRL shows $5.192bn of new finance-lease assets in Q1; the filed figure is used.

## History of FCF after stock pay (share of revenue)
OCF and cash capex: MetricDuck `get_financials` cash flow, FY `raw_data` (10-Ks).

| FY | Operating cash flow | Cash capex | FCF (OCF − cash capex) | Stock pay | New finance-lease assets | After stock pay ($bn) | After stock pay and leases |
|---|---|---|---|---|---|---|---|
| 2023 | 87.582 | 28.107 | 59.475 | 9.611 | not pulled | 49.864 | 23.5% (before leases) |
| 2024 | 118.548 | 44.477 | 74.071 | 10.734 | not pulled | 63.337 | 25.8% (before leases) |
| 2025 | 136.162 | 64.551 | 71.611 | 11.974 | 20.511 | 39.126 | 13.9% |
| 2026 | 182.935 | 115.948 | 66.987 | 12.405 | 24.608 | 29.974 | 9.0% |
| TTM Q1 FY27 | 195.878 | 135.921 | 59.957 | 12.556 | 20.653 | 26.748 | 7.7% |

## Scenario build sheet (TTM shares of revenue $346.445bn; computed)
A year-3 margin = operating cash flow − cash capex − new finance leases − stock pay, all as shares of revenue.

| Line | TTM | Bad | Weak | Expected | Strong |
|---|---|---|---|---|---|
| Operating cash flow | 56.5% (195.878 ÷ 346.445) | 56.5% | 56.5% | 56.5% | 56.5% |
| Stock pay | 3.6% (12.556 ÷ 346.445) | 3.6% | 3.6% | 3.6% | 3.6% |
| Capex + new finance leases | 45.2% ((135.921 + 20.653) ÷ 346.445) | 38.9% (capex cut) | 40.9% | 36.9% | 30.9% |
| **Year-3 margin** | 7.7% | **14%** | **12%** | **16%** | **22%** |

Written after the first run (see the change log below); the skill now asks for this sheet before the first run.

## Changes to inputs after the first engine run
| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-25 | Bad `margin_y3`, `multiple_y3` | 0.07, 24x → 0.14, 22x | The old Bad case had demand falling but capex still at its peak share of revenue. If AI demand disappoints, capex is cut, so cash margin recovers while the market pays less. Changed for internal consistency, not to move the rating: Bad price $106.52 → $197.88, expected −12.3%/yr → −10.7%/yr, buy below $220.18 → $232.19; WATCH both times | Bad is still worse than the real worst fall (−60% vs −34.9%) |
| 2026-11-26 | `hold_reason` | "not classified" → the question for the user, with the evidence | Ethics evidence gathered from summaries; the decision itself could not be read | Rating unchanged (WATCH); the price gates fail on their own |

## Margin test (engine runs, Expected path, growth and 32x held; computed 2026-11-25)
| Expected `margin_y3` | 16% | 20% | 24% | 26% | 30.7% |
|---|---|---|---|---|---|
| Expected path return / yr | −7.6% | −0.4% | +5.9% | +8.7% | +15.0% (engine: margin needed) |

At 16% margin the multiple needed for 15%/yr is 63.0x (engine).

EV / FCF at fiscal year-ends: FY2021 35.0x, FY2022 28.6x, FY2023 41.5x, FY2024 44.5x, FY2025 50.9x, FY2026 40.8x (MetricDuck `ev_fcf`, headline FCF, not after stock pay).

Same multiples on our basis (after stock pay, before leases), computed as `ev_fcf` × headline FCF ÷ (headline FCF − stock pay), assuming MetricDuck's FCF is OCF − cash capex (estimate):

| FY | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|
| EV / FCF after stock pay | 49.5x (41.5 × 59.475 ÷ 49.864) | 52.0x (44.5 × 74.071 ÷ 63.337) | 61.1x (50.9 × 71.611 ÷ 59.637) | 50.1x (40.8 × 66.987 ÷ 54.582) |

Subtracting leases too would make these higher still. Our year-3 multiples (22–36x) are below this history: a judgment that the market will pay less for a capital-heavy Microsoft than for the old capital-light one. The first report draft called them "generous" by comparing across bases; corrected 2026-11-25.

## Balance sheet (2026-09-30)
| Figure | $bn | Source |
|---|---|---|
| Debt | 35.481 | 10-Q Q1 FY27 |
| Finance-lease liability | 70.973 | XBRL `FinanceLeaseLiability` |
| Cash and short-term investments | 64.509 | MetricDuck `cash_st_invs` |
| **Net debt (incl. finance leases)** | **41.945** | computed |
| Enterprise value | 3,726.7 | computed: market value 3,684.758 + net debt 41.945 |
| FCF after stock pay ÷ enterprise value | 0.72% | computed: 26.748 ÷ 3,726.7 |
| Finance leases signed, not yet started | 364.6 | XBRL `UnrecordedUnconditionalPurchaseObligationBalanceSheetAmount` (Finance Lease) |

## Guidance and outlook (Issuer-published, call 2026-10-28)
- Q2 FY27 revenue $96.0–97.1bn (+18–19%); Azure +49–50% constant currency; COGS +26–27%.
- Capex over $50bn in Q2, about **$170bn for calendar 2026**, accelerating in the second half of FY27.
- "We expect to continue to remain free cash flow positive in FY27 ... we will access additional sources of funding when we believe it is attractive."
- Q1 FY27: revenue $92.3bn (+19%), Microsoft Cloud $63.9bn (+30%), commercial RPO $677bn (+73%) ([8-K release](https://www.sec.gov/Archives/edgar/data/789019/000119312526436122/msft-20261028.htm)).

## Earnings history
Diluted EPS, 12 quarters (Q2 FY24 to Q1 FY27): 2.93, 2.94, 2.95, 3.30, 3.23, 3.46, 3.65, 3.72, 5.16, 4.27, 4.81, 4.92 (10-Qs/10-Ks). `engine.earnings.surprise_score` = 2.14. GAAP EPS includes gains and losses on the OpenAI investment (Q1 FY26: −$0.41; Q1 FY27: +$0.03, per the 8-K), so the score is noisy.

## Next event
| Event | Date | Basis |
|---|---|---|
| Q2 FY27 results | ~2027-01-27 (est.) | last year's Q2 earnings 8-K filed 2026-01-28 ([list_filings](https://www.sec.gov/Archives/edgar/data/789019/000119312526027207/msft-20251231.htm)); 64 days after the price date, so no implied move is required yet |

## Ethics
| Where | Finding | Date | Counts until |
|---|---|---|---|
| FTC (web search) | U.S. v. Microsoft (Xbox, children's data, COPPA): $20M civil penalty ([Fortune](https://fortune.com/2023/06/06/microsoft-pay-20-million-settle-ftc-charges-illegally-collected-kids-data/)) | June 2023 | A COPPA violation, not a deceptive-practice charge; over 3 years old either way |
| 10-Q Note 13 | Irish Data Protection Commission final decision against LinkedIn for GDPR violations in targeted advertising; under appeal | October 2024 | 2027-10 if it counts. **Not yet classified** as deceptive practice or not → `hold_reason` |
| Web search 2026-11-26 (`DPC LinkedIn decision 2024 fairness principle transparency ...`) | Decision IN-18-08-3, notified 2024-10-22, €310M in total. Infringements reported: Article 6 (no valid legal basis: consent for third-party data not "sufficiently informed"; legitimate interests and contract necessity rejected for first-party data); Articles 13 and 14 (users not given clear information about the legal bases); Article 5(1)(a) fairness principle (no separate fine). No summary found says LinkedIn misled users or made false statements. Sources: [DPC press release](https://www.dataprotection.ie/en/news-media/press-releases/irish-data-protection-commission-fines-linkedin-ireland-eu310-million), [Hunton](https://www.hunton.com/privacy-and-information-security-law/irish-regulator-fines-linkedin-310-million-euros-for-gdpr-violations), [Pinsent Masons](https://www.pinsentmasons.com/out-law/news/irish-data-protection-fines-linkedin-310-million), [RPC](https://rpclegal.com/snapshots/data-protection/winter-2024/irish-dpc-fines-linkedin-310m-for-behavioural-analysis-and-targeted-advertising-breaches) | 2024-10-22 | **Question for the user.** On the summaries it is a privacy finding (rule: not deceptive unless the decision says the company misled people). The decision text ([summary PDF](https://dataprotection.ie/sites/default/files/uploads/2024-12/LinkedIn-Decision-Summary-IN-18-08-3-EN.pdf), [full decision](https://dataprotection.ie/sites/default/files/uploads/2024-12/LinkedIn-Final-Decision-IN-18-08-3-Redacted.pdf)) could not be fetched from this session, and the fairness finding is close to the line, so the skill rule leaves the call to the user. Counts until 2027-10-22 if it counts |
| 10-Q Note 13 | Accrued legal liabilities $582M; reasonably possible further losses ~$400M | 2026-09-30 | — |
| Not searched | SEC, CFPB and state actions individually | — | `MISSING` |

## 5-year drawdown (2026-11-26)
Worst 2-year fall -37.40% since 2021-11-24: key closes in `prices.csv` (MetricDuck/IEX before 2024-11-26, Massive after); `python3 tools/drawdown.py coverage/MSFT/prices.csv` reproduces it. The Bad case was already at least this bad; no scenario changed.

## Audit 2026-11-26: ethics hold
| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | “Ethics question for the user: is the Irish DPC's October 202…” → adds the incomplete ethics check | The skill requires separate SEC, FTC, CFPB and state attorney general searches; this name's ethics section has none of them | Blocks a BUY until done; rating unchanged (WATCH) |

## Ethics searches (2026-11-26, all required searches)
| Where (search words, date 2026-11-26) | Finding | Date | Deceptive practice? | Counts until |
|---|---|---|---|---|
| SEC (`Microsoft SEC settlement OR "administrative proceeding" OR cease-and-desist 2023 ...`) | None since 2019 (a 2019 bribery books-and-records order, long expired) | 2019 | — | — |
| CFPB (`"Microsoft" site:consumerfinance.gov enforcement`) | None | — | — | — |
| State attorneys general (`Microsoft "attorney general" settlement deceptive 2024 ...`) | None. Florida's attorney general sent a demand letter (Nov 2025): not a finding | — | — | — |
| Australia's ACCC (found in the attorney general search) | **Lawsuit, not yet decided**: the ACCC alleges Microsoft misled about 2.7 million Australians about Microsoft 365 plans after adding Copilot (filed late 2025; no outcome found) ([ACCC](https://www.accc.gov.au/media-release/microsoft-in-court-for-allegedly-misleading-millions-of-australians-over-microsoft-365-subscriptions)) | 2025 | Not yet: a charge, not a finding. **Watch**: a court finding or admission would count for 3 years | — |
| UK CMA | Consumer-law investigation of Microsoft 365 subscription changes opened 2026-07-27; no finding | 2026 | Not yet | — |
| FTC (earlier row) | Xbox children's-privacy order: DOJ/FTC announced 2023-06-05 | 2023-06-05 | Expired 2026-06-05 either way | — |

The LinkedIn question (above) is still open, and the ACCC case is the one to watch.

| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | “Ethics question for the user: is the Irish DPC's O…” → “Ethics question for the user: is the Irish DPC's O…” | Ethics searches done | Rating unchanged (WATCH) |

## User decision (2026-11-26): not deceptive practice
The user decided that the Irish DPC's October 2024 GDPR decision against LinkedIn is **not** a deceptive-practice finding. The rule's precedent: claims-handling procedure violations (late acknowledgements, required disclosures left out) and GDPR legal-basis or transparency findings do not count unless the decision says the company misled people.

| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | ethics question → removed | User decision | Rating unchanged (WATCH); still watch the ACCC case in Australia |
