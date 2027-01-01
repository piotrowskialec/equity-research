# Lessons learned

Mistakes made, or nearly made, while doing the work, and the rule that prevents each one. The **standing rules** below are the digest: read them before any screen, data pull, valuation or event score. The dated logs underneath are the evidence behind each rule. At the end of every session, add a dated log entry and, if it changes how work is done, update the digest and the agent or skill that does that work.

## Standing rules (digest, updated 2026-12-02)

**v3 (2026-12-02, user brief): one goal, find undervalued companies and measure fair value against the market price.** The rules below were written for the earlier buy/watch system. Still in force: sources and evidence (1, 2, 4), screening on owner FCF and tangible-book returns (6, 7, 10), every valuation-input rule (12, 15, 16a, 19, 20, 21, 22, 25, 34, 61), ethics and eligibility (24, 32, 39, 40, 41, 42, and 57's exclusions: pawn and buy-now-pay-later lenders count as predatory lending), records and code (16, 18, 30, 45, 47, 56, 64, 65, 67). Retired with the machinery they governed (gates, events and implied moves, the drawdown gate, buy windows, the scorecard, macro regime, base rates, compounder scores, discovery logs, portfolio stress, daily alerts, drawdown price windows): 3, 5, 8, 9, 11, 13, 14, 17, 23, 26-29, 31, 33, 35-38, 43, 44, 46, 48-55, 57's floors, 58-60, 62, 63, 66. The rules that replace them are 68 and 69.

**Sources and evidence**
1. No figure, fact or reason from memory. If it isn't checked, write "not yet checked" or `MISSING`.
2. Every exclusion needs data. Example: "growth was bought" needs a goodwill jump (`get_metric_history(ticker, "goodwill", "Q")`).
3. Every date carries its basis (last year's release 8-K via `list_filings(form_subtype="8-K-earnings")`, or company guidance) and is labelled an estimate until the company confirms it.
4. Save raw pulls to the screen folder as each batch arrives.

**Screening**
5. Prefilters must be looser than the real gates; test them on names known to pass.
6. Growth: rank on (FCF − stock pay) ÷ EV, never headline FCF yield. Leave out financials, real estate and commodity producers.
7. Financials: rank on six-year average ROE ÷ P/B at the latest close; flag current ROE above 1.5× its average or any one-off gain.
8. Biotech: needs a dated catalyst in 3–12 months and cash runway past it plus 12 months. An approved product moves it to the growth model.
9. Measure the $5M trading floor on a 20-day average for every shortlisted name, large or small.
10. Explain any price move over 15% in the last 20 days before a name goes forward. A pinned price with very low volatility means check for a pending deal.

**Valuation**
11. The engine decides (`python3 -m engine`); never set a rating by hand. Targets live only in `config/framework.yaml`.
12. Rebuild FCF from the company's own reconciliation; subtract stock pay; strip interest on cash that is counted as net cash.
13. The bad case must be at least as bad as the stock's real worst 2-year fall (`worst_drawdown_2y`). For a v2.1 model (a `historical_trough` block) that test is the trough floor of rule 62.
14. Always run year-3 multiples 20% lower and report the change.
15. Holding companies with a listed stake, life insurers and capital-light financials don't fit the book model: say so.

16a. Finance leases are capex in disguise: subtract new finance-lease assets from FCF and count the lease liability as debt (MSFT: $20.7bn a year of leased capacity, $71.0bn liability, $364.6bn more signed).

**Engine and records**
16. Check every model with a case simple enough to work out by hand; when fixing a bug, run the new test against the old code.
17. Never overwrite a logged prediction: mark it superseded with the reason and add a corrected row.
18. Generated text takes every number from the model run.

**Tools**
19. MetricDuck: stock pay is `stock_comp` via `get_metric_history` (not in `compare_companies`); debt and cash for many names at once via `screen_companies(tickers=[...])`.
20. Massive: about 5 calls a minute; daily bars go back only about 2 years on our plan, so fill years 3–5 from MetricDuck `get_stock_price` before setting `worst_drawdown_2y`; pass one workspace handle to every `store_as` call; options chain snapshots and the earnings calendar are not on the plan.

**Process (from the first valuation run, MSFT)**
21. Write the scenario build sheet (the arithmetic behind each input) before the first engine run. After it, inputs are frozen: log every change with old → new, why and its effect.
22. Compare multiples only on the same basis: convert headline EV/FCF to FCF after stock pay (and leases) before citing it.
23. `python3 tools/check_report.py coverage/<TICKER>` must report 0 untraced numbers before a report is committed.
24. Ethics: run every search in the skill and log each, including foreign regulators named in the legal note. An unclear finding is a `hold_reason` and a question for the user, never the analyst's call.
25. Screens rank on reported FCF; check what flatters it before trusting the rank: an expiring tax shield (tax losses running out), patents behind royalties expiring inside 3 years, a one-off. The top screen name (EVER) dropped from 12.5% to 9.1% once fully taxed.
26. If the engine says WATCH for every name, the answer is "no buy today", with each name's buy-below. Never pick the least-bad name as a buy.
27. Anything typed twice is checked by code. The engine enforces 5 years of drawdown history (`drawdown_since`); `tools/check_coverage.py` re-runs the engine against every report title, gate list, watchlist row and `prices.csv`; `tools/check_report.py` traces every report number. All three run in the test suite and CI.
28. A "near buy level" is meaningless without the buy window: the drawdown gate's floor (worst scenario value ÷ (1 + drawdown)) can sit above buy-below, and then no price can make the stock a BUY. The engine prints the window; the daily report uses it. **Gate 4 stays strict (user decision 2026-11-26):** don't loosen a Bad case to open a window.
29. When a model changes after its report, every number that changed must come from the engine: `tools/update_report.py`, `tools/sync_watchlist.py`, and a superseding scorecard row. Only each folder's latest report is held to today's engine.
30. Python's `read_text()` turns CRLF into LF without saying so. Edit CRLF files (`watchlist/master.csv`, `events/*.csv`) with `tools/csvrow.py` or byte-level writes, and check that `git diff --stat` shows only the rows you meant to change.
31. When a step is done, clear it from `master.csv` the same day. `tools/check_coverage.py` now fails if a row points at a superseded report or still asks for a 5-year drawdown the model already has.
32. An ethics finding whose decision text can't be read stays a `hold_reason` and a question for the user, even when every summary points one way. Summaries are recorded with links, and are not a classification.
33. Price history has no gaps: MetricDuck windows run up to Massive's first bar. A high in the gap can be the start of the worst fall.
34. Tangible book takes goodwill **and** intangibles from the latest 10-Q. Dividends come from the consolidated cash flow statement; a metric called "dividends paid" can be a subsidiary paying its parent.
35. "Buy below" is not "a buy at": the only buy price is the engine's buy window, which is often none. Every number in `events/calendar.csv`'s "our view" comes from `tools/sync_watchlist.py`.
36. A mistake found in one report is searched for in every report the same day. NMIH's "a buy at buy-below" was in four more reports, and nine never stated the buy window.
37. A tool that writes files never overwrites one it didn't just create. A second same-day update is `report-<date>b.md`.
38. MetricDuck price windows are 18 months or less and recorded as `start..end`. A longer reply silently drops the oldest rows, and `check_coverage.py` can only check windows it can read.
39. When an ethics search can't be done, the engine must see it: `hold_reason` "Ethics check incomplete: ...". A gap in a report's text blocks nothing.
40. For financials, search the industry's own primary regulator by name (state insurance department, money-transmitter regulators, OCC/FDIC, FINRA). Legal notes don't name routine regulators, and that is where the findings were.
41. When a source page can't be fetched, search for the record itself before calling it unclassifiable. And never combine regulators in one search, even by accident: I did it again on 2026-11-26 and re-ran the searches.
42. User precedent (2026-11-26): claims-handling procedure violations and data-protection legal-basis or transparency findings are not deceptive practice unless the decision says the company misled people. Classify such findings by this precedent; don't hold the name or ask again.
43. A scheduled run starts from nothing but the repo and the connectors saved on the task. It compounds only through files: it reads the latest handoff and writes a new, standalone one; it puts each mistake in a dated lessons entry; it clears finished steps from `master.csv`. `tools/check_daily.py` fails the commit when any of these is missing.
44. An event the next run must act on needs a date in `master.csv` (labelled est. with its basis). Text like "early December" fires no alert; `daily_watch.py` now flags an undated event that names a month.
45. The market date comes from `tools/market_date.py` (New York, latest finished weekday session), never from the injected or UTC date. A dated call for a future day or a weekend is refused, not sent.
46. Step 0 is `git fetch origin` then `tools/session_guard.py --expect-branch claude/cool-brown-mganav`. Exit 2 is the wrong branch (run the printed fix); exit 1 is another `claude/*` branch with commits from the last 48 hours that this one lacks (merge it, continue its files). Two runs did the same close on separate branches on 2026-11-27.
47. A tool or endpoint named in a prompt or listed in a catalog isn't on our plan until one small call returns data. On 2026-11-28 MetricDuck had no `get_guidance_vs_actual`, and Massive listed Greeks/IV, open interest and unusual trades that returned NOT_ENTITLED. Record each check in `connectors.md`; `tools/connector_playbook.md` holds the current list.
48. Business quality is kept apart from price, in `watchlist/compounder_scores.csv`, and only `tools/compounder.py add` writes it (it computes total and tier). A name stays `Unscored` with every number blank until each subscore has primary-source evidence in its report. A discovery lens checks `tools/discovery.py seen` before screening and logs every judged name; `tools/check_coverage.py` validates both ledgers.
49. A passed event is a job, not a pass: an event dated before the price date fails gate 7, whatever `implied_move` still says, until the outcome is in `events/scorecard.csv` and `next_event_date` moves on. Implied moves come from `python3 tools/implied_move.py`, never a one-off script. Defaults that pick a date use the New York date (`engine.common.ny_today`), never `date.today()`.
50. Live replies are partial by design. Massive `/fed/v1/*` drops a column that is empty on every row it returns, and posts some rows (IORB) for days after the market date. Treat every field as optional, never use a row dated after the as-of date, and save replies only with `python3 tools/macro_regime.py record` (append-only CRLF `macro/snapshots.csv`: a repeat is skipped, a revision is appended and wins). Two series with the same name are not one series: Massive's CPI and the archive's CPI never go in one ratio.
51. A base rate is a number with a source. `tools/base_rates.py` holds the Base Rate Book's 3-year sales table exactly as printed (Exhibit 4; each column normalized by its own printed sum) and tests every model against the live 10-year yield. A top-decile Expected case, an exit FCF yield below r_f − 1% without > 15% year-3 growth, or a financial exit > 25% above Gordon-fair P/TBV is a question the report answers (a top-decile FLAG also needs a "Base rate:" line in `sources.md`). It never moves a gate or an input.
52. Count episodes, not months: matched months less than 24 months apart are one historical draw. Analogs enter at the next month's average (Shiller prices are monthly averages), use only what was published by the signal month, and print the relaxation ladder; a result from a handful of episodes is a range, never a forecast.
53. A dislocation needs a liquid baseline: today's and the "normal" dollar volume both clear $1M, or a $10k session turns any move into a 100x "spike" (first live pulse, 2026-11-27). The grouped bar has no previous close, so the daily pulse costs one extra call: say so rather than calling it free. Budget workspace use with `tools/dislocation_sql.py budget` against the measured cap (32 MB compressed on 2026-11-28, not the 64 MB in older notes).
54. The universe widened; the gates didn't (2026-11-28). Compounders, cyclicals, real assets and special situations face the same 15% expected / 5% compounded / strict Gate 4. A Small-Cap Tier name ($200M–$500M or $1M–$5M a day) sets `small_cap: true` and is capped at 2%. Every exclusion and `never_tickers` entry is unchanged. A status change in `master.csv` is simulated first in a copy (`daily_watch.py` twice; valued rows byte-identical; exit 0), then written byte-level with only the intended rows in `git diff`.
55. Daily bars are not drawdown anchors (2026-11-28). `watchlist/bars_2y/<T>.csv` (2-year daily closes, LF, append-only) feeds betas, downside betas and correlations; it is extended only by `tools/update_bars.py` from that day's `watchlist/prices/` file and `macro/market_tape.csv`, copying each close exactly as written. `coverage/<T>/prices.csv` stays the 5-year drawdown anchors and is never written by a bars tool. Bulk data enters the repo by checksum (row count, sum and a position-weighted sum computed at the source and again on disk), never by retyping, and a value that disagrees with one already recorded is refused, not overwritten.
56. A blank is not a zero, and a drift is not a rebuild (2026-11-28). An unmeasured field prints "not measured" (the first sweep printed "no open-market insider buying" for blank rows). A buy-below that moves by cents with the price (buybacks priced at market) is not a model change; `tools/catalyst_radar.py` calls a model rebuilt only when buy-below moves 1% or more, and splits each gap change into its price-only part.
57. Three policies are permanent (user decision 2026-11-28, first set 2026-11-25): the 5%/yr compounded-return floor (Gate 3, `config/framework.yaml` targets); cyclicals, commodity producers included, are valued on 5-year normalized owner FCF and never as growth on peak margins; pawn and buy-now-pay-later lenders count as predatory lending and are excluded. A screen applies them without asking again.
58. Proxies rank, measured inputs decide (2026-11-28). A triage score that rests on a labelled proxy (P/B for P/TBV, FCF yield for AFFO, a 2-year drawdown for a 5-year one) can stage a name, never make it the flagship: choose the name to underwrite from rows whose inputs were measured, and log why a higher-scoring proxy row was passed over. A claim in a brief ("11 insider buyers") is checked against the file on disk before it is used.
59. Measure what you value; bound what you screen; recount before you report (2026-11-28). A full 5-year price history (MetricDuck 18-month windows, about 10k tokens each) is pulled for a name being valued. A screened name carries its 2-year Massive fall labelled "2 years only", or a bound ("at least X deep") when the 2-year fall already decides its Gate-4 fit. Every count, verdict and date in a briefing, handoff or log is re-read from the files written that session, never recalled: three slips on 2026-11-28 (FOXA's merger called "rejected", a "DOJ second request" in no file, "26" Massive calls that were 23).
60. Valuing a new name is not finished until the daily machinery knows it (2026-12-01, SBC). In one commit: the `master.csv`, `compounder_scores.csv`, calendar and scorecard rows (`tools/csvrow.py`), the watchlist row (`tools/sync_watchlist.py` then rewrites 0), a `watchlist/bars_2y/` backfill by checksum (rule 55), the name's close in the latest `watchlist/prices/` file with its source on the row, a `tools/daily_watch.py` re-run on that file (two runs byte-identical), then `python3 -m unittest discover tests`: four tests count the valued names.
61. Fees set inside a controlling family are a decision, not a market price (2026-12-01, SBC: 89.64% of revenue from clinics whose members are two-thirds the CEO's relatives; fees cut on 2025-04-01, raised on 2026-06-01). Put their reversal in the Bad case; never lift the Expected margin to pay for it. Third-party quant ratings and share counts are comparison only: check each against the filing and the date (Morningstar's 5-star and 2-star blocks were three days apart across an earnings release; three vendors used three stale share counts).
62. v2.1 Gate 4: the trough floor (2026-12-02, user brief; replaces the 2026-11-26 strict test for migrated models only). A model with `historical_trough` passes Gate 4 when the Bad case's year-3 value is at or below (trough + change in net cash per share since then) × 1.05, or its year-3 multiple is at or below the trough multiple on the model's own basis; a second gate keeps size × Bad-case loss inside `limits.max_single_name_loss` (2.5%, judgment, open for the user). The legacy test penalized a stock for having fallen (SBC had to rally to $9.29; on 2026-11-30 NMIH and SLDE failed it only because their prices fell). Migrate a legacy model only at its next full refresh, on evidence, with the trough multiple on its own basis; `python3 terminal.py audit <T>` previews the result (2026-12-02 preview at the 2026-12-01 closes, on absolute troughs with no net-cash or multiple adjustment: GNTX would pass every gate and become a BUY; the floor would fail AII, AX, EVER, HCI, NMIH, SEIC and SLDE; the loss budget would fail EVER, MIAX, MSFT, RELY and TROW at a 5% size, closing MIAX's and RELY's windows). Migrating is a decision for the user, not a side effect of a refactor. Never migrate to open a window. **Migrated:** SBC (2026-12-02) and GNTX (2026-12-02, first legacy name, user decision: BUY on a thin margin). Recipe for the trough multiple (GNTX): EV at the trough close = shares and net cash from the last balance sheet before it, adjusted for any deal paid between that date and the trough (VOXX on 2025-04-01), over the latest annual FCF after stock pay the market had on that date (FY2024, not the later-filed Q1). The 2.5% budget is the repo default (user, 2026-12-02): a name that fails it is sized down to 2-3% with `size_cap`, never re-budgeted.
63. Point-in-time or nothing (2026-12-02). A run for a past date reads only what was known then: the macro ledger by `recorded_on` (`macro_regime.read_ledger(recorded_by=...)`), the 2-year bars up to the prices date (`portfolio_stress.bars_closes(upto=...)`). A late-recorded 10-year yield and two new bar days silently changed every "as of 2026-11-27" re-run.
64. Tests derive counts from the repo (2026-12-02). Valued names, bar rows, tape days, history dates and line numbers come from `master.csv`, `coverage/` and `watchlist/prices/`, never typed; an older daily report is a record, not a fixture, so idempotency tests replay the latest day. Seven tests broke on the first catch-up day because they typed 14, 15, 501, "line 46" or 2026-11-30.
65. One entry point, any directory, no surprise dependency (2026-12-02). `framework-v2/terminal.py` (`dashboard`, `daily`, `value`, `audit`, `doctor`) runs the same from the repo root or `framework-v2/`; every tool resolves a ticker, folder or report path through `tools/_paths.py`. A missing day's closes is "NO LIVE BARS", a bad close cell or a broken model is a data problem, a connector refusal (NOT_ENTITLED) is a named warning: never a traceback. Code a report depends on lives in `engine/` or `tools/` with its packages in `requirements.txt` (the SBC one-off Monte Carlo needed scipy, which no container had).
66. Present-day value and behaviour, kept apart from facts (2026-12-02). FMV_0 (`engine/fmv.py`) and the Monte Carlo (`engine/montecarlo.py`, seed 42) are cross-checks; the engine's gates decide. A deterministic Base case outside percentile 40-60 of the simulation prints a CALIBRATION WARNING the report must explain (SBC: 80.2). "Inside Management's Mind" keeps Filed Facts (cited to `sources.md`) apart from labelled Behavioral Inferences, and a cost the company cannot estimate enters only as a labelled modelled stress range (SBC breach: $5M / $15M / $25M).
67. Simulate on the engine's basis (2026-12-02, GNTX). A Monte Carlo path is valued exactly as the engine values a scenario: price plus the dividends paid over the 3 years, with every model-level input (`dividend_payout_of_fcf` included) carried into the path. A test pins one path at the Expected inputs to the engine's Expected value. The first core Monte Carlo dropped the payout, which a non-payer (SBC) could never reveal.
68. One measurement, generated (2026-12-02, v3). Fair value today = the model's 3-year value per share (price plus dividends) ÷ (1 + cost of equity)³ + any one-off adjustments; the Monte Carlo (`engine/value.py`, the same for every company) draws every scenario input along the Bad → Strong ladder and returns the fair value distribution, P(fair value > price) and one verdict (UNDERVALUED ≥ 75%, OVERVALUED ≤ 25%). The card is written by `terminal.py value`, never by hand, and `terminal.py check` fails a card that no longer matches its model. Judgment lives in three places only, each with a note: the scenarios, the cost-of-equity inputs, the adjustments.
69. A verdict near a threshold is a judgment, so say which one (2026-12-02, Monte Carlo audit). Every card gives the chance at input correlation 0 and 1; when the verdict changes there (the board marks it \*), report it as resting on that judgment and test the other big levers (cash haircut, scenario chances, multiples) before writing a conclusion. Seed noise is small (30 seeds: median fair value ±$0.04, chance ±0.5 points on SBC) and is never the reason.

## 2026-11-24: Finviz screen → implied-move scores → first pick

### Screening (Finviz)
| What happened | Rule |
|---|---|
| Two filter codes typed from memory were wrong: `fa_debteq_u05` (should be `u0.5`) and `fa_curratio_o15` (should be `o1.5`). Finviz silently ignores a code it doesn't recognize, so the screen looked fine. | Never hand over a Finviz link without loading it and reading back the filter state. In the browser, every `[data-testid^="screener-filter-"]` button carries `data-value`. Count the filters that are set against the number intended. |
| Finviz blocks fetches (robots), so a link can only be verified in a real browser. | Use the browser pane. The URL form is now `/screener/stocks?...`. The old `screener.ashx` redirects to it. |
| Codes checked live: `fa_evsales_u5`, `fa_roi_o15` (shown as "Return on Invested Capital"), `fa_sales3years_pos`, `ta_highlow52w_b20h`, `cap_smallover`, `sec_technology`, `sec_financial`, `ind_banksregional`. | Options for any filter can be read by clicking its trigger and listing `[role="option"]`. |
| A 200K average-volume filter dropped ITRN, which had passed every gate in October. | A prefilter must be looser than the real gates. Test it against names known to pass (`&t=DECK,PRDO,GNTX,ITRN,MLI`) before trusting the count. |
| Tightening filters to shrink 75 names cut a real pass (MLI) and barely reduced the count. | Shrink the list with the rules Finviz can't express (the $15B ceiling, sector exclusions), not with tighter numbers. Sort by market cap to apply the ceiling. |
| A rule check written from memory was wrong: it said MNTN, ITRN and AII failed the $5M a day rule. In fact MNTN failed the $500M floor and only XZO failed liquidity. | Compute every rule check (price × volume, market cap) before writing it down. |

### Market data (Massive plan as of 2026-11-24)
| What happened | Rule |
|---|---|
| These endpoints return NOT_ENTITLED on this plan: the options chain snapshot, options IV/greeks history, the Benzinga earnings calendar and TMX corporate events. | Don't plan around them. Use options contract reference (`/v3/reference/options/contracts`) plus daily option aggregates (`/v2/aggs/ticker/O:.../range`). |
| The plan allows about 5 calls a minute. Parallel calls beyond that fail with RATE_LIMIT. | Batch 5 calls, then `sleep 55`. One grouped daily bar (`/v2/aggs/grouped/locale/us/market/stocks/{date}`) prices the whole market in one call. |
| Option bar timestamps are the start of the day (05:00 UTC). Stock grouped bars are the end of the day (21:00 UTC). | Convert both to dates before comparing freshness. |
| Option closes are last trades. Most legs on small caps traded under 20 contracts, and some legs had no trade for a week. | Record the trade date and volume for every leg. Delta-adjust stale legs. Fill a missing leg by parity and flag it. Grade data quality A–D and say plainly when a number is noise. |

### Event scoring
| What happened | Rule |
|---|---|
| After a ~10% one-day selloff (MU, SKHY, SNDK), the near-term straddle was so inflated that subtracting "normal" variance left no earnings premium. | The term-structure method breaks right after a shock. Flag it and recheck after volatility settles. |
| MKTX showed a pinned price (60-day daily RMS 0.12%) and untraded options. It turned out to be a $167 cash takeover by ICE (2026-07-30). | A pinned price with very low volatility means check for a pending deal before scoring anything. |
| Earnings dates had to be estimated from last year's 8-K cadence. Foreign issuers have no 8-K cadence on file. | Label every date as estimated and give its basis. Write MISSING for foreign issuers rather than guessing. |

### Filing data (MetricDuck)
| What happened | Rule |
|---|---|
| `stock_based_comp` is not a metric id. | Use `stock_comp` (TTM works). In `compare_companies`, growth is `revenue_growth_yoy` / `revenue_3y_cagr`. |
| Headline FCF yields ranked PATH near RELY. After stock pay, PATH's owner-FCF yield was ~2.6% against RELY's ~6.3%. | Always rank on owner FCF (FCF − SBC), never headline FCF yield. |

### Process
| What happened | Rule |
|---|---|
| A long data pull ran before anything was saved. | Append raw pulls to a CSV in the screen folder as each batch arrives, so a dropped session loses nothing. |
| The user expects each session's lessons kept. | End every session by adding a dated section here. |

### Picking the first name (RELY)
| What happened | Rule |
|---|---|
| RELY's TTM net income ($364M) was inflated by a $136M tax valuation-allowance release, so its reported P/E of 12.8x flattered it. | Always check the tax line before using P/E. Value on owner FCF and note when cash taxes will normalize. |
| MetricDuck's TTM capex counted only PP&E and missed capitalized software, so its FCF was ~$14M above the company's definition. | Rebuild FCF from the release's own reconciliation when it exists. |
| For a payments company, customer-fund flows could have inflated operating cash flow. | Check where customer funds sit (RELY: financing) before trusting OCF. |
| The top-ranked name also had the fattest tail (a severe bear of −10%/yr). | Size from the ruin check (severe-bear loss × position ≤ 5% of the portfolio), not from upside. |

### Horizon: 3 years only (2026-11-24)
| What happened | Rule |
|---|---|
| The first pick was underwritten with the legacy 30-year foundation memo, because that skill was the only one visible from the repo root. It said "Foundation Buy at $21.46". Rerun on the 3-year engine, the same inputs gave 10.7% a year, below the 15% bar: **WATCH, buy below $19.16**. | **Use the 3-year framework (`framework-v2/`, `valuation-3y`, `python3 -m engine`) for every new valuation.** The 30-year skill is now marked legacy, and `valuation-3y` is linked into the root `.claude/skills/` so it's the one that loads. |
| The long horizon hid the downside. Over 30 years a 15%-weight severe bear is diluted; over 3 years a −58% bad case and a 45% chance of loss dominate. | Report the chance of loss and the worst case next to the expected return, and buy only at the buy-below price. |
| The 3-year answer depends heavily on the year-3 multiple: 20% lower multiples cut the expected return from 10.7% to 3.7% a year. | Always print the multiple-minus-20% run and keep a tranche at that buy-below level. |

### Valuing the financial names (2026-11-24)
| What happened | Rule |
|---|---|
| `engine/financials.py` divided book per share by (1 + share change). That raised book per share even for a buyback at book, and ignored that buybacks above book shrink it. | **Fixed:** buybacks and issuance happen at that year's modelled price. Two tests pin it, one at book and one at 3x book. |
| On the book model, SEIC (5.8x tangible book) showed its Strong case *below* its Weak case, because heavy buybacks at 6x book destroy tangible book on paper. | Value capital-light financials (asset managers, exchanges) on the growth model (FCF after stock pay). Keep the book model for banks, insurers, brokers and lenders. The skill and `framework-v2/CLAUDE.md` now say so. |
| The growth model had no dividends, which would have understated TROW (pays ~90% of FCF) by ~5% a year. | **Added** `dividend_payout_of_fcf` to `engine/growth.py`, with a test. |
| MIAX's 29% ROE came from investment, derivative and business-sale gains. | Strip one-off gains before using ROE or earnings. |
| HCI owns 83.6% of Exzeo. The stake is worth ~$1.10bn at market but carried near book, so a book model misprices HCI. | Flag a listed stake and hold the rating until a sum-of-parts check is done. |
| The first AII and MIAX bad cases were milder than their real 2-year drawdowns (−37.5%, −48%). | Run the drawdown check for every name before writing. The bad case must be at least as bad as the worst actual drawdown. |
| XZO passed the screen but its 20-day average trading was $4.3M. | Check the $5M floor on a 20-day average, not one day. |
| Report text for six names was written by hand at first. | `framework-v2/tools/gen_reports_2026-11-24.py` builds the reports from the models, so the numbers and the text can't drift apart. |

## 2026-11-25: audit before the next screen

| What happened | Rule |
|---|---|
| `engine/earnings.implied_move` returned 0.8 × straddle ÷ price. A straddle pays the size of the move, so its price already *is* the average absolute move. Every implied move in the 2026-11-24 screen was 20% too small; NXT read "cheap" and LOGI "in line" when they were "in line" and "rich". | **Fixed:** `implied_move` = straddle ÷ price; `one_sd_move` added. A simulation test pins it. Compare implied moves with past *average absolute* moves only. |
| `engine/growth.py` ignored the cash a company keeps (net debt stayed at today's level for 3 years) and let buybacks shrink the share count for free. Results moved by up to 5 points a year: RELY 10.7% → 15.0%, MIAX 8.5% → 13.5%, TROW 6.2% → 4.8%. | **Fixed:** kept FCF lowers net debt each year; buybacks and issuance happen at that year's modelled price. Tests pin a flat company, a loss year and a value-neutral buyback. Before trusting any model, check it with a case simple enough to work out by hand. |
| The report generator's one-line summaries had return figures typed in; AII's said 12.7% while its own table said 12.0%. | Every number in generated text comes from the model run. No typed figures in templates. |
| After the fix, the RELY and MIAX Bad cases became milder than the stocks' real worst falls (−45% vs −55%; −34% vs −48%). | The generator now checks Bad case against the real drawdown and blocks a buy in the report when it is too soft. |
| Predictions logged in the scorecard on 2026-11-24 came from the buggy engine. | Never overwrite a logged prediction: mark it superseded with the reason and add a corrected row. |
| The root `.claude/agents/` still held the six old trading-desk agents (Bigdata.com), so the new ones never loaded from the repo root. | Root `.claude/agents/` now links to `framework-v2/.claude/agents/`, like the skill. When a framework moves, check what actually loads from the root. |

## 2026-11-25: engine audit, part 2 (decision and models)

| What happened | Rule |
|---|---|
| A long shot (20% chance of 9x, 80% chance of −90%) cleared the buy price: its *average* return was 23% a year while its compounded return was −37% a year. | **Fixed:** the engine decides. BUY needs every gate: fresh price, at or below buy-below, compounded return ≥ 5% a year, bad case at least as bad as the real worst 2-year fall, no critical warning. |
| The buy rule lived in the report generator, and `config/framework.yaml` was never read, so targets existed in two places. | The engine reads the config; a model file that sets targets is refused. |
| Financial model: a loss year paid a *negative* dividend, which put money back into book value. | No dividend is paid out of a loss. |
| Biotech: entering a *lower*, evidence-based chance of approval made a drug worth ~3x *more*, because the success branch fell back to the industry average. | The success branch now uses chance ÷ chance of passing, so the two branches always average back to the drug's own value. A test checks this for three chances. |
| Biotech: a company running out of cash had the shortfall ignored (cash floored at zero). | The shortfall is subtracted, as if raised at fair value, and flagged as critical. Development cost after year 3 is now an input. |
| Growth: negative year-3 FCF times a multiple gave a negative price that was quietly floored at zero. | Operations count at zero and the case is flagged critical: an FCF multiple can't value a cash-burning year. |
| Probabilities of −20% and 120% were accepted because they summed to 100%. | Each probability must be between 0 and 1. |
| New tests were checked against the old code: 6 of 7 fail there, so they catch the bugs they were written for. | When fixing a bug, run the new test against the old code before trusting it. |

## 2026-11-25: candidate screen

| What happened | Rule |
|---|---|
| `compare_companies` does not serve `stock_comp`. | Pull stock pay per name with `get_metric_history(ticker, "stock_comp", period_type="TTM", window=1)`; debt and cash for many names at once with `screen_companies(tickers=[...])`. |
| Headline FCF yield put PINS (13%) near the top; after stock pay it was 2%. HUBS 8.5% → 3.8%. | Rank growth names on (FCF − stock pay) ÷ EV, never on FCF ÷ market value. |
| The cheapest financials by P/E were earning at a peak: ALL 37% ROE vs a 14% six-year average; CARE 27% vs 5%. | Rank financials on six-year average ROE ÷ P/B at the latest close, and flag any name whose current ROE is above 1.5× its average. |
| A wide growth screen pulled in banks, insurers, oil, gold and memory producers. | Exclude FIN and RE from the growth screen, and drop commodity producers as cyclical. |
| Each Massive `store_as` call without a workspace creates a new workspace. | Pass the first call's workspace handle to every later call so one SQL query covers all tickers. |
| A risk note for AX was written from memory. | Write "not yet checked" instead; the full report does the ethics check from sources. |
| Names were left out as "growth by acquisition" from memory, and large caps were waved through the trading floor as "obviously liquid". | Every exclusion needs data: a goodwill jump in `get_metric_history(ticker, "goodwill", "Q")` shows a deal (OMC +71%, DNOW +163% in one quarter). Measure the 20-day trading floor for every shortlisted name, large or small. |
| Event dates were written as "~late Feb (estimate)" with no basis. | Put each date and its basis (last year's release 8-K via `list_filings(form_subtype="8-K-earnings")`, or company guidance) in the screen's `event_dates.csv`. |
| HALO fell 27% in the 20 days before the screen and the screen didn't say why. | Check the 20-day price change of every shortlisted name; explain any move over 15% before it goes forward. |

## 2026-11-25: valuation-3y audit before its first run

| What happened | Rule |
|---|---|
| The skill told the analyst to use the Massive options chain, which the plan doesn't allow, and to "run" a 20%-lower-multiples case with no command for it. | A skill step must name a tool or command that works on our plan. The engine now prints the 20%-lower run automatically. |
| Blocks the analyst was told to apply by hand (HCI "don't rate", "implied move before every event") had no effect on the engine's rating. | If a rule should block a BUY, it must be an engine gate: `hold_reason` and the near-event implied-move gate now exist, with tests. |
| The financial model silently assumed a 30% payout when the field was missing. | No invented defaults for company inputs: a missing input is a critical warning. |
| Biotech pass rates, discount rate and sales multiple were in both the config and the engine code. | One source of truth: the engine reads `biotech_defaults` from the config; a test checks they agree. |
| The skill didn't say the financial model's ROE is on tangible equity, and didn't cover approved-but-loss-making biotech. | Every model input is defined in the skill, with the case each model fits and the cases it doesn't. |

## 2026-11-25: first valuation-3y run (MSFT)

| What happened | Rule |
|---|---|
| MSFT's FY2025 revenue grew 14.9% (under the 15% growth rule) while both trailing-twelve-month periods grew 15.6% and 17.9%. The rule didn't say which basis counts. | The config now defines the rule on the last two trailing-twelve-month periods, and the skill's step 1 checks it (the step had no universe check at all). |
| A 5-year Massive request returned daily bars from 2024-11-25 only. | Our plan gives about 2 years of daily bars: record the first date and say the drawdown may be understated. |
| Reported capex missed leased data-center capacity: $20.7bn of new finance-lease assets a year, $71.0bn of lease liability, and $364.6bn signed but not started. FCF after stock pay fell from $47.4bn to $26.7bn once leases were counted. | Subtract new finance-lease assets from FCF and add the lease liability to net debt; report unstarted leases as a commitment. The skill now says so. |
| The first Bad case had growth collapsing while capex stayed at its peak, which is not internally consistent (a company cuts capex when demand falls). | Each scenario's growth, capex and margin must tell one consistent story; write the arithmetic linking them in the report. |
| No interest-income XBRL fact was found for MSFT. | Use management's own statement on net interest, labelled Issuer-published. |

### Review of the run (same day)
| What happened | Rule |
|---|---|
| The Bad case was changed (7% margin at 24x → 14% at 22x) **after** seeing the engine output, and the change wasn't logged anywhere. It didn't change the rating, but nothing would have shown it if it had. | Write a scenario build sheet in `sources.md` before the first run. After it, inputs are frozen: any change gets a row (old → new, why, effect on price and rating) in `sources.md` and a line in the report. |
| The report said our 22–36x multiples were "generous" next to Microsoft's 28.6–50.9x history. That history is on headline FCF; on our basis (after stock pay) it was 49.5–61.1x, so our multiples are **below** history. The conclusion was backwards. | Convert every cited multiple to our FCF basis (multiple × headline FCF ÷ our FCF) and show the conversion. |
| The margin test (what margin gets the Expected path to 15%?) was worked out by hand in four separate runs. | The engine now prints what the Expected path alone needs: year-3 margin at its multiple, or multiple at its margin (`growth.needed_for_return`). MSFT: 30.7% or 63.0x. |
| A report number ("about 46%") didn't match the sources (45.2%); it was caught by reading. Once a checker existed, it found 12 more report numbers with no written source (OCF and capex history, the margin test). | `tools/check_report.py` traces every report number to the engine output, `sources.md` or `model.json`. It must report 0 before a commit. |
| The ethics check searched the FTC and the 10-Q note only; SEC, CFPB and state actions were skipped. A foreign regulator (the Irish DPC) was in the legal note. | The skill now lists seven searches, each logged even when empty, including every regulator the legal note names. A finding that can't be classified becomes a `hold_reason` and a question for the user; the analyst doesn't decide it. |
| GAAP EPS swung with OpenAI investment gains and losses, which made the surprise score noisy. | Compute the score raw and with disclosed one-offs removed; report both. |
| Dividends (~$29bn) were larger than FCF after stock pay ($26.7bn), and the payout setting can't exceed 1. | Set the payout to 0 (all FCF kept as cash; total value is the same) and say the dividend is partly paid from the balance sheet. |
| `prices.csv` was written by pasting 500 rows. | Compute from the Massive table with SQL and write the file with a script (`date,close,source`). |
| The event was 64 days out, so no implied move was needed yet, but nothing would remind us to measure it. | The calendar row says `measure implied move by <event − 30 days>`. |

## 2026-11-25: "best ticker now" run (EVER full; ACGL, AX first pass; HALO checked)

| What happened | Rule |
|---|---|
| The screen's top name, EVER (12.5% FCF yield), was paying almost no cash tax: federal tax losses of $52.9M run out in 2026, and $12.9M of 2026 tax was booked but not paid. Fully taxed, the yield is 9.1%, and the engine rated it WATCH (8.6% expected, 1.3% compounded). | Check deferred tax in OCF and the tax-loss balance; rebuild FCF at full tax when the losses run out within 3 years (skill trap added; rule 25). |
| First-pass drawdowns for ACGL (−15.9%) and AX (−34.9%) came from Massive's 2 years only. MetricDuck closes back to 2021 showed −26.2% and −46.3%, so both Bad cases failed the drawdown gate and were rebuilt (logged). | Fill years 3–5 from MetricDuck before setting `worst_drawdown_2y`, and check highs before Massive's first date (rule 20 updated; skill step 3). |
| HALO looked cheap (6.3% FCF yield, +39% growth), but its core ENHANZE patents expire in 2027 and 2029, when royalty rates drop by an undisclosed amount, inside our 3-year window. | Royalty businesses: find patent expiry and royalty step-down before valuing; if the size is unknown, "not enough evidence". |
| An ethics search found a $5M New York penalty against an Arch unit on Violation Tracker; the site is blocked from this session and no other source dated it. | Unclassified finding → `hold_reason` and a question for the user (rule 24, applied). |
| The user asked for the single best ticker. Every name valued was WATCH. | Say so: no buy today, with buy-below prices. Ranking by compounded return still names the one to watch first (rule 26). |
| The report checker passed a loose claim ("about 3x normal volume"); a hand check gave 3.6x. | Re-read headline claims by hand even when the checker passes (already in the skill). |


## 2026-11-25: "diamond in the rough" screen (NMIH)

| What happened | Rule |
|---|---|
| A financials screen for ROE > 14% at price ÷ book < 1.3 found NMIH, the first name of the day to pass the compounded-return gate (6.0%/yr). Quality near book value beat cheap-looking cash-flow yields. | When the growth screen comes up empty, screen financials for steady ROE near book value before giving up. |
| MetricDuck `dividends_paid` showed $98.4M a year for NMIH, but the 10-Q had no shareholder-dividend fact; the figure matched the insurance subsidiary's statutory dividend capacity to its parent. | For insurers and banks, check a dividend figure against the 10-Q's common-dividend fact before entering `payout_ratio`. |
| The 2-year drawdown again understated the 5-year one (NMIH −18.8% vs −41.8%). Third name of the day. | Rule 20 stands: fill years 3–5 from MetricDuck every time. |

## 2026-11-25: code fixes from the day's mistakes

| Discrepancy | Fix (code, with a test that fails on the old code) |
|---|---|
| Three models' drawdowns came from 2 years of prices; the engine accepted them. | Gate 4 now needs `drawdown_since` with 5 years of history (`drawdown_history_years` in config) or `listed_on`. Seven older models and MSFT now fail gate 4 with the reason shown; their 5-year drawdowns are still to be pulled. |
| `decide()` given today's date as a string failed the freshness gate silently ("MISSING or bad price_date"); a test passed it that way without checking. | `decide()` accepts ISO strings; test checks the gate result. |
| Watchlist rows, report titles and gate lists were typed by hand; nothing compared them with the engine. | `tools/check_coverage.py` (in the test suite). It found 8 problems: seven 2026-11-24 reports had no gate list (each now has an engine re-run block) and MSFT's report missed the new gate. |
| Report numbers from the engine could not be traced: per-scenario dividends were computed but not printed; year-by-year cash and revenue lived only in `projection.csv`; "75M" didn't match "75,000,000". | Engine prints a dividends column; `check_report.py` reads `projection.csv` and files the report cites in backticks, and matches raw units. Untraced numbers in older reports fell from 64 to 39 (all RELY). |
| RELY's report held 39 numbers never written to its `sources.md`; one (P/E 12.8x) was wrong. | Re-pulled from the filings and recorded; the P/E corrected to 13.0x. Every report now traces (a test enforces it). |
| Calendar and scorecard rows were appended with one-off snippets. | `tools/csvrow.py` keeps `\r\n` and checks the column count. |
| `prices.csv` and `worst_drawdown_2y` could disagree. | `tools/drawdown.py` computes both; `check_coverage.py` compares them. |


## 2026-11-25: daily watchlist built from all past research

| What happened | Rule |
|---|---|
| Past research lived in four places: October memos, the old watchlist, the 3-year coverage and two screens. Names like INTU and DECK were still "Foundation Buy" on the old page after the method changed and their growth fell below 15%. | One master list (`framework-v2/watchlist/master.csv`) with a status per name; old pages point to it. Re-check universe rules (growth, size, listing) for every legacy name before carrying a rating forward. |
| Watchlist levels were typed into a page and went stale when prices or the engine changed. | `tools/daily_watch.py` re-prices every valued model daily through the engine; levels are never typed. `history.csv` keeps every day for measuring ourselves. |
| A dated event on an unvalued name (HALO's 2026-11-30 patent trial) produced no alert in the first draft of the tool. | Alerts cover every tracked name with a dated event, valued or not (test added). |

## 2026-11-26: 5-year drawdowns for the whole watchlist

| What happened | Rule or fix |
|---|---|
| The 5-year drawdowns were much deeper than the 2-year ones for RELY (−73.2% vs −55%), HCI (−75.9% vs −27.8%) and TROW (−57.4% vs −35.6%); MIAX's Bad case (−34%) was milder than its −48% fall since listing. Their buy-below prices were overstated, so the daily report called RELY 0.1% from a buy. | Bad cases rebuilt around the cause of each real fall, logged in `sources.md`; update reports, watchlist rows and superseding scorecard rows written from the engine. |
| With honest drawdowns, the engine showed that 10 of 12 valued names have **no price** at which every price gate passes: the Bad case is a fixed value, so at lower prices it is a smaller fall than history. | Engine `buy_window`; the daily alerts use it ("NO BUY PRICE" instead of "near buy level"). The design question (should gate 4 compare to a fall from today's price?) is for the user. |
| AII, MIAX and SLDE listed in 2025; their "2-year" drawdowns were really since-listing. | `listed_on` set from the first close. |
| Old reports failed the number tracer after their models changed, although they were right when written. | Only each folder's latest report is held to today's engine (test changed); older reports are the record. |
| A report generator copied the wrong row: "\| Expected return / yr" starts like the Expected scenario row. Its own guard caught it and refused. | Scenario rows matched as "\| Name \| NN% \|"; guards that refuse are worth writing. |
| The tracer couldn't see the closes behind a drawdown, and stale gate lists in reports went unchecked. | `check_report.py` reads `prices.csv`; `check_coverage.py` flags gates a report lists as failed but the engine passes. |
| Massive's workspace expired when the worker restarted and its 2-year window rolled forward a day. | Save extracted extremes to files as soon as they're read (`watchlist/drawdowns/`); re-fetch Massive tables on restart. |
| Unvalued names carried no risk figure; several fell 50–88% in two years (WVE, JANX, DUOL, FICO, KLIC, and NVDA −47.5% in six weeks to 2026-11-20). | 2-year drawdowns in `master.csv` (5-year when valued); the daily report shows them and flags day moves on every tracked name. |

## 2026-11-26: the open agenda (ethics questions, stale rows, update tool)

| What happened | Rule or fix |
|---|---|
| The two ethics questions (MSFT/LinkedIn, ACGL's $5M NY penalty) needed the regulators' own pages. The Irish DPC, NY DFS and Violation Tracker hosts were blocked. A personal `equity-research` environment allowing them was created, but the fetch tool still could not reach them and a direct download was refused. | Evidence from summaries recorded in `sources.md` with links. Both holds stay, each with a precise question for the user (rule 32). |
| Seven `master.csv` rows still asked for 5-year drawdowns finished the day before, and four pointed at superseded reports. Nothing checked them. | `check_coverage.py` checks each covered name's `master.csv` row (rule 31). It found 15 discrepancies, all fixed. |
| Editing `master.csv` with `read_text()`/`write_text()` silently turned its CRLF endings into LF, so the diff showed all 38 rows changed. | Endings restored. Rule 30. |
| `update_report.py` could only mark the Bad case "New", said ethics was only in the earlier report, and, when re-run the same day, made a report that was an "update of" itself. | No-change updates copy the Bad row; `--section` adds an updated section after Position; the earlier report is the latest one before today's. Regression test added. |

## 2026-11-26: NMIH re-run ("no mistakes or discrepancies")

| What happened | Rule or fix |
|---|---|
| The first NMIH run took MetricDuck closes only to 2023-06-30; Massive starts 2024-11-26. 17 months, including the all-time high ($41.73, 2024-09-16), were never checked. The worst fall was unchanged (−41.82%), but only by luck. | Rule 33; skill step 3 ("No gap"); `watchlist/drawdowns/NMIH.csv` now records the last close before Massive. |
| Tangible book used goodwill alone (3.244); the 10-Q tags goodwill and intangibles together at 3.634. $36.09 → $36.08. | Rule 34; skill: pull both from the latest 10-Q. |
| "No dividend" was an inference: MetricDuck's FY `dividends_paid` ($98.4M) turned out to be a subsidiary paying its parent (legal-entity member). The consolidated cash flow shows $0. | Rule 34; skill: dividends from the consolidated cash flow statement. |
| The report said NMIH "becomes a buy at $32.89". Under the strict drawdown gate no price passes: at $32.89 the Bad case is a −32% fall against a real −42%. | Rule 35; skill step 5 forbids "a buy at <buy-below>"; the report carries a correction. |
| Ethics was one combined search with FTC `MISSING`; the event basis ("+ 1 year") gave a date one day off the one in the model; earnings history was never scored. | All seven searches done as separate rows; basis restated; `surprise_score` 0.14 recorded. |
| Six `events/calendar.csv` rows quoted superseded buy-below prices or reports (RELY $21.44 vs $20.57; HCI $163.03 vs $149.76). Nothing synced or checked them. | `sync_watchlist.py` rewrites "our view" (changed rows only, bytes kept); `check_coverage.py` fails on a stale row; tests for both. |

## 2026-11-26: audit of the valuation-3y skill after the NMIH report

| What went wrong | Rule or fix |
|---|---|
| NMIH's "a buy at $32.89" was not a one-off. AII, SEIC and SLDE said "buy ... at ≤ buy-below once every gate passes", and EVER said its buy-below gate passes at $23.19; all five have no buy window. Nine of ten latest reports never stated the window. The template asked for "buy levels", and two agents flagged "below buy-below" as a decision. | `check_coverage.py` fails a report that doesn't state the engine's buy window. `update_report.py` always prints it. Template and agents now use the window. Nine update reports written. Rule 36. |
| The report's "−32%" (Bad case at buy-below) was computed by hand and passed the tracer by coincidence. | The engine's no-window line now prints the Bad case's fall at buy-below; the skill says every computed figure comes from the engine or `sources.md`. |
| Eight of ten names lacked the SEC, FTC, CFPB or attorney general searches, and nothing blocked a BUY. RELY and MIAX have open buy windows. | Full searches for RELY and MIAX: no finding (an AUSTRAC investigation of RELY's Australian arm is open). Explicit ethics holds on AII, HCI, SEIC, SLDE, TROW and MSFT. `check_coverage.py` enforces it. Rule 39. |
| ACGL, AX and EVER had 5-year drawdowns with no recorded windows: one 3-year MetricDuck reply can be cut silently. | Re-pulled in 18-month windows; all three figures confirmed. `check_coverage.py` checks window coverage. Rule 38. |
| `update_report.py` overwrote five reports written earlier the same day (restored from git within minutes). | It never overwrites: `report-<date>b.md`. It drops a copied row's stale "New:" label. Test added. Rule 37. |
| The NMIH PDF came from a one-off script outside the repo, and a list ran into its paragraph. | `tools/report_pdf.py` (repo tool; fixes the list spacing). |

## 2026-11-26: ethics searches for the held names, and research gaps filled from the web

| What happened | Rule or fix |
|---|---|
| Six held names searched in full. AII, SEIC and TROW: no finding, so their holds were removed. SLDE and HCI: Florida OIR consent orders in 2025 over Hurricane Ian and Idalia claims handling (Slide $250,000; TypTap $150,000), now questions for the user. MSFT: no SEC, CFPB or attorney general finding, but an undecided ACCC lawsuit alleging Microsoft misled Australian subscribers. | Rule 40; skill step 1, item 8. |
| ACGL's "undated" $5M penalty, which blocked a classification for two days, was found by searching for the Violation Tracker record itself: the 2019 NY DFS order, expired 2022-01-10. | Rule 41; skill note on records that can't be opened. |
| Two of my first searches combined FTC with CFPB, and OIR with attorney general and SEC, in one query, breaking yesterday's rule. Caught on review and re-run separately. | Rule 41. |
| Gaps filled: RELY's CEO change (2026-02-18, planned succession); EVER's Bear Cave report (about 2020 by its content, no regulator finding); MIAX's Bermuda and Guernsey regulators (no action); AX's ethics (no regulator finding; private suits over UFB Direct rate advertising). | `sources.md` for each name. |
| Still not fetchable from this session: floir.gov, dataprotection.ie, the Bear Cave post. The two Florida orders and the LinkedIn decision were classified from press releases and summaries, so they go to the user. | — |

## 2026-11-26: the user's ethics decisions

| What happened | Rule or fix |
|---|---|
| The user decided that none of the three open findings counts: Florida OIR's orders against Slide ($250,000) and TypTap ($150,000), and the Irish DPC's LinkedIn decision. Holds removed on SLDE and MSFT; HCI keeps only its sum-of-parts hold. All stay WATCH on price. | Rule 42; precedent written into the skill. |
| Once SLDE's latest report recorded only the decision and pointed back to the search table, `check_coverage.py` flagged its ethics as incomplete: it read only the newest ethics section. | It now reads every ethics section in the reports and `sources.md`; regression test added. |

## 2026-11-27: the daily run wasn't running or compounding; then the half-day session run

| What happened | Rule or fix |
|---|---|
| The scheduled daily run on 2026-11-26 loaded no MetricDuck or Massive tools and had no repo checkout, so it stopped after 20 seconds. The task had been saved with no connectors: a scheduled task gets only the connectors stored on it, not every connector on the account. No close was missed (Thanksgiving). | Connectors on a scheduled task can only be turned on by the user in claude.ai (the scheduling tool can't attach them in this organization). Task prompt rewritten in place on 2026-11-27; note added to `tools/connector_check.md`. |
| The daily run read the latest handoff but never wrote one, so its findings stopped at the daily report. Handoffs were written only by hand sessions. | Rule 43; `watchlist/README.md` steps 0, 5 and 8. |
| Re-running `tools/daily_watch.py` on the same day overwrote the hand-filled "Mistakes found and fixed today" section. The 2026-11-25 report was committed with the placeholder still in it. | The tool keeps hand-written sections on a re-run, and the report gains a "Step taken forward today" section. `tools/check_daily.py` fails on an unfilled section, a mistake with no lessons entry, or a missing handoff. Regression test fails on the old code. |
| Nothing looked back across days. | Weekly look back on the first trading day of the week (`watchlist/README.md` step 7). |
| KURA's ASH data, job one in the 2026-11-25 handoff, was "early December" in `master.csv`, so the 30-day alert never fired and two runs passed it by. | Dated 2026-12-12 (est.); `UNDATED EVENT` alert with a test that fails on the old code. Rule 44. |
| HALO's note said the patents "expire 2027 (US) and 2029, when royalty rates drop", which read as a 2027 US drop. The 10-K lists more patents valid into 2029, and the company's royalty summary puts the US drop in 2029. | Quote the company's own step-down schedule, not the first patent's expiry. The status is unchanged: the size is still undisclosed. |
| Two sessions each ran the 2026-11-27 close on separate branches. The second started before the user's ethics decisions and still asked about HCI, SLDE and MSFT, and both used rule number 42. | Merged by hand: the user's decisions kept, the undated-event rule renumbered 44, one handoff and one daily report. A run starts from the latest handoff on the working branch after fetching every same-day branch (`watchlist/DAILY_ROUTINE.md`, step 0). |

## 2026-11-28: the routine moved into the repo; date and checker hardening

| What happened | Rule or fix |
|---|---|
| The daily routine lived in the README and in a scheduled prompt that was cut off after its date step, so a run could follow either. | `watchlist/DAILY_ROUTINE.md` is now the single source of truth; the README, `CLAUDE.md` and the market-scanner agent point to it. |
| The connector check said to use the New York date, but nothing enforced it. At 21:59 New York on 2026-11-27 the UTC date was Saturday 2026-11-28, so a run trusting the injected date would have asked for a weekend bar. | `tools/market_date.py` returns the latest finished weekday session in New York; `tools/connector_check.md` step 0 requires it (rule 45). Tests cover the UTC-Saturday case and 100 days hour by hour across a DST change. |
| `tools/check_report.py` crashed with IndexError on ACGL and AX (first passes with no report), so the gate's "every folder" loop couldn't pass. | It now says "no report … nothing to check" and passes; regression test fails on the old code. |

## 2026-11-28: institutional engine v2 (session guard, compounder scorecard, discovery log, calibration audit, connector playbook)

| What happened | Rule or fix |
|---|---|
| Step 0's "fetch every branch with a commit dated today" was prose, which is how the 2026-11-27 double run slipped through. | `tools/session_guard.py` checks the branch, prints the market date and lists unmerged `claude/*` commits from the last 48 hours; 6 tests on throwaway git repos with fixed dates (rule 46). |
| The routine and handoff named MetricDuck `get_guidance_vs_actual`, which doesn't exist. The upgrade request named Massive options analytics, and the catalog lists them, but our plan returns NOT_ENTITLED. | Removed from the routine and handoff. `tools/connector_playbook.md` lists the 20 MetricDuck tools and each Massive endpoint as checked, on plan or not (rule 47). Catalyst work keeps rule 20's implied-move method. |
| The upgrade request gave `executive_leadership` as an 8-K category to filter on. In Massive's taxonomy it is a secondary category, and the endpoint filters only on the tertiary one. | The playbook lists the tertiary names (`ceo_departure`, `cfo_departure`, …). |
| Quality and cheapness were mixed in prose; nothing ranked what deserves the engine's time. | `watchlist/compounder_scores.csv` (append-only, CRLF), via `tools/compounder.py`; seeded with all 37 names `Unscored` (rule 48). `daily_watch.py` shows tier and score once one is scored, and its report is byte-identical while none is. |
| Discovery dead ends were planned for a prose file that would be hard to query. | `watchlist/discovery_log.csv` via `tools/discovery.py` (`seen` before a lens, `add` after). It replaces the planned `screens/rejected-screens.md`. |
| Weekly calibration was prose. | `tools/calibration_audit.py`, read-only and deterministic. A dry run found that the gap moves since 2026-11-24 come partly from the 2026-11-26 Bad-case rebuilds (buy-below changed for all five top movers), so the movers table flags "model changed". `model_price_date` alone missed it: a rebuilt Bad case keeps its price date. |
| The market-scanner agent still pointed implied moves at the Massive options chain, which is not on our plan (rule 20). | Fixed to the contract reference plus daily bars, with a pointer to the playbook (rule 36: fix every copy the same day). |

## 2026-11-28: final hardening pass (source audit)

| What happened | Rule or fix |
|---|---|
| Gate 7 passed an event dated before the price date as long as a stale `implied_move` was still in the model, so a passed event could leave a name looking ready to buy. No coverage model had a past event, so no rating changed. | `decide()` now fails gate 7 with "event … already passed (N days before price_date); record outcome and update next_event_date". Rule 49; regression test fails on the old code. |
| `decide()` and `tools/update_report.py` still defaulted to `date.today()` (UTC) when given no date, and the four agents said "use today's UTC date". After 7pm New York a run would date a report tomorrow and age every price by a day. | Both default to `engine.common.ny_today()` (New York, UTC fallback if no tz data); the agents use `python3 tools/market_date.py` (rule 45). Tests with a UTC-Saturday clock fail on the old code. |
| Implied moves needed the 2026-11-24 screen's script, with its date, holidays and tickers hard-coded. | `tools/implied_move.py`: JSON in, Markdown or JSON out, no network; NYSE holidays computed by rule (2026–2027 tested). A test rebuilds all 12 two-expiry rows of the 2026-11-24 screen from its raw CSVs and matches the published moves, bands and grades (SKHY and SNDK are real shock-regime cases). Skill, playbook, market-scanner and routine point to it; the screen folder is unchanged. |
| `sync_watchlist.py` would raise IndexError on a rated row whose folder had no report; `csvrow.py` accepted a row with a raw line break (it would split the CSV row); `update_report.py` raised AttributeError when the previous report's title wasn't `# Name (TICKER)`. | Each is handled with a clear result or error; one regression test each, all failing on the old code. |
| CI ran only the unit tests; the validators ran only by hand. | `.github/workflows/tests.yml` also runs compileall, `check_coverage.py`, `check_daily.py` (latest day), `check_report.py` on every folder and `calibration_audit.py`, on Python 3.11 and 3.13. |
| The repo's `.mcp.json` declared a second, unauthenticated `metricduck` HTTP server, which only produced sign-in warnings next to the working claude.ai connector. | Removed; root README data-sources table refreshed from `tools/connector_playbook.md`. |
| `portfolio/watchlist.md`'s candidate notes still said ACGL had an ethics hold, HALO's US royalty drop was in 2027, and KURA's ASH data was "early December". | Synced with `master.csv` and the handoff (ACGL cleared 2026-11-26; HALO US drop 2029 and the 2026-11-30 UK trial; KURA 2026-12-12 est.). |
| MSFT's Bad case has a higher year-3 margin (14%) than Weak (12%). Checked: intentional, logged in `coverage/MSFT/sources.md` on 2026-11-25 (Bad cuts capex to 38.9% of revenue when AI demand disappoints; Weak keeps it at 40.9%). Bad is still the worst case by price (lower growth and a 22x multiple). | No model change. Recorded in the handoff. |

## 2026-11-28: generational all-market upgrade (macro regime and analogs, base rates, real assets, sum-of-parts, discrepancy and dislocation radar, portfolio stress)

No model input, rating or buy window changed. Every new number comes from the repo's files, the connector replies logged in `framework-v2/logs/2026-11-27/connectors.md`, or the Base Rate Book PDF (exhibit and page cited in `tools/base_rates.py`).

| What happened | Rule or fix |
|---|---|
| Massive's five `/fed/v1/*` endpoints were all on plan, but a reply drops every column that is empty on all its rows (the first funding call returned only IORB, on rows dated 2026-11-29 and 2026-11-30, after the market date). | `tools/macro_regime.py` parses every field as optional, never uses a row after its as-of date, and records replies only through `record` (rule 50). Tests cover the dropped columns, the future rows, aliases and refused payloads. |
| My first draft of the connector log said the missing 2025-10 CPI and unemployment were "the 2025 federal shutdown": a reason from memory (rule 1). | Rewritten as "cause not checked". |
| Massive's `cpi` (324.245 for 2025-09) and the archive's BLS CPI-U NSA (324.8) are different series. | Year-over-year is computed within one series only; the trend falls back to the archive when the ledger lacks the month 24 back (rule 50). |
| The brief asked for Mauboussin base rates. A web fetch of the PDF returned undecoded bytes. | Extracted locally (`pdftotext`, isolated folder); the 3-year column of Exhibit 4 was parsed by code, not typed. The $325–700M column sums to 92.7% as printed: kept as printed, normalized in use, and tested. The margin section gives persistence (r = 0.79 three years out), not a distribution, so the +500bp flag is labelled JUDGMENT (rule 51). |
| First base-rate run: MSFT's Expected exit (32x, a 3.12% FCF yield) is below r_f − 1% (3.85%) with 14% year-3 growth, and its 12.9%/yr real revenue CAGR is top-decile for >$50B companies (9.8% of the class); ACGL, AX, HCI and NMIH Bad cases exit above Gordon-fair P/TBV. | Findings for the reports, not rating changes. MSFT needs a "Base rate:" line in `coverage/MSFT/sources.md` at its next refresh (handoff). |
| The analog engine first matched months; 1979–81-style runs would count as dozens of draws. | Episodes (24-month gap), next-month entry, causal CPI and CAPE lags, and a relaxation ladder; today's strictest set with ≥ 5 episodes is rates direction + inflation band (10 episodes); the CAPE-matched set has 4 (rule 52). CAPE after 2023-09 is a range (earnings held flat vs grown at their 10-year real rate). |
| The brief called the daily pulse "zero extra calls" and the workspace "64 MB". The grouped bar has no previous close, and the live workspace reported 32.0 MB compressed / 250 MB uncompressed; stored columns are `T, v, vw, o, c, h, l, t_2, n` (my first SQLite fixture had both `T` and `t` and failed, which is how the rename was found). | Pulse documented as one extra call; fixture and budget use the stored schema and the measured cap (rule 53). |
| The first live pulse flagged a symbol at −28.9% on 113.65x volume; its previous session traded about $10k. | The baseline must clear the same $1M floor; regression test (rule 53). With it: no extreme air-pocket on 2026-11-27. |
| Two existing tests assumed facts the brief changed: every `engine/examples/*.json` is an engine model, and lens F is invalid. | The example tests skip only `sotp-*.json`; the invalid-lens case is now I (A–H are facets). Both keep their intent. |
| My own first test of episode clustering expected the wrong answer (a 23-month step is the same episode). | Caught by the run; test corrected. |
| Writing the handoff I typed "Brent − WTI $29.20, the widest since 1987" from the 100% percentile cell; the archive has 5 wider days (the widest $37.62 on 2026-10-02, two in September 2011). My first correction then guessed the dates before reading the output. | Rule 18 covers handoffs too: a superlative or a count is computed and read before it is written. Both lines now quote the computed list. |
| Legacy names: DECK, DHR, GNTX, GRBK, NFLX and PCTY all had 2026-11-27 closes. A simulated promotion in a copy left the valued rows byte-identical, exit 0, `history.csv` unchanged. | Promoted to `LEGACY_REVALUE` (byte-level, 8 rows changed with INTU and EIKN); INTU moved to `EXCLUDED` with its FTC finding (2024-01-22, until 2027-01-22); EIKN noted as a Small-Cap Tier candidate pending a re-measured market value and a verified 20-day ADV (I first dated its $299.9M to 2026-10-13; it was written into `master.csv` on 2026-11-25, and the 2026-10-13 report says about $380M: corrected). The 2026-11-27 report changed only in its not-valued rows; two further runs are byte-identical (rule 54). |

**Signal Lessons:** none (no event outcome this session).

## 2026-11-28: live activation (2-year daily betas and correlations, 22-ETF tape, catalyst radar, HCI sum of parts, KURA implied move, first all-market sweep)

No model input, rating or buy window changed. Massive: 25 calls in 5 batches of 5 (logged in `framework-v2/logs/2026-11-27/connectors.md`, every table dropped). The user's four decisions were locked in: the widened-universe wording, the judgment thresholds, the 2-year daily bars, and base-rate findings as advisory only.

| What happened | Rule or fix |
|---|---|
| Spot VIX (`I:VIX` index bars) came back `NOT_ENTITLED`. | Recorded as "not on plan" in the pulse, the playbook and the handoff; the regime keeps the dated archive VIX (2026-09-22, marked stale). No proxy level was written. |
| 6,000+ daily closes had to reach the repo without being pasted or retyped. | SQL aligned each name to SPY's trading-day rank and returned one string plus count, sum and position-weighted checksum; the files were rebuilt and all three re-checked (rule 55). |
| My first `update_bars.py` draft wrote `f"{close:g}"`, which keeps only 6 significant digits (a 1,234.567 close would be stored as 1234.57). | Caught in review before any write: the tool copies the close string as written; a test checks `12.340` survives (rule 55). |
| `discovery.py add` raised `lens 'JKHY' is not one of A, B…`: I passed the ticker before the lens. | The tool refused the row and wrote nothing; re-run in the documented order. The validation worked as designed. |
| Typing the HCI sum-of-parts cross-checks, I wrote 249.20, 872.08 and 449.48; the computed values were 249.21, 872.07 and 449.47. | Rule 18 again: every number in `sources.md` re-computed and copied from the output. |
| The sweep's triage printed "no open-market insider buying" for names whose insider field was blank (not measured). | `tools/discrepancy.py` now says "insider buying not measured"; regression test (rule 56). |
| The radar's first draft marked 9 of 12 names "model changed" because buy-below drifted by cents with the price (e.g. MSFT 232.19 → 232.20). | 1% threshold plus a price-only column; regression test on MSFT (rule 56). |
| Five existing tests encoded facts this session changed: EIKN `OUT_OF_UNIVERSE`, betas "ASSUMED", "no sotp.json anywhere", a regime Mock without `tape`, and the 2026-11-27 daily report's bytes. | Each test updated to the new fact with a dated comment; the sotp test now uses an empty temp root, and a new test runs the real HCI file. The daily report was regenerated (only the EIKN and KURA not-valued rows changed) and a second run was byte-identical with 0 history rows. |
| Writing the handoff's sweep table from my working notes, I first wrote that FOXA's Roku merger was "rejected" with a "DOJ second request", called JKHY's 17.7x EV/FCF "at the close", and gave MTDR and ALVO reasons that differed from their `discovery_log.csv` rows. The 8-K says the merger **closed** on 2026-11-06, no second request is in any saved file, and 17.7x is at the 2026-11-25 close. | Caught by re-reading `8k-disclosures.md`, `facet-b-screen.md` and `discovery_log.csv` before the commit; every row rewritten from those files. Rule 18 covers handoffs: verdict text is copied from the logged row, not recalled. |
| KURA's `master.csv` next step still said "Measure implied move" after it was measured. `check_coverage.py` checks finished steps only for covered names, so it could not catch this. | Rewritten the same day (byte-level, CRLF kept). Known gap: unvalued rows have no finished-step check. |

**Signal Lessons:** none (no event outcome this session). One lead to test, not a lesson: SEIC and TROW, two asset managers, move together (daily ρ 0.64 over 500 days), so they count as one exposure in the stress view.

## 2026-11-28: final decisions locked (JKHY accepted, HCI hold cleared, zero open decisions)

| What happened | Rule or fix |
|---|---|
| The user accepted JKHY. A `CANDIDATE` row needs a close in that day's `watchlist/prices/` file, or `daily_watch.py` reports a data problem and exits 1 (read in the code before writing the row). | One Massive daily-bar call gave the 2026-11-27 close ($182.035, matching the saved 2-year pull) and day value; the row carries its own source. `master.csv` (CRLF), an `Unscored` compounder row (`tools/csvrow.py`) and a `promoted` discovery row (`tools/discovery.py add`; the staged row stays) were added the same day, as rule 13 and `check_coverage.py` require. |
| The user cleared HCI's sum-of-parts hold. | `hold_reason` removed from `model.json` with no other input changed; logged in `sources.md`; `tools/update_report.py` wrote `report-2026-11-28.md` with the sum-of-parts table (0 untraced numbers); `tools/sync_watchlist.py` moved the watchlist and calendar rows to it. The engine still rates HCI WATCH on Gates 2 and 3 with no buy window; a test pins that. |
| The user declined the Massive upgrade and made the 2026-11-25 policies permanent. | Recorded as rule 57 and in the handoff's decision table; `config/framework.yaml` exclusions unchanged. |

**Signal Lessons:** none.

## 2026-11-28: Saturday scheduled re-run (first accession-deduplicated filing sweep)

| What happened | Rule or fix |
|---|---|
| The stored task prompt asked to fetch `claude/gifted-mayer-dma6a6`, which no longer exists on the remote. A `git fetch origin a b c` with one missing ref fails as a whole, so nothing was fetched and the checkout of our branch failed too. | List the heads first (`git ls-remote --heads origin`), fetch only those that exist, and note the missing one in the handoff. `tools/session_guard.py` (step 0) already does this and exited 0. Nothing was merged blind. |
| The first accession sweep nearly called AII's 10-Q "new": `sources.md` cites it only inside its EDGAR URL (`000200758726000136`, no dashes). | Deduplicate on both spellings (dashed and dashless) across `coverage/`, `screens/`, `watchlist/` and `logs/`. |
| A Saturday run has no new close: `market_date.py` returns Friday, which an earlier run already processed. | The re-run is a check, not a rebuild: `daily_watch.py` came back byte-identical with 0 history rows, the prices file and tape were not re-pulled, and the run's step forward was the filing sweep (watermark now set). |

**Signal Lessons:** none.

## 2026-11-28: watchlist expansion blitz #1 (every facet covered; GNTX underwritten)

No existing model input or rating changed (the 12 earlier `model.json` files are untouched). Massive: 23 calls (5 batches: 5, 5, 5, 4, 4; the one grouped bar inside batch E), every raw summary saved in `framework-v2/screens/2026-11-28-watchlist-expansion/` before the next batch, every table dropped. `master.csv` 38 -> 47 rows; GNTX valued (WATCH).

| What happened | Rule or fix |
|---|---|
| The brief described SPG as "11 insider buyers $461k". The saved Form 4 file shows 11 buyers totalling $460.7k, all on 2026-10-01 at one price ($202.78): a plan-style purchase, not conviction buying. $461k belonged to STC. | Checked against `form4-clusters.csv` before use; SPG's insider signal is labelled plan-style in the triage input (rule 58). |
| Massive's 2-year daily window now starts 2024-11-29 (500 rows), not 2024-11-27: the plan's limit rolls with the calendar. | Noted in the raw summary; GNTX's bars file starts 2024-11-29 and `portfolio_stress.py` aligns by date. |
| A MetricDuck 18-month price window costs about 10k tokens. Pulling them for every finalist would have crowded out the underwriting. | Full windows for GNTX and NFLX (window 1); DECK recorded as a bound (its 2-year fall already needs a 4.38x asymmetry); the other new candidates carry "2 years only; fill years 3-5 when valued", the existing `master.csv` convention. Said plainly in the handoff. |
| Massive 8-K Disclosures with `tertiary_category=quarterly_earnings` for January-March 2026 came back EMPTY. | Last year's release dates came from MetricDuck `get_company_events` instead (rule 44 basis: release + 52 weeks). |
| STC topped the triage (65.0), but on a P/B proxy (0.89x) that overstates its discount (title-agency goodwill) and a 2-year drawdown. | GNTX (63.3, measured inputs, verified 5-year drawdown) was underwritten instead; STC staged as CANDIDATE with "tangible book from the 10-Q" as its next step (rule 58). |
| GNTX's first engine run: price inside buy-below (expected 16.7%/yr, compounded 12.6%/yr) but gate 4 fails (Bad -33% vs the real -44%); no buy window. | Inputs frozen after the run: the Bad case (the FY2022 trough margin at today's weakest-peer multiple) was not deepened to open a window. WATCH stands. |
| `tools/report_pdf.py` needs the Python `markdown` package, missing in a fresh container. | `python3 -m pip install markdown`; PDF rendered (4 pages). Added to the handoff's known gaps. |
| Four tests encoded facts this session changed (GNTX no longer LEGACY_REVALUE; 12 -> 13 valued names; the first scored name adds the Quality column) and one radar test sorted a None change (GNTX has one history date). | Each updated with a dated comment; the radar test now checks that a None change sorts last, which the tool already did. |
| I wrote "26 Massive calls" in the lessons, handoff and connector log; the batches add to 23 (5, 5, 5, 4, 4), with the grouped bar inside batch E. | Caught re-reading the batch list before the commit; all three corrected. Rule 18: a count is added up from the log, not recalled. |
| Calibration shows research age -1 day for GNTX and HCI: research dated 2026-11-28 against market date 2026-11-27. | Cosmetic; left as is (no engine or tool change this session). |

**Signal Lessons:** none (no event outcome). Watch: STC (title) fell -46% in 2 years while TTM revenue grew 20.6% and 5 insiders bought in October 2026: test at its valuation whether the market is pricing a housing-cycle trough.

## 2026-11-28: lessons review before the merge to main

A review of the 2026-11-28 sessions (live activation, final decisions, expansion blitz). Each lesson now lives where the work is done, not only in this log.

| Lesson | Folded into |
|---|---|
| Proxies rank, measured inputs decide; check a brief's claims against the files (rule 58) | `framework-v2/watchlist/DAILY_ROUTINE.md` step 5 (Tier 2); the market-scanner agent |
| Measure what you value, bound what you screen, recount before you report (new rule 59: three recalled-number slips in one day) | Same two places; the digest |
| Net cash can sit in debt securities; acquired quarters inside TTM growth; next-event basis from `get_company_events`; Massive's 2 years roll with the calendar; the PDF tool's `markdown` dependency | `valuation-3y` skill, "Traps seen before" |
| Cheap data shapes: ticker-list screens, verbose replies, SQL summaries of daily bars, one grouped bar for new closes, the empty 8-K results filter | `framework-v2/tools/connector_playbook.md`, "Cheap data shapes" |
| A fresh container could not render a PDF | `requirements.txt` now lists `markdown` (CI installs it on 3.11 and 3.13) |

**Signal Lessons:** none (no event outcome yet). Rules 1-58 unchanged; rule 59 added.

## 2026-12-01: SBC Medical Group Holdings valued (first Small-Cap Tier name; first Monte Carlo layer)

A user brief asked for a full 3-year report on SBC with third-party reports (LSEG, SmartConsensus, Morningstar) to verify against the filings, and a 10,000-path Monte Carlo on top of the engine. Engine: **WATCH**, buy-below $4.70 vs $5.97, no buy window (Bad −54% vs −70% since listing), plus an ethics hold for the user (a run-off patient-loan book). `coverage/SBC/`.

| What happened | Rule or fix |
|---|---|
| `python tools/check_report.py coverage/SBC/report-2026-12-01.md` (the brief's form) raised IndexError: the CLI took only a folder. `tools/report_pdf.py` had the same gap. | Both accept a report path alone; a test pins that the two forms agree. No engine change. |
| Adding the 14th valued name failed 7 tests: no close in the latest prices file, no `history.csv` row, no bars file, and four tests that count valued names; one test forbade `small_cap` in any model. | Followed the JKHY and GNTX precedents (close added with its source on the row, `daily_watch.py` re-run, two runs byte-identical); bars backfilled by checksum; counts updated with dated comments; the small-cap test now lists the tier's names with the measured reason. Rule 60. |
| SBC listed 2024-09-18 through a SPAC; IEX shows SPAC-era prints up to $16.95. | `listed_on` is the first day as SBC; the pre-merger prints are a recorded sensitivity (−83.07%), not the drawdown. Skill trap added. |
| TTM operating cash flow ($102.21M, 52.62% of revenue) was flattered by a Q4 2025 reversal of 2025's related-party working-capital build. | fcf0 = the 8-quarter average FCF after stock pay; the base-rate margin FLAG (+730bp) is answered as cash conversion recovering, with the reversible fee level in the Bad case. Rule 61. |
| Morningstar showed 5 stars / $8.33 and 2 stars / $5.65 in one PDF; LSEG, SmartConsensus and Morningstar used three different share counts. | Reconciled in `coverage/SBC/sources.md` (a timing artifact across the Q3 release; stale counts from 2024-09-30 and 2024-12-31); none used as an input. Rule 61. |
| The Monte Carlo mean ($6.62) sat below the engine's E[V] ($7.15). | Bridged in the summary JSON: convexity +$0.32, full co-movement of the engine's scenarios +$0.43, discreteness +$0.18. The engine's four scenarios are comonotonic; a simulation with partial correlation is lower by construction. |
| The Massive workspace expired after an hour mid-session. | Re-stored the tables; queries that feed files are re-run in one block before writing. |

**Signal Lessons:** none (no event outcome). Watch: the SBC data breach of 2026-11-16 (1,624,000 people; TV advertising paused) in the FY2026 results, 2027-03-26 (est.).

## 2026-11-30: daily routine missed (caught up 2026-12-02)
- **What went wrong:** no scheduled run on Monday 2026-11-30 or Tuesday 2026-12-01 (the 2026-12-01 session was an on-demand SBC valuation). Nothing in the repo said so except the handoff's own note.
- **Fix:** both days caught up on 2026-12-02 from three Massive grouped bars (2026-11-27 for the pulse baseline, 2026-11-30, 2026-12-01) and six Fed calls, through `python3 terminal.py daily --date <day>` (bars verified against the closes, two runs byte-identical). `python3 terminal.py doctor` now lists every missed trading day between the latest prices file and the market date (rule 65).
- **Carried, not done:** the HALO UK trial start (EVENT PASSED since 2026-12-01) and the first weekly calibration audit.

## 2026-12-01: catch-up run and the v2.1 rescue (written 2026-12-02)
User brief: stabilize framework-v2 and upgrade it to v2.1 (unified terminal, trough-floor Gate 4, present-day FMV, core Monte Carlo, management-behaviour report section), re-value SBC on it and catch up the missed days.
- **Path fragility:** `python3 framework-v2/tools/check_report.py coverage/SBC` failed from the repo root (the argument was read against the shell's directory). Fixed: `tools/_paths.py` resolves a ticker, folder or report path from anywhere; wired into `check_report.py`, `report_pdf.py`, `check_coverage.py` and `python3 -m engine` (rule 65).
- **Silent failures:** one blank or non-numeric close stopped `daily_watch.py` with a traceback; `update_bars.py` did the same; `implied_move.py` reported a pasted NOT_ENTITLED reply as a JSON error. Each now reports a named data problem or warning (exit 3 for a connector refusal).
- **Look-ahead:** the macro ledger and the 2-year bars were read in full for past dates, so recording the 2026-11-27 yield on 2026-12-01 changed the 2026-11-27 regime and base-rate output. Fixed with point-in-time reads (rule 63).
- **Hygiene:** `json.load(open(...))` in the engine CLI and two SQLite connections left open (ResourceWarnings in every test run); an unused import; `tools/gen_reports_2026-11-24.py` would have overwritten six `sources.md` files from any directory: it now refuses unless asked explicitly; `report_pdf.py` ran 3-space nested bullets into their paragraph.
- **Brittle tests:** seven tests typed coverage counts, bar counts, a tape line number and catch-up dates (rule 64); one replayed a historical daily report as a fixture.
- **Monte Carlo:** the SBC one-off needed scipy (absent); promoted to `engine/montecarlo.py` (numpy and the standard library), which rebuilds the one-off's paths to 5e-7 with the breach reserve off. A new test found that a partial `mc_config` raised KeyError: undrawn inputs now keep the base scenario's value.
- **Gate 4 (rule 62):** the legacy test failed SBC because its price had already fallen; under v2.1 SBC passes (Bad $2.77 vs floor $3.37) and stays WATCH on buy-below, compounded return and the analyst hold. Legacy models keep the old test until migrated (no rating or report of theirs changed).

**Signal Lessons**
- SBC (8-K 0001193125-25-318331; DEF 14A): in the Waqoo deal public holders were offered ¥1,900 a share while the controlling CEO sold his block to SBC at ¥1,445 (23.9% less), and the 2025 aircraft sale to his association was repriced about $10.35M in SBC's favour. One company only: a related-party transfer that favours the listed company is evidence against tunnelling, not proof. Needs a second company before it becomes a rule.

## 2026-12-02: second session (backlog cleared, v2.1 decisions locked, GNTX migrated)
- **Backlog:**
  - HALO: the UK trial on EP 347 recorded from the 2026-07-20 Patents Court judgment ([2026] EWHC 1838 (Pat): listed from a 2026-11-23 window, 15-day estimate); no report of the first day found; next step 2026-12-18 (est.); the EVENT PASSED alert is cleared.
  - Weekly calibration run: 0 of 17 predictions scored yet.
  - Massive 8-K Disclosures: nothing new since the watermark.
  - Funding: SOFR − IORB +12bp on 2026-12-01 after +13bp on 2026-11-30, so the flag is two prints, not one month-end print; credit does not confirm; the 2026-12-02 print decides.
- **Decisions (user):** 2.5% loss budget kept (`size_cap` added to size a failing name down); SBC's judgment inputs kept; GNTX migrated first.
- **SBC loan book:** the filings give the terms (unsecured, interest-bearing, issuance fees amortized into interest, provisions and reversals) but no APR, fee size or charge-offs: the rule 57 call stays with the user on what is disclosed.
- **Mistake found and fixed:** `engine/montecarlo.py` dropped `dividend_payout_of_fcf` (rule 67); SBC unaffected; regression test added. A test that assumed GNTX had no `mc_config` was rewritten to build its own model (rule 64).
- **GNTX result:** BUY by the engine at $19.89. Its own cross-checks disagree at the margin: the simulated median FMV_0 buy-below is $19.42, the simulated mean is a 14.5%/yr return, the Expected case sits at percentile 79.4 and the hurdle depends on Strong. The engine decides. The report says plainly that the margin is thin, and the implied move is due by 2026-12-30.

## 2026-12-02: v3 simplification (one goal: fair value vs price)
User brief: "Make this system simpler and more effective. One goal: find undervalued companies and measure their fair value relative to the current market price, nothing else. Every Monte Carlo shall assist in that."
- **What the system now does:** `engine/value.py` measures each company's fair value today (its model's 3-year value discounted at the cost of equity), and one generic Monte Carlo turns its scenarios into a distribution, the chance it is worth more than its price and a verdict. `terminal.py` has three commands: `board`, `value`, `check`.
- **Removed (kept in git history at 906f43a):** the eight buy/watch gates, buy-below and trim-above, buy windows, loss budget and size limits, events and implied moves, the scorecard, macro regime and tape, base rates, discrepancy triage, dislocation SQL, compounder scores, discovery log, portfolio stress, catalyst radar, calibration audit, daily alerts and daily reports, drawdown anchors, the report template and tracer, three agents; 20 tools, 6 test files and the ledgers they wrote. The old narrative reports moved to `framework-v2/archive/reports/`.
- **Kept:** the four engine models, every `model.json` (gate-only fields stripped), every `sources.md`, `master.csv`, the daily prices, the ethics exclusions, the screens.
- **First board (2026-12-01 closes):** 0 UNDERVALUED, 11 FAIRLY VALUED, 3 OVERVALUED (TROW, SBC, MSFT); GNTX ranks first (60% chance it is worth more than $19.89; median fair value $22.42). Under the old gates GNTX was a BUY: the simpler measure says its edge is thin, which is what its old cross-checks said.
- **Determinism:** every card is byte-identical across Python 3.11 / numpy 2.4.6 and Python 3.13 / numpy 2.5.3, so CI can compare the committed cards with a fresh run.

## 2026-12-02: SBC ethics review and Monte Carlo audit (user request)
- **SBC loan book, now quantified from the filings:** lender Medical Payment Co., Ltd. (75% owned); $15.4M, $20.5M and $14.2M of treatment financed in 2023-2025; implied yield about 6-9% a year (interest income ÷ average book; the APR itself is not disclosed); credit-loss provisions about 1-3%; interest income at most 0.7% of revenue; stopped November 2025, reason not given; licence status not found (registries are form searches). No regulator finding. The question stays with the user (rule 24) with two options: clear with re-open triggers, or exclude as a precaution. Today it changes nothing: SBC is OVERVALUED.
- **Monte Carlo audit (SBC, then all 14):** numerically sound (seeds, 200,000 paths, ladder mean within 1% of the scenario-weighted value at correlation 1). The levers are judgment: input correlation (SBC 9%-27%), cash haircut (11%-28%), scenario chances, multiples. Across the board only SBC and TROW change verdict between correlation 0 and 1. Change: every card now prints the chance at both ends and whether the verdict holds; the board marks the ones that do not (rule 69).
- **Mistake caught by a new test:** biotech cards said "inputs drawn along the scenario ladder with correlation 0.60"; biotech samples its drug outcomes. The card now says so.
- **Source discipline:** two figures in the first draft of the ethics notes were pinned to URLs seen only in search summaries; they now cite the 8-K, or say the source page was not confirmed (rule 32).

## 2026-12-01: the missed Monday run (parallel branch claude/cool-brown-mganav, merged 2026-12-02)

*Merged after v3. Its fixes (`tools/session_guard.py` MISSED SESSIONS, nine invariant tests, the macro ledger) were in files v3 removed, so only the lessons are kept; the code is in history at 8efea64. v3's `terminal.py check` and this file's 2026-11-30 entry cover the missed-day problem.*

| Mistake | Fix |
|---|---|
| No run on Monday 2026-11-30: no prices file, no log, no commit. The weekly macro snapshot and calibration ran a day late, and HALO's 2026-11-30 trial date passed with nobody recording it. Nothing in the repo said a session was missing; the next run only noticed because the latest handoff was dated 2026-11-27. | `tools/session_guard.py` now prints `MISSED SESSIONS` (weekdays with no `watchlist/prices/` file between the last one and the market date); `DAILY_ROUTINE.md` step 0 says what to do (weekly steps owed by a missed Monday; events on missed days are EVENT PASSED). Regression test `MissedSessionsTest` (fails on the old code: no such function). |
| **Nine repo-state tests were pinned to the 2026-11-27 data** (the 10Y "4.85%", 500 SPY days, a 2-date tape, 501 bars, HALO "3 days", tape line 46, the 2026-11-27 daily report bytes). The first daily run after they were written appended data as the routine requires, and step 9's "every test must pass" failed on correct data. | The 9 tests now check invariants: values are derived from the ledger rows on or before the as-of date, counts are lower bounds plus the appended rows, the idempotency test uses the newest prices file, the radar test reads HALO's date from `master.csv`. Each still fails on the bug it was written for (later-dated rows used; a duplicate tape row; a missing bars file). **Rule: a test on repo data asserts what must stay true as the routine appends, never today's count.** |
| The scheduled prompt still fetches `claude/gifted-mayer-dma6a6`, which is gone from the remote (second run in a row). | User action, repeated in the handoff. The run dropped the missing ref and carried on; `session_guard.py` already finds any diverging `claude/*` branch. |

**Observation, not yet a lesson:** the `funding_stress` flag (SOFR − IORB ≥ 10bp, threshold locked 2026-11-28) switched on from one print, +13bp on 2026-11-30, a month-end date; on 2026-11-23 and 2026-11-24 SOFR was 3.92 and 3.94 against IORB 3.90 (+2 and +4bp, `macro/snapshots.csv`). Whether month-end prints should be skipped is a threshold question for the user, not changed here.

**Signal Lessons:** none (no event outcome yet; HALO's trial has no result).

## 2026-12-03: daily run for the 2026-12-02 closes

| Mistake | Fix |
|---|---|
| A fresh container had neither numpy nor pytest; the first `terminal.py board` failed with a traceback and `check` said NEEDS ATTENTION. pytest was not in `requirements.txt` (rule 65). | `pytest>=8.0` added to `requirements.txt`; run `python3 -m pip install -r requirements.txt` at session start. |
| `master.csv` had KURA's ASH date as 2026-12-12 (est., from a third-party abstract list); the 10-Q gives the KOMET-007 poster as 2026-12-14. | Event dates come from the filing or the company release; the row now says 2026-12-14 and that the oral dates are unconfirmed. |

## 2026-12-04: daily run for the 2026-12-03 closes

| Mistake | Fix |
|---|---|
| The scheduled prompt's single `git fetch origin claude/cool-brown-mganav main claude/gifted-mayer-dma6a6` failed outright ("couldn't find remote ref") because the gifted-mayer ref is gone, so nothing was fetched, and the follow-on `checkout`/`merge` of `origin/claude/cool-brown-mganav` failed too. Caught at once; fetched each ref on its own. | Fetch each named ref separately (`git fetch origin <ref>`), so one missing ref can't block the others; check `git ls-remote origin` before saying a branch is gone. The prompt fix stays a user action (handoff). |
| TIPT's `master.csv` note said `coverage/TIPT/sotp.json` held a first sum-of-parts; no such file exists in any commit (`git log --all -- coverage/TIPT`). | A pointer to a file is checked before it is relied on; the TIPT row now points at the card. |

**Valuation note (TIPT):** a cash-rich company at 0.72x book is not cheap by itself. At a 10% cost of equity, book that earns ~2% on idle cash is worth less than book. The value depends on the ROE of capital not yet deployed, and the Rule 3a-2 clock pushes management to deploy it.

## 2026-12-05: daily run for the 2026-12-04 closes

| Mistake | Fix |
|---|---|
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (fifth run in a row); the first `checkout` of `claude/cool-brown-mganav` failed because nothing had been fetched. | Same fix as 2026-12-04: fetch each ref on its own. Still a user action. |
| The 2026-12-02 value screen listed GAP at a 5.9x P/E. That P/E came from about $683M of pre-tax one-offs in 9M FY2026 (net IEEPA tariff recovery $420M, interchange-fee gain $313M, less a $50M gift). Normalized, GAP is at 9.7x EV / owner FCF and comes out FAIRLY VALUED (26%). | A trailing P/E or FCF yield on a screen is checked against the 10-Q's MD&A for one-offs before the name is called cheap. 2026 tariff refunds will inflate many importers' trailing figures (rule 6: screen on owner FCF). |

## 2026-12-06: weekend run for the 2026-12-04 closes

| Mistake | Fix |
|---|---|
| The 2026-11-28 triage passed STC as a financial at "P/TBV 0.89 vs Gordon fair 1.31". Tangible equity is negative (-$35.8M at 2026-09-30: equity $1,673.6M less goodwill $1,418.0M and intangibles $291.4M); the 0.89 was price to total book. Valued on owner FCF instead, it is FAIRLY VALUED (29%), not cheap. | Before a financial goes forward on P/TBV, subtract goodwill **and** intangibles from the latest 10-Q (rule 34). Negative or tiny tangible book means rule 15: the book model doesn't fit, value it on owner FCF. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (sixth run). | Same as 2026-12-04: fetch each ref on its own. Still a user action. |

**Valuation note (STC):** for an insurer valued on cash flow, count only cash the parent can use as net cash. Statutory reserve funds ($511.5M) and underwriter investments back the claims reserves and their income is already in operating cash flow; counting them too would count it twice.

## 2026-12-07: Monday pre-market run for the 2026-12-04 closes

| Mistake | Fix |
|---|---|
| The 2026-11-28 triage passed KRT as a compounder at "owner FCF yield 9.6% + growth 11.0%". The TTM FCF held a one-off $25.192M IEEPA tariff refund (cash received 9M 2026) and a 56.6% gross-margin Q2. Without it, owner FCF is $32.86M (6.5% of sales; 4.6% yield at $36.65), and the Q3 run rate is lower still. KRT comes out OVERVALUED (18%). It is the third importer in a row (GAP, STC's book, KRT) whose screen figure was a one-off. | Same rule as 2026-12-05, now confirmed: before valuing any importer, search the latest 10-Q for "IEEPA" and remove the refund (principal and interest) from both earnings and operating cash flow. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (seventh run). Its rule 46 `tools/session_guard.py` no longer exists (rule 46 was retired in v3). | Fetch each ref on its own. Dropping the ref from the prompt is still a user action. |

**Ethics note (KRT):** read the 10-Q's commitments note, not only the legal-proceedings item. KRT's "Legal Proceedings" says nothing material; Note 14 holds a CBP evasion determination (EAPA 7796) whose text calls the entries "material and false". A trade-law finding of false statements to a regulator isn't covered by the 2026-11-26 precedent, so it is a `hold_reason` and a question for the user.

## 2026-12-08: Tuesday pre-market run for the 2026-12-07 closes

| Mistake | Fix |
|---|---|
| JKHY's screen row (2026-11-28) used "owner FCF yield 5.4%". Feeds compute FCF as OCF - capex ($717M TTM), but Jack Henry also capitalizes software development ($184M in FY2026) in investing cash flow. The company's own FCF ($552.8M TTM) takes it out; owner FCF after proceeds and stock pay is $496.4M, so the yield at $173.63 is about 4.0%, not 5.4%. The name comes out FAIRLY VALUED (28%). | For any software or processing company, rebuild FCF from the release's own FCF table (`earnings_gaap_reconciliation`, "Calculation of Free Cash Flow") and subtract capitalized software, as rule 12 says. Before valuing ADSK, INTU, VEEV, PCTY, FICO or DUOL, check their investing cash flow for capitalized software. |
| The first fcf0 in the JKHY model ($485.4M) was arithmetic done in my head; the script gave $484.71M. Caught before the first run. | Rule 59: compute every model input with code before writing it. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (eighth run). | Fetch each ref on its own. Still a user action. |

## 2026-12-09: Wednesday pre-market run for the 2026-12-08 closes

| Mistake | Fix |
|---|---|
| The first board at the 2026-12-08 closes showed LULU UNDERVALUED* (75%) on the 2026-12-02 model, while LULU had already filed Q3 results after that close (8-K and 10-Q 2026-12-08: Q4 guide -14% to -17%, margin propped by tariff refunds). Re-valued on the filings, it is FAIRLY VALUED (45%). A verdict from a model older than the company's latest filing is stale. | Before reading the board, run `list_recent_filings` for every covered name since the last run. A name with a new 10-Q, 10-K or earnings 8-K is re-valued before its verdict is reported. |
| The first sources draft of LULU's fcf0 inputs (D&A, capex, share counts) used rounded figures from memory of the tables; the coded figures differ by up to $17M on D&A. fcf0 ($950M) was unchanged. | Rule 59 again: compute every input in code and paste the printed values. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (ninth run). | Fetch each ref on its own. Still a user action. |

## 2026-12-10: Thursday pre-market run for the 2026-12-09 closes

| Mistake | Fix |
|---|---|
| VEEV's `master.csv` row was first written with `next_event_date` 2026-03-04, which is last year's Q4 release date and already past, instead of the next one (2027-03-03, est.). Caught by reading the row back before the check. | When a date is "last year's release + 1 year", write the computed date and keep last year's date only in the label. Read the row back after every `csvrow.py --set`. |
| VEEV's capex and excess tax benefit for Q4 FY2026 weren't in this pull (MetricDuck has no capex concept for Veeva; the release gives 9-month columns only). Both are small (about $43M together vs fcf0 $933M) and are labelled ESTIMATE as 9M x 4/3. | For a filer whose capex is "long-term assets", take the line from the release cash flow and say when a quarter is estimated. Refine from the FY2027 10-K. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (tenth run). | Fetch each ref on its own. Still a user action. |

## 2026-12-11: Friday pre-market run for the 2026-12-10 closes

| Mistake | Fix |
|---|---|
| NVDA's `master.csv` row said "Value on 3 years" with no warning, while the stock had fallen 25.6% in a month on a late 10-Q, material weaknesses and an investigation of the CEO. A candidate row older than the company's latest filings can hide an eligibility question. | Before valuing a candidate, read the latest 10-Q's Item 4 (controls) and the commitments note, not only the statements. An open government investigation into disclosures, with no finding yet, is a `hold_reason` and a question for the user (rules 24, 32). |
| MetricDuck's IEX series for NVDA shows $125.65 on 2026-11-20 and $165.19 on 2026-11-23, a 31% two-day swing that no news explains. Not used. | Prices for the model come only from Massive's grouped bar. A MetricDuck close that jumps more than 15% in a day is checked against Massive before it is cited. |
| The NVDA beta (1.5) is a judgment because there is no `bars_2y` file for it. | Measure a beta before a high-beta name's next refresh, or keep it labelled JUDGMENT with its lever result (beta 1.0: 41% vs 35%). |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (eleventh run). | Fetch each ref on its own. Still a user action. |

## 2026-12-12: Saturday run for the 2026-12-11 closes

| Mistake | Fix |
|---|---|
| The first `watchlist/prices/2026-12-11.csv` was written with CRLF line endings, while every earlier prices file is LF (CRLF applies to `master.csv` and the ledgers). Caught by comparing bytes with the 2026-12-10 file before the board ran. | Write prices files with `\n`; compare the first bytes with the previous day's file (`od -c`) when writing by script. |
| SPG publishes no AFFO, and its release's straight-line footnote (D) covers only the joint ventures. A first draft would have deducted only the JV figure. | For a REIT without published AFFO, take consolidated straight-line rent from XBRL `StraightLineRent` and the JV share from the release footnote, and label the result an ESTIMATE. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (twelfth run). | Fetch each ref on its own. Still a user action. |

## 2026-12-14: Monday pre-market run (market date still 2026-12-11), HST valued

| Mistake | Fix |
|---|---|
| A paginated Massive fetch stored page 2 under the same `store_as` name as page 1 (`hst_w`): the table was replaced, not appended (42 rows became 41). Caught because the merged series started in 2025-09; page 1 was fetched again under its own name and the 105-row sum was checked at the source and on disk. | Give every page its own table name (`<t>_p1`, `<t>_p2`, ...) and UNION them in SQL; check the row count against the expected weeks before writing the file. |
| A hotel REIT publishes Adjusted FFO with no capex deducted; using it as AFFO would overstate the cash yield by ~30% (HST: $2.21 vs $1.70). | For hotel owners, AFFO = Adjusted FFO less the stock-pay add-back, one-off items (condo sales, insurance gains) and renewal-and-replacement capex; test "all capex" (ROI included) as a lever. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (fourteenth run). | Fetch each ref on its own. Still a user action. |

## 2026-12-15: Tuesday pre-market run for the 2026-12-14 closes, QNST valued

| Mistake | Fix |
|---|---|
| MetricDuck's QNST `capex` ($2.4M TTM) leaves out internal software development (about $2.8M a quarter, in investing cash flow); FCF from the feed would be overstated by about $9M a year. Caught from the release's FCF table before the model was written. | Rule 12 again, now outside software names: for every candidate, compare MetricDuck capex with total investing cash flow (less acquisitions); a gap means a capitalized line to subtract. |
| The first eligibility search (FTC, AGs, CFPB) found only the 2012 GIBill.com settlement; a second, subsidiary-named search ("Modernize ... telemarketing") found a 2026 NY Department of State consent order. | Search each major subsidiary or brand named in the 10-Q by name, not only the parent. A regulator PDF that WebFetch can't read can often be read with `pdftotext` (save it to its own scratch folder first). |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (fifteenth run). | Fetch each ref on its own. Still a user action. |

## 2026-12-16: Wednesday pre-market run for the 2026-12-15 closes, ZION valued

| Mistake | Fix |
|---|---|
| The ZION build sheet was drafted before the first engine output but saved to `sources.md` only after a print-only run (`python3 -m engine ZION`). No input changed, but the record could not show that the sheet came first (rule 21). | Save the build sheet to `sources.md` before running even `python3 -m engine`; a print-only run counts as the first run. |
| The first ZION eligibility searches named only the parent; the affiliates (Amegy, CB&T, NSB, Vectra, NBAZ) were searched by name only after re-reading the 2026-12-15 lesson. | For a multi-charter bank, search each affiliate bank by name in the first pass (the 10-Q's basis-of-presentation note lists them). |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (sixteenth run). | Fetch each ref on its own. Still a user action. |

## 2026-12-17: Thursday pre-market run for the 2026-12-16 closes, YELP re-valued

| Mistake | Fix |
|---|---|
| YELP's first UNDERVALUED (75.5%, reported to the user 2026-12-16) rested on a model that had never read the company's 2026-11-18 8-K (Item 8.01: ~5% workforce cut, $14-16M cash severance). Adding the $15M as a one-off adjustment ($0.28 a share) moves it to FAIRLY VALUED (74%). The filing predates the 2026-12-02 build; the new-filing check only looks back to the previous run, so it never surfaced. | Before reporting a name as UNDERVALUED, list every filing since the 10-Q its model rests on (`list_recent_filings`, ticker, since the 10-Q date) and confirm each is in `sources.md`. A verdict within 2 points of a threshold is also given the rule-69 lever table before it is reported. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (seventeenth run). | Fetch each ref on its own. Still a user action. |

## 2026-12-18: Friday pre-market run for the 2026-12-17 closes, JANX valued

| Mistake | Fix |
|---|---|
| The JANX eligibility check used one combined search (SEC, FDA, FTC, attorneys general in one query), which rule 41 forbids. It found nothing, but a combined query can hide a hit. | Logged as a limit in `coverage/JANX/sources.md`; re-run as one search per regulator at the next JANX refresh. For a biotech the first pass is: SEC, FDA warning letters, FDA OPDP untitled letters, FTC, state attorneys general, each searched on its own. |
| JANX's best biotech outcome came out exactly at the price ($10.48), so the card's 0% would be about 13% one cent lower. A discrete-outcome model can put a scenario on the price and make the chance jump. | For a `biotech` card, list the scenario fair values next to the price in `sources.md`; if one is within 1% of the price, say the chance is on a knife edge and give both readings. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (eighteenth run). | Fetch each ref on its own. Still a user action. |

## 2026-12-19: Saturday pre-market run for the 2026-12-18 closes, WVE valued

| Mistake | Fix |
|---|---|
| The first WVE eligibility pass ran SEC, FDA warning letters, FTC and attorneys general one by one but left out FDA OPDP untitled letters, which the 2026-12-18 lesson lists for every biotech. Caught before the commit; the search found nothing. | Copy the five-regulator biotech list from the 2026-12-18 lesson into the sources table before searching, and tick each off. |
| The first draft of the WVE price-move table had a 2026-12-16 close "estimated from the 12-17 move" ($2.68), while the real close ($2.67) was already in `watchlist/prices/2026-12-16.csv`. Removed before the commit. | A past close comes from the saved prices files, never back-solved from a percentage move. |
| WVE's verdict (29%) is simply WVE-007's Phase 2 pass chance (28.9%): every fail branch is below the price, every success branch above. One input that is not the catalyst (WVE-006's chance) flips it to UNDERVALUED. | For a `biotech` card, the lever table always includes each non-catalyst drug at the next stage's chance, so the reader sees which chance the verdict rests on. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (nineteenth run). | Fetch each ref on its own. Still a user action. |


## 2026-12-20: Sunday run, market date 2026-12-18 (no new session), FICO valued

| Mistake | Fix |
|---|---|
| The FICO build sheet was fixed in `model.json` before the first run, but `sources.md` was written only after a print-only `python3 -m engine FICO`, the same slip the 2026-12-15 ZION lesson names. No input changed. | Write `sources.md` (inputs, fcf0 arithmetic, build sheet) to disk first, then run the engine. A print-only run counts as the first run. |
| An annuity factor was typed (2.47179) before it was computed; the computed value is 2.48423 ($579.65M, not $576.75M). Caught before the first run. | Every factor in an adjustment label comes from a printed computation, never from mental arithmetic. |
| Found, not yet fixed: the growth engine keeps each year's FCF as cash. When fcf0 adds back after-tax interest (the levered names: STC, FICO), the interest the company actually pays is never subtracted, which overstates year-3 equity by about 3 years of after-tax interest. FICO takes it out as a present-value adjustment ($579.65M); STC's model ($22.9M a year added back) does not. | At STC's next refresh, add the same adjustment or explain why not. Any new model that adds interest back subtracts its present value as an adjustment. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (twentieth run). | Fetch each ref on its own. Still a user action. |

## 2026-12-21: Monday pre-market run, market date 2026-12-18 (no new session), ADSK valued

| Mistake | Fix |
|---|---|
| The scheduled prompt's combined `git fetch` failed on the missing `claude/gifted-mayer-dma6a6` (twenty-first run), and because the whole fetch failed, `origin/claude/cool-brown-mganav` was not created, so the first `git checkout claude/cool-brown-mganav` failed too. Caught by `git ls-remote`. | Fetch each ref on its own, then `git checkout -B claude/cool-brown-mganav origin/claude/cool-brown-mganav`. Still a user action to drop the ref from the prompt. |
| ADSK's trailing-12-month FCF ($2,914M) is higher than its own FY2027 FCF guidance ($2,725-2,750M) because the TTM carries Q4 FY2026, a strong billing quarter. A TTM base would have flattered fcf0 for a name whose fiscal year ends six weeks after the price date. | When the current fiscal year ends within about 3 months and 9 months are filed, take fcf0 from the year (9 months filed + guided Q4, labelled a claim) and show the TTM as a lever. ADSK: 44% on FY2027, 42% on the TTM. |
| ADSK's investing cash flow carries "purchases of intangible assets" ($96M in 9 months, up from $27M), which MetricDuck's capex leaves out. | The 2026-12-15 QNST rule again: compare capex with all of investing cash flow less acquisitions and securities, and subtract capex-like lines. |

## 2026-12-24: Thursday pre-market run, market date 2026-12-23, NFLX valued

| Mistake | Fix |
|---|---|
| NFLX's first engine run used a trailing-twelve-month fcf0 although its fiscal year ends 2026-12-31, a week after the price date, with 9 months filed: the case the 2026-12-21 ADSK rule covers. Caught when reading the last lessons entries before writing this one, i.e. after the first run. Moved to FY2026 (9M + Q4 guide) and logged in "Changes after the first run"; 34% → 37%, and the correlation-0 flip to OVERVALUED went away. | Read the last three dated lessons entries before gathering data, not at the end. Before the first run, ask: does the fiscal year end within ~3 months with 9 months filed? If so, the year is the base and the TTM a lever. |
| The NFLX sources rewrite spliced the new lever table between two section markers in the wrong order and duplicated the "Changes" and "Levers" sections. Caught by listing the headings before the commit. | After any scripted edit of `sources.md`, list its `##` headings (`grep -n '^## '`) and check each appears once. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (twenty-fourth run). | Fetch each ref on its own. Still a user action. |

## 2026-12-25: Friday holiday run, market date 2026-12-24 (half day), PCTY valued
| Mistake | Fix |
|---|---|
| The first money-transmitter search for PCTY surfaced an unnamed 2026 Texas payroll-processor order (2026-008) that turned out to be another company, and only a second, name-only search ("\"Paylocity\" Texas Department of Banking") found PCTY's own order (2025-026, 2025-12-10). A search that combines the regulator type with years can miss the named record. | For any payroll, payments or escrow business, search each state banking regulator by the company's exact name in quotes, then read the order (pdftotext on the saved PDF when the fetch returns binary). |
| The deferred-tax strip in PCTY's fcf0 (−$50.8M, a quarter of fcf0) moved the chance by one point only, because year-3 margins are set by scenario, not carried from fcf0. Strips to fcf0 matter mostly through the year-1/2 path and EV/fcf0 framing. | Still make the strip and show it as a lever, but don't present it as a major driver without the lever result. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (twenty-fifth run). | Fetch each ref on its own. Still a user action. |

## 2026-12-28: Monday pre-market run, market date 2026-12-25 (holiday), GRBK valued
| Mistake | Fix |
|---|---|
| The first GRBK and SPY weekly-bar stores went out as two parallel `call_api` calls with no workspace, so Massive created two workspaces and the two tables could not be joined in SQL (rule 20: one workspace). Worked around by dumping each to a local script. | Make the first `store_as` call alone, then pass its workspace handle to every later store, even ones sent in parallel. |
| Method finding, not a slip: rule 57's 5-year normalized owner FCF values a land-heavy homebuilder (about 10 years of owned lots) at 0.59x book, because land bought ahead turns into cash only after year 3. GRBK's FCF-based median is $27.16 against $46.10 book; with full cash conversion by 2029 it is $51.53. | For builders and other inventory-heavy cyclicals, report the book-value cross-check and a cash-conversion lever on the card's sources, and ask the user whether builders should keep the FCF basis (handoff question 14). |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (twenty-eighth run). | Fetch each ref on its own. Still a user action. |

## 2026-12-29: Tuesday run, market date 2026-12-28, EIKN valued
| Mistake | Fix |
|---|---|
| The first `watchlist/prices/2026-12-28.csv` was written with CRLF endings, while every earlier prices file is LF (only `master.csv` and the ledgers are CRLF). Caught by comparing with `od -c` on the 2026-12-24 file before commit; rewritten as LF and the board re-run. | Write prices files in the same line endings as the previous day's file; check with `od -c` before running the board. |
| Method finding, not a slip: the biotech engine uses one `raise_price` in every catalyst branch. For EIKN, which must raise about 2.2x its market value before year 3, the raise price alone moves the median from $1.79 to $2.74 and the verdict from OVERVALUED to FAIRLY VALUED. | Show the raise price as a lever on every biotech that needs a raise before year 3; open question 15 for the user. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (twenty-ninth run). | Fetch each ref on its own. Still a user action. |

## 2026-12-30: Wednesday run, market date 2026-12-29, OSPN valued
| Mistake | Fix |
|---|---|
| The first OSPN engine run (`python3 -m engine`) came before the scenario build sheet was written into `sources.md` (rule 21). The inputs had been fixed before the run and were not changed after it, apart from a $0.001M rounding fix logged in the changes table. | Write `sources.md` with the build sheet first, then run the engine, even for a quick preview run. |
| Method finding, not a slip: OSPN's 9-month revenue growth (+5.6%) includes two acquisitions (Build38, Nok Nok) and $2.9M of FX; organic growth is not disclosed. Reported growth would have overstated the base trend. | For any name with a goodwill jump in the last 12 months, write an organic-growth estimate (labelled) next to reported growth before setting growth inputs. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (thirtieth run). | Fetch each ref on its own. Still a user action. |

## 2026-12-31: Thursday run, market date 2026-12-30, MLI valued
| Mistake | Fix |
|---|---|
| Method finding, not a slip: for a metal fabricator that passes the metal price through (MLI: COMEX copper +34% year on year in Q3 2026, revenue +32%), the GRBK way of normalizing (5-year FCF margin × TTM revenue) would have put fcf0 at $674M, above the TTM's $619M, because a spread business's margin falls as the metal price lifts revenue. | For pass-through businesses, take the lower of the normalized-margin figure and the TTM, and say which one; MLI uses the TTM (13.19% < 14.29%). The lever table shows the choice barely moves the answer (15% vs 14%). |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (thirty-first run). | Fetch each ref on its own. Still a user action. |

## 2027-01-01: Friday run, market date 2026-12-31, SSD valued
| Mistake | Fix |
|---|---|
| The 2026-12-30 handoff named "2027-01-02 (Friday)" as the next session; 2027-01-02 is a Saturday. No call was made on it, but a run trusting the handoff date would have asked for a weekend bar. | Dates in a handoff are checked against `tools/market_date.py` before any call (rule 45); the new handoff names Monday 2027-01-04. |
| Method note, not a slip: SSD's TTM owner margin (19.3%) rides a capex pause ($81M vs ~$103M D&A after two $160-180M footprint years) and a receivables release, against a 10.8% FY2021-25 average. The two fcf0 bases change the chance by only 2 points (23% vs 25%) because the engine moves from fcf0 to the year-3 margin; the year-3 margin (+0.89) and multiple carry the answer. | Rule 57 basis kept (5-year normalized); the TTM basis reported as a lever. |
| The scheduled prompt's combined fetch failed again on the missing `claude/gifted-mayer-dma6a6` (thirty-second run). | Fetch each ref on its own. Still a user action. |
