# EVER: sources (as of 2026-11-25)

Filings are SEC (via MetricDuck, linked). Prices: Massive daily bars (2024-11-25 → 2026-11-24) and MetricDuck/IEX end-of-day closes (2021-11-24 → 2024-11-29). "Issuer-published" = EverQuote's own release or call, a claim, not a filed figure. $M unless stated.

## Price and trading
| Figure | Value | Source |
|---|---|---|
| Price | $27.53, close 2026-11-24 | Massive grouped daily bar 2026-11-24 (MetricDuck agrees to the cent is not checked; MSFT's two feeds differed by $0.02) |
| Shares outstanding | 35.472131M at 2026-09-30 | [10-Q Q3 2026](https://www.sec.gov/Archives/edgar/data/1640428/000119312526445464/ever-20260930.htm) |
| Market value | 976.55 | computed: 35.472131 × 27.53 |
| Cash and equivalents | 229.07 | 10-Q Q3 2026; no debt (total debt 0) |
| Enterprise value | 747.48 | computed: 976.55 − 229.07 |
| 20-day average trading | 22.07 a day (2026-10-28 to 2026-11-24) | Massive, volume × VWAP |
| 20-day price change | +28.2% ($21.47 on 2026-10-27 → $27.53) | Massive. **Cause:** Q3 results released 2026-11-02 after the close; next day +19.9% ($24.27 → $29.11) on 1.966M shares, 3.6x the prior 20-day average of 0.547M shares (Massive SQL) |
| Worst 2-year fall, Massive (2 years) | −51.97%: $29.71 (2025-03-25) → $14.27 (2026-02-18) | Massive SQL over 501 daily closes. Cause of the Feb 2026 leg: 2026-02-11 −10.9% intraday after competitor Insurify launched an AI shopping tool ("fears of industry disruption", [StockStory via newportvermontdailyexpress](https://business.newportvermontdailyexpress.com/newportvermontdailyexpress/article/stockstory-2026-1-20-teladoc-and-everquote-shares-plummet-what-you-need-to-know), [Finviz](https://finviz.com/news/307890/why-everquote-ever-stock-is-down-today)) |
| **Worst 2-year fall, 5 years** | **−69.49%: $18.16 (2023-01-19) → $5.54 (2023-08-25)** | MetricDuck `get_stock_price` 2021-11-24 → 2024-11-29 (775 + 82 closes, IEX). Highest close 2021-11-24 → 2023-08-25 is $18.16; lowest close within 2 years after it is $5.54. Cause: carriers cut advertising in 2023; quarterly revenue fell from 109.22 (Q1 2023) to 55.01 (Q3 2023) |

`prices.csv` holds the closes these figures use (not the full series: the 2021–2024 closes came from MetricDuck, which a script can't read; see lessons).

## Allowed universe
| Check | Value | Result |
|---|---|---|
| Sector | Online insurance marketplace (P&C insurance advertising); MetricDuck sector TECH | growth: allowed. Not a banned category |
| Revenue TTM to 2024-09-30 / 2025-09-30 / 2026-09-30 | 408.440 / 644.656 / 799.335 | sum of quarters, [`get_metric_history revenues Q`](https://www.sec.gov/Archives/edgar/data/1640428/000119312526445464/ever-20260930.htm) |
| TTM growth, last two years | +57.8% / +24.0% | passes the 15% rule |
| Market value | 976.55 | passes $500M |
| 20-day trading | 22.07 a day | passes $5M |
| Goodwill | 21.501, flat for 4 quarters | no acquired growth |

## Free cash flow after stock pay, fully taxed (TTM Q4 2025 – Q3 2026)
Why not the reported cash flow: EverQuote is using up its tax-loss carryforwards. Federal NOLs were only **52.9** at 2025-12-31 ([10-K FY2025](https://www.sec.gov/Archives/edgar/data/1640428/000119312526066957/ever-20251231.htm)), and 2026 pre-tax profit (73.991 in 9 months) uses them up. Q1–Q3 2026 operating cash flow includes **12.949** of deferred (booked, not paid) tax (4.084 + 3.934 + 4.931). From 2027 tax is paid in cash.

| Line | Value | Source |
|---|---|---|
| Operating income TTM (18.631 + 70.835) | 89.466 | 10-K FY2025 (Q4 derived), [8-K Q3 2026](https://www.sec.gov/Archives/edgar/data/1640428/000119312526443633/ever-20261102.htm). Stock pay is already an expense in it |
| Add back one-off vendor-contract termination (Q3 2026) | +4.0 | 8-K Q3 2026 footnote (1): $15.5M commitment ended for a $4.0M payment |
| Tax at the 9-month 2026 effective rate | 24.30% (17.980 ÷ 73.991) | 8-K Q3 2026 income statement |
| After-tax operating profit | 70.754 | computed: 93.466 × (1 − 0.2430) |
| + Depreciation (0.861 + 2.744) | +3.605 | cash-flow statements |
| − Capex (1.161 + 1.535 + 1.567 + 1.830) | −6.093 | cash-flow statements |
| **FCF after stock pay, fully taxed (fcf0)** | **68.266** | computed; **8.54%** of revenue 799.335 |
| Interest income (excluded; cash is in net debt) | 3.235 in 9 months 2026 | 8-K Q3 2026 |
| For comparison: reported OCF − capex − stock pay | 92.347 (121.414 − 6.093 − 22.974) | the screen's figure; higher because tax is not yet paid in cash |

Estimate: working capital is ignored (receivables 79.945 and payables 83.595 roughly offset).

FCF after stock pay ÷ enterprise value: 9.13% (68.266 ÷ 747.48); EV ÷ FCF after stock pay = 10.95x.

## History (FY, $M)
| | FY2022 | FY2023 | FY2024 | FY2025 | TTM Q3 2026 |
|---|---|---|---|---|---|
| Revenue | 404.127 | 287.921 | 500.190 | 692.521 | 799.335 |
| Growth | — | −28.8% | +73.7% | +38.5% | +24.0% |
| Operating margin | −6.1% | −18.1% | 6.3% | 8.4% | 11.2% (11.7% before the one-off) |
| Operating cash flow | −15.791 | −2.828 | 66.566 | 95.381 | 121.414 |
| Stock pay | 28.986 | 24.096 | 20.614 | 24.299 | 22.974 |
| OCF − capex − stock pay (not taxed) | −49.067 | −30.764 | 41.838 | 66.025 | 92.347 |

Source: [10-K FY2025](https://www.sec.gov/Archives/edgar/data/1640428/000119312526066957/ever-20251231.htm), [10-K FY2024](https://www.sec.gov/Archives/edgar/data/1640428/000095017025026724/ever-20241231.htm), [10-K FY2023](https://www.sec.gov/Archives/edgar/data/1640428/000095017024021082/ever-20231231.htm), [10-K FY2022](https://www.sec.gov/Archives/edgar/data/1640428/000095017023004649/ever-20221231.htm) via MetricDuck `get_financials`.

## Guidance (Issuer-published, 8-K 2026-11-02)
- Q4 2026 revenue **213.0–223.0** (+9.1% to +14.2% on Q4 2025's 195.320; midpoint +11.6%). Adjusted EBITDA 29.0–32.0 (Q3: 35.451). Variable marketing dollars 57.0–60.0.
- "Carriers continue to maintain strong underwriting profitability and an appetite for growth" (CEO). New $50M buyback.
- Q3 2026: revenue 218.077 (+25.4%); auto 190.389 (+20.8%), home and renters 27.688 (+70.0%).

## Multiples (EV ÷ FCF after stock pay, fully taxed: our basis)
| Company / time | Headline (MetricDuck `ev_fcf`) | Our basis | How converted |
|---|---|---|---|
| EVER today | 6.48x (TTM, 2026-11-24) | 10.95x | 6.48 × 115.321 ÷ 68.266 (factor 1.689) |
| EVER quarter-ends 2024 Q1 → 2026 Q3 | 3.1x–15.4x | about 5x–26x | same factor; estimate (the factor changed over time as taxes and stock pay changed) |
| QNST today | — | 10.59x | (1,060 + 70 − 141.51) ÷ (132.58 − 39.207); screen data 2026-11-23/24; not taxed-adjusted (estimate) |
| MAX today | — | not meaningful | FCF after stock pay 22.8 on EV ~956 |

## Scenario build sheet (written before the first engine run)
Margin = after-tax operating margin + depreciation − capex (net −0.31% of revenue today). Today: operating margin 11.7% before the one-off → 8.85% after 24.3% tax → 8.54%.

| Scenario | Chance | Story | Growth y1 → y3 | Year-3 margin (arithmetic) | Multiple | Shares / yr |
|---|---|---|---|---|---|---|
| **Bad** | 20% | A 2023 repeat plus AI. Carriers' underwriting profit turns and they cut ad budgets (FY2023 revenue −28.8%; Q3 2023 half of Q1 2023), and AI shopping agents (Insurify, Feb 2026) take part of the traffic for good. Revenue stays down | −30% → −10% | 0.5%: break-even (operating margin ~1% × 0.757 − 0.31% capex net ≈ 0.5%). Milder than 2023 (−10.7% of revenue); EverQuote cut costs to break even within a year then | 8x | 0% |
| **Weak** | 25% | Carrier spend flattens after the 2025–26 boom; AI agents take some share | +5% → 0% | 6.0%: operating margin ~8.3% (FY2025 level) × 0.757 − 0.31% | 8x | 0% |
| **Expected** | 40% | Growth slows as guided (Q4 +9–14%) and keeps slowing; modest operating leverage | +12% → +8% | 9.0%: operating margin ~12.3% × 0.757 − 0.31% | 11x (today, on our basis) | −1% (buyback at 2026's pace: shares 36.246 → 35.472 in 9 months) |
| **Strong** | 15% | Carrier profitability lasts, home and renters keeps compounding, AI tools help EverQuote rather than replace it | +18% → +12% | 11.0%: operating margin ~15% × 0.757 − 0.31% | 14x | −1.5% |

Checks: the Bad case has revenue and margin falling together, as in 2023. Expected growth year 1 (+12%) sits inside the Q4 guide (+9% to +14%). Chances and multiples are judgment.

## Next event
| Event | Date | Basis |
|---|---|---|
| Q4 2026 results | ~2027-02-22 (est.) | last year's Q4 8-K filed 2026-02-23 (`list_filings 8-K-earnings`, accession 0001193125-26-063953) + 1 year. 90 days after the price date, so no implied move needed yet; measure by 2027-01-23 |

## Earnings history (diluted EPS, quarterly)
Q4 2025 includes a deferred-tax valuation-allowance release (FY2025 deferred taxes −38.428 in cash flow), so its EPS (1.54) is a one-off. 2026 quarters: 0.51, 0.53, 0.49 (8-K Q3 2026 / 10-Qs).

## Ethics (searched 2026-11-25)
| Where (search words) | Finding | Date | Deceptive practice? | Counts until |
|---|---|---|---|---|
| 10-Q Q3 2026 Note 8 (legal and contingencies) | No pending matter named; no regulator named | 2026-11-03 | — | — |
| 10-K FY2025 risk factors | Names FTC, FCC, state attorneys general, UK GDPR (Northern Ireland staff) as rule-setters; no action against EverQuote | 2026-02-24 | — | — |
| SEC (web: `"EverQuote" site:sec.gov litigation OR "administrative proceeding"`) | No SEC action. Private IPO class action settled for $4.8M (2020); 2025 dispute with sellers of businesses bought in 2021 ($8.2M accrual) | 2020, 2025 | No (private suits, not regulator findings; 2020 is older than 3 years) | — |
| FTC (web: `"EverQuote" site:ftc.gov`) | None against EverQuote. FTC settled with competitors Assurance IQ and MediaAlpha ($145M, misleading health-insurance shoppers), Aug 2025 | 2025 | Not EverQuote | — |
| CFPB (web: `"EverQuote" site:consumerfinance.gov enforcement`) | None | — | — | — |
| State attorneys general (web: `"EverQuote" "attorney general" settlement deceptive`) | No settlement found. 2018 Washington AG forwarded a consumer complaint (informal); a Kentucky AG copy on a compliance apology (undated) | — | No (complaint referrals, not findings) | — |
| FDA | Not applicable | — | — | — |
| Short-seller allegation | [The Bear Cave, "Problems at EverQuote"](https://thebearcave.substack.com/p/problems-at-everquote-ever) (paywalled; date not found): spam calls after using EverQuote sites, complaints to state AGs | unknown | Allegation, not a finding | — |

Result: no regulator finding of deceptive practice in the last 3 years. Not a `hold_reason`.

## 5-year drawdown check (2026-11-26)
Re-checked 2026-11-26 in two contiguous MetricDuck windows (2021-11-24..2023-05-31, 2023-06-01..2024-11-27): −69.49% ($18.16 on 2023-01-19 → $5.54 on 2023-08-25) stands. Window extremes in `watchlist/drawdowns/EVER.csv`.

## Bear Cave short report (filled 2026-11-26)
| Item | Value | Source |
|---|---|---|
| Report | "Problems at EverQuote (EVER)", The Bear Cave (Edwin Dorsey) | [Substack](https://thebearcave.substack.com/p/problems-at-everquote-ever) |
| Date | **Not shown in search results; the page can't be fetched from here.** It is most likely from 2020 (an inference: it says ad prices may rebound "post-coronavirus", and the newsletter began in 2020) | — |
| Allegations | EverQuote runs 100+ lead-generation sites under other brands, disclosed only in its latest 10-K at the time; consumers rarely get actual quotes and are referred on; spam calls after using its sites (citing online and state attorney general complaints); 1.1-star SiteJabber average | search summary of the page |
| Regulator action | None alleged (complaints filed with attorneys general are not findings) | — |
| Short position | The Bear Cave states its author does not take positions against companies it profiles | [About](https://thebearcave.substack.com/about) |

The report is about 6 years old and names no regulator finding: it doesn't change the model.
