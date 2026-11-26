# ACGL: first-pass sources (2026-11-25)

**First pass for ranking, not a full valuation-3y report.** Missing before any rating can be trusted:
- ~~a classification of the $5M New York penalty~~ (resolved 2026-11-26: 2019, expired);
- ~~full ethics searches~~ (done 2026-11-26: no finding within 3 years);
- a catastrophe-loss history for the Bad case;
- evidence on reinsurance pricing.

## Inputs
| Figure | Value | Source |
|---|---|---|
| Price | $109.69, close 2026-11-24 | Massive grouped daily bar |
| Total equity / preferred / goodwill and intangibles (2026-09-30) | $22.992bn / $0.830bn / $1.133bn | [10-Q Q3 2026](https://www.sec.gov/Archives/edgar/data/947484/000094748426000152/acgl-20260930.htm) (XBRL `PreferredStockValue`, `IntangibleAssetsNetIncludingGoodwill`) |
| Shares | 325.525336M | same |
| Tangible book per share | $64.60 | computed: (22.992 − 0.830 − 1.133) ÷ 0.325525336; price ÷ tangible book 1.70x |
| Net income TTM | $4.377bn (1.035 + 1.057 + 1.047 + 1.238) | 10-Qs / 10-K |
| ROE on tangible common equity, TTM | 20.3% | computed: (4.377 − 0.04 preferred dividends, estimate) ÷ average tangible common equity 21.325 |
| ROE (total equity) FY2020–2025 | 11.4%, 16.2%, 11.2%, 28.4%, 22.0%, 19.5% (average 18.1%) | MetricDuck `roe` FY |
| Price ÷ book at year-ends FY2018–2025 | 1.14, 1.51, 1.12, 1.24, 1.80, 1.51, 1.67, 1.42 | MetricDuck `pb_ratio`; × 1.093 (total ÷ tangible common) ≈ 1.22–1.97x tangible book (estimate) |
| Buybacks | $3.382bn in 9 months of 2026; shares −9.3% since 2025-12-31 (359.0M → 325.5M) | 10-Q Q3 2026 |
| Dividends | none regular; $1.9bn special shown for FY2024 and FY2025 (may be one payment); payout set to 0, returns as buybacks | MetricDuck `dividends_paid` |
| Worst 2-year fall, 5 years | −26.24%: $114.86 (2024-10-04) → $84.72 (2025-10-28) | MetricDuck/IEX closes 2021-11-24 → 2024-11-29 and Massive 2024-11-25 → 2026-11-24 (lowest close in the Massive window is 84.72) |

## Scenarios (judgment)
| | Chance | ROE y1 → y3 | Price ÷ tangible book y3 | Shares / yr | Story |
|---|---|---|---|---|---|
| Bad | 20% | 2% → 8% | 1.00 | 0% | Large catastrophe year plus a soft market. Below the 8-year low of ~1.22x |
| Weak | 25% | 14% → 11% | 1.35 | −4% | Soft market |
| Expected | 40% | 18% → 14% | 1.55 | −6% | ROE keeps drifting down from its 2023–24 peak |
| Strong | 15% | 20% → 18% | 1.80 | −7% | Hard market lasts |

## Changes after the first run
| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-25 | `worst_drawdown_2y` | −0.159 → −0.2624 | Data error: the first value used only Massive's 2 years, which miss the 2024-10-04 high. The 5-year check found the deeper fall | — |
| 2026-11-25 | Bad `roe_y1`, `roe_y3`, `price_to_book_y3` | 0.05, 0.10, 1.10 → 0.02, 0.08, 1.00 | The Bad case (−20%) was no longer as bad as the real fall (−26%). Changed away from a BUY | Bad $88.23 → $74.72; expected 5.0% → 4.3%/yr; buy below $83.57 → $81.79; WATCH both times |
| 2026-11-25 | `hold_reason` | first-pass note → also the unclassified NY penalty | Ethics search found an undated $5,000,000 penalty against Arch Insurance Company (NY) on Violation Tracker; the page could not be fetched. The only DFS order found is Jan 2019 ($1M fine plus rebates, loss-ratio shortfall; older than 3 years) | — |
| 2026-11-26 | `hold_reason` | unchanged | Extended web search found no record of the $5,000,000 penalty; the source pages could not be fetched | — |

## Ethics (partial)
| Where | Finding | Date | Deceptive? |
|---|---|---|---|
| 10-K FY2025 legal proceedings | No material litigation | 2026-02-26 | — |
| CFPB (`"Arch Capital" OR "Arch Mortgage Insurance" site:consumerfinance.gov enforcement`) | None found | — | — |
| Web (`"Arch Capital Group" SEC OR FTC OR "attorney general" OR "insurance commissioner" ...`) | Texas workers' comp consent orders vs Arch Insurance Co. (2026-01-07) and Arch Indemnity (2026-07-01): late action on medical-bill requests | 2026 | No (claims-handling timeliness) |
| Violation Tracker | $5,000,000 penalty, Arch Insurance Company (NY): **resolved 2026-11-26** (row below) | 2019 | No longer counts |
| Web search 2026-11-26 (`"Arch Insurance Company" New York "$5 million" penalty settlement`, extended) | No record of a $5,000,000 penalty against Arch Insurance Company in New York. The only NY action found is the Jan 2019 DFS order ([Insurance Journal](https://www.insurancejournal.com/news/east/2019/01/11/514506.htm)). Violation Tracker, the DFS enforcement list and the DFS site could not be fetched from this session | — | **Still not classified: question for the user.** An unread record can't be cleared |
| NY DFS | Jan 2019 consent order: $1M fine and rebates to volunteer firefighter companies (loss-ratio shortfall) | 2019 | No; older than 3 years |

## 5-year drawdown check (2026-11-26)
Re-checked 2026-11-26 in two contiguous MetricDuck windows (2021-11-24..2023-05-31, 2023-06-01..2024-11-27; 18 months each so the reply cannot drop the oldest rows): the worst earlier fall is −16.6% ($49.96 on 2022-04-20 → $41.665 on 2022-09-26); −26.24% stands. Window extremes in `watchlist/drawdowns/ACGL.csv`.

| Date | Field | Old → new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | `hold_reason` | “Ethics not cleared: an undated $5,000,000 penalty …” → “First pass only (full report not built). Ethics: t…” | Ethics searches done | Rating unchanged (WATCH) |

## Ethics searches (2026-11-26, all required searches)
| Where (search words, date 2026-11-26) | Finding | Date | Deceptive practice? | Counts until |
|---|---|---|---|---|
| Violation Tracker, via web search (`violationtracker "Arch Insurance Company" New York penalty`, extended) | The $5,000,000 record is a **2019** NY DFS insurance penalty against Arch Insurance Company. DFS lists a 2019-01-10 consent order for the same company (firefighter policies: $1M fine plus rebates on a $5.3M loss-ratio shortfall; the $5M is most likely fine plus rebates, an inference). ([Violation Tracker parent page](https://violationtracker.goodjobsfirst.org/parent/arch-capital); [DFS enforcement list](https://www.dfs.ny.gov/industry_guidance/enforcement_actions_Insurance); [Insurance Journal](https://www.insurancejournal.com/news/east/2019/01/11/514506.htm)) | 2019-01-10 | Older than 3 years either way | 2022-01-10 (expired) |
| SEC (`"Arch Capital" OR "Arch Insurance" site:sec.gov litigation OR "administrative proceeding"`) | None; filings say no material litigation | — | — | — |
| FTC (`... site:ftc.gov`) | None | — | — | — |
| State attorneys general (`... "attorney general" settlement deceptive`) | None. A 2004 NY attorney general subpoena (no action found); small state insurance-department fines (Connecticut 2022, $6,500; Washington 2011; Texas 2016, 2026: claims-timing orders) | — | No: filing and timing violations | — |
| CFPB | None (earlier row) | — | — | — |

No finding of deceptive practice within 3 years. ACGL stays on hold only as a first pass.
