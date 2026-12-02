# Daily routine: the single source of truth

*Created 2026-11-28 from the routine in `watchlist/README.md` (steps 0–9) and the user's institutional rules. Every daily run, scheduled or by hand, follows this file. If this file and another note disagree, this file wins; fix the other note the same day. Research only, not advice: nothing here places an order.*

Each run starts from nothing but the repo, so it **compounds only through files**. What one run learns must be written where the next run reads it.

| Read at the start | Written at the end |
|---|---|
| latest `../logs/<date>/handoff.md` (where things stand, SEC watermark, next lens, next work) | `../logs/<today>/handoff.md`: a complete, standalone note (step 8) |
| standing rules in `../../docs/lessons-learned.md` | a dated `## <today>` entry for each real mistake or signal lesson; the digest if a rule changes |
| `master.csv` next steps | the `next_step` of anything finished or changed today |
| `events/scorecard.csv`, `history.csv` | outcome rows for passed events; today's levels (by the tool) |

---

## North Star: the 5 Generational Compounder criteria

The engine's gates (15%/yr expected, 5%/yr compounded, Bad case at least as bad as history) decide BUY. These five criteria decide **what is worth the engine's time** and **what a report must prove**. A name that can't be scored on one of them says "not enough evidence" for it, never a guess.

| # | Criterion | How it is measured (primary source) | Passes when |
|---|---|---|---|
| 1 | **Incremental ROIC (ROIIC) and a 5–10 year reinvestment runway** | ROIIC = Δ NOPAT ÷ Δ invested capital over 3–5 years (MetricDuck `get_metric_history` for `roic`, operating income, tax rate, debt, equity, cash; `get_metric_lineage` to confirm the definition). Runway = the addressable market and reinvestment plan in the 10-K `business_description` and `mda_full`. | ROIIC is above ROIC (returns rising on new money) and the filings show room to reinvest for 5+ years. Financials: incremental ROE on retained earnings instead. |
| 2 | **FCF per diluted share after stock pay, and cash conversion** | (operating cash flow − capex − stock pay) ÷ diluted shares, by year (`fcf`, `stock_comp`, `shares_diluted`); conversion = that FCF ÷ net income. Rule 12: rebuild from the company's own reconciliation. | Per-share FCF after stock pay grows; conversion ≥ 80% on a 3-year average, or the gap is explained. |
| 3 | **Explicit variant perception and the hidden inflection** | One sentence: "The market thinks X; the filings show Y; it becomes visible when Z (dated)." Y must cite a filing (accession) or a dated company document. | The view differs from the price, is testable, and has a date. "Cheap" is not a variant perception. |
| 4 | **Primary-source management audit** | MetricDuck's verified pipeline (`tools/connector_playbook.md`): `get_earnings_reports` (per-period index of 8-K, transcript, 10-Q/10-K, IR deck) → `get_filing_index(lens="management_outlook", vantage_date=…)` (tone, guidance and guidance accuracy as known then) → `compare_earnings_calls(dimensions=["guidance","hedges","qa"])` (guidance deltas, deflection, forward commits across up to 8 calls) + `get_ir_documents` (deck KPIs absent from the 8-K and XBRL) + `get_filing_section` (footnotes, segments). Insider stakes: Massive Insider Holdings. | Management mostly meets or beats its own guidance, and Q&A deflection isn't rising. Call text is a claim, not a fact; machine transcripts can mishear numbers. |
| 5 | **2–3 quantitative Kill Switches per valued name** | Written in the report's "What would prove us wrong" and in `master.csv` `next_step` as numbers with a source and a date, e.g. "net revenue retention < 110% in a 10-Q", "cash runway < 4 quarters", "CET1 < 10%". | Every valued name has 2–3. A tripped switch is a Tier 1 item (step 5): re-value the same day, don't argue with it. |

---

## Connector and data discipline

### Dates
- **Market date = the New York shell date, never the injected date.** Run `python3 tools/market_date.py` (tested), or by hand `TZ=America/New_York date +%F` and `TZ=America/New_York date +%A`. The session's injected date and the container clock are UTC, and after 7pm New York they're already tomorrow. A UTC date can be in the future, or a Saturday when New York is still on Friday.
- **Close to fetch:** the latest weekday on or before the New York date whose session has ended (after 4:15pm New York, or 1:15pm on a half day). Before that, use the previous weekday. Never query a weekend; never query a date after the New York date. `tools/connector_check.md` gives the exact rule and refuses the rest.
- A weekday with no close is a market holiday: there's no prices file that day, and day moves are measured against the last close (as on 2026-11-26, Thanksgiving).

### Massive (prices, history, options)
- **Ticker classes:** Massive uses a dot for share classes (`BRK.B`); `master.csv` may use a dash (`BRK-B`). Query with `-` → `.`, and write every file back with the **`master.csv` symbol**, so `daily_watch.py` finds the price.
- **Endpoints:** `tools/connector_playbook.md` lists what was checked on our plan (2026-11-28) and the recipes: on plan are **8-K Disclosures (AI-tagged), Insider Holdings, Insider Activity and Form 3/4/5**; not on plan (`NOT_ENTITLED`) are **Historical Greeks & IV, Open Interest by underlying, Unusual Options Trades**, options chain snapshots and the earnings calendar (rule 20). Before calling any endpoint not in the playbook, confirm it with `search_endpoints` and one `limit=1` call; record the path and result in that day's `logs/<today>/connectors.md`. Implied moves come from the contract reference plus daily option bars, through `python3 tools/implied_move.py`.
- **Workspace size:** the `store_as` workspace is SQLite. On 2026-11-28 it reported its cap as **32.0 MB compressed / 250 MB uncompressed** (older notes said 64 MB); one grouped daily bar (about 12,500 rows) stores as about 0.54 MB compressed. Pass one workspace handle to every `store_as` call (rule 20). After querying a large table, `DROP TABLE` it (`query_data(action="drop_table")`) before storing the next. Stored grouped bars have columns `T, v, vw, o, c, h, l, t_2, n` (`t` is renamed `t_2`; there is no previous close).
- **`NOT_AUTHORIZED` vs empty:** treat these as different results, never as "no data".
  - `NOT_AUTHORIZED` (or any 401/403) is a plan or connector problem. Stop the prices step, log it in `connectors.md`, fall back to MetricDuck `get_stock_price` closes labelled end-of-day, and say so in the report.
  - An OK reply with **0 results** for a weekday is a holiday, or a bar not yet published. Don't write an empty prices file. Re-check the date rule. If the date is right and the session is a holiday, write "market closed" in the handoff and skip steps 2–3.
  - A **half-day session** (day after Thanksgiving, Christmas Eve) is a real close: label the source "(half-day session)" and expect low day values. The $5M floor is a 20-day average, so one short day changes nothing.

### MetricDuck (filings, fundamentals, calls)
- **Daily filing sweep, deduplicated by accession:** `list_recent_filings` for every `master.csv` ticker with status `RATED`, `FIRST_PASS`, `NOT_ENOUGH_EVIDENCE` or `CANDIDATE`, from the **SEC watermark** in the latest handoff (newest accession and acceptance time already read). Keep only accessions newer than the watermark and not already cited in that name's `sources.md`. A filing seen twice (amended, re-listed, or caught by two queries) is read once. Write the new watermark in today's handoff.
- **Progressive disclosure:** `get_filing_index(ticker[, lens])` first, then only the sections it points to with `get_filing_section`. Never pull a full 10-K when one section answers the question.
- **Batch peer work:** one `compare_companies` call for a peer set, not one call per name. Stock pay is not in `compare_companies`; use `get_metric_history(…, "stock_comp")` (rule 19).
- **Exact citations in `sources.md`:** filing type, filing date, accession number and section for every number, e.g. `10-Q filed 2026-11-05, 0001159036-26-000145, footnote_revenue`. Call content also gets its source tier (machine-transcribed or issuer-published) and the call date.

### Idempotency and line endings
- **Re-running on the same date changes nothing that is already right.**
  - `prices/<date>.csv` is rewritten only from that date's bar, so the same bytes come back.
  - `daily_watch.py` appends a `history.csv` row only for a new (date, ticker) and keeps the report's hand-written sections (everything from "Step taken forward today" down).
  - Scorecard and calendar rows are added with `tools/csvrow.py` only after checking that the (date, ticker, event) row isn't already there. Compounder scores are added with `tools/compounder.py add` and discovery rows with `tools/discovery.py add` (both append-only, via `csvrow.py`).
  - A second run on the same day **edits** today's handoff; it doesn't rebuild it from yesterday's.
- **CRLF files stay CRLF:** `watchlist/master.csv`, `watchlist/history.csv`, `watchlist/compounder_scores.csv`, `watchlist/discovery_log.csv`, `events/calendar.csv`, `events/scorecard.csv`. `tools/check_coverage.py` fails if any line of them loses its CR. Python's `read_text()` silently turns CRLF into LF (rule 30). Edit with `tools/csvrow.py` or byte-level writes. After any edit, check that `grep -c $'\r$' watchlist/master.csv` equals `wc -l < watchlist/master.csv`, and that `git diff --stat` shows only the rows you meant to change.

---

## Daily routine, steps 0–9 (after the US close, about 20–40 minutes)

**0. Start.**
- Pre-flight (tested; it prints the market date and lists diverging branches):

  ```bash
  git fetch origin
  python3 tools/session_guard.py --expect-branch claude/cool-brown-mganav
  ```

  - Exit 2: wrong branch. Run the printed fix command first.
  - Exit 1: another `claude/*` branch has commits from the last 48 hours that this branch lacks. Another run may have done this close: `git merge --no-edit` each listed branch, continue its files, and don't start a second copy (lesson 2026-11-27). On a conflict, `git merge --abort` and stop.
  - Exit 0: carry on, using the market date it printed (Dates, above).
- Read the latest handoff, then the standing rules in `../../docs/lessons-learned.md`.

**1. Connectors.** Run `tools/connector_check.md` and log the result in `../logs/<today>/connectors.md`. In a scheduled task the tools exist only if the connectors are saved on that task. If ToolSearch finds no MetricDuck or Massive tools, stop and say so.

**1b. Macro snapshot (weekly, and on release days).** On the first trading day of the week, and whenever a Fed decision, CPI or jobs report came out since the last snapshot, call Massive's five verified Economy endpoints (`/fed/v1/treasury-yields`, `/inflation`, `/inflation-expectations`, `/labor-market`, `/funding-conditions`; `sort=date.desc`, small `limit`; `tools/connector_playbook.md` has the exact fields) and save each reply with `python3 tools/macro_regime.py record <endpoint> <reply.csv> --source "Massive /fed/v1/<endpoint> <params>"`. It appends to `macro/snapshots.csv` (CRLF, append-only, idempotent: a value already recorded is skipped, a revision is appended). Other days cost zero calls: `python3 tools/macro_regime.py` reads the ledger and `../../data/history/`. Paste its regime flags and the analog summary line into the handoff's "Today" when the active regime changes. The regime tilts which facet gets the discovery slot; it never changes a gate.

**2. Massive grouped bar close.** Call `call_api("/v2/aggs/grouped/locale/us/market/stocks/<date>", store_as="grouped")`, then run `query_data` for the `master.csv` tickers (dots for classes) selecting `T, c, v*vw/1e6`. Then `DROP TABLE grouped`.

**2b. Daily market pulse (full market, from the table step 2 already loaded).** Before dropping `grouped`, store the previous session's grouped bar as `grouped_prev` (**one extra call**: the grouped bar has no previous close, so a truly zero-call one-day move is impossible; checked 2026-11-28), then run the two queries `python3 tools/dislocation_sql.py pulse` prints (breadth: liquid names down ≥ 8% vs up ≥ 8% and the median move; and extreme air-pockets: −15% or worse on ≥ 3x the previous session's dollar volume, both sessions ≥ $1M). Note any extreme liquid anomaly in the handoff as a lead with its cause "not checked", never as a view. A broad selloff (many down, negative median) is market stress, not an idiosyncratic air-pocket.
- **Cross-asset tape (0 extra calls, since 2026-11-28).** From the same `grouped` table, select the 22 tape ETFs (`SPY, QQQ, IWM, HYG, LQD, IEF, TLT, USO, GLD, UUP` and the 12 sector funds `XLK, XLC, XLV, XBI, XLF, XLI, XLY, XLP, XLB, XLE, XLU, XLRE`) as `date,ticker,close,day_value_mn,source` (close = `c`, day value = `v*vw/1e6`, source `Massive grouped daily bar <date>`), save the rows to a scratch file and run `python3 tools/macro_regime.py tape <rows.csv>`. It appends to `macro/market_tape.csv` (CRLF, append-only): a row already recorded with the same close is skipped, a different close is refused as a data problem. `python3 tools/macro_regime.py` then prints the **Live Cross-Asset & Sector Pulse** (credit HYG/IEF, size IWM/SPY, oil, gold, dollar, the 3 weakest and 3 strongest sectors) over the last 21 tape dates. Spot VIX (`I:VIX`) is `NOT_ENTITLED` on our plan (checked 2026-11-28): write "not on plan", never a proxy level.
- Then drop both tables.

**2c. Daily bars (0 calls).** After step 3 has saved `prices/<date>.csv` and step 2b has written the tape, run `python3 tools/update_bars.py` (default: the latest prices file). It appends that day's close to `watchlist/bars_2y/<TICKER>.csv` for SPY (from the tape) and every valued name (from the prices file), copying each close exactly as written. Idempotent: a date already there with the same close is skipped. A conflicting close, an out-of-order date or a valued name with no bars file (backfill 2 years first: one Massive `/v2/aggs/ticker/{T}/range/1/day/...` call) is a data problem and exits 1. The bars feed `tools/portfolio_stress.py` (daily beta, downside beta, correlations). **They are never `coverage/<T>/prices.csv`**, which holds only the 5-year drawdown anchors.

**3. Watchlist price export and run.**
- Save the closes as `prices/<date>.csv` (`ticker,close,day_value_mn,source`, LF line endings, `master.csv` symbols).
- Run `python3 tools/daily_watch.py`, plus `python3 tools/sync_watchlist.py` after any model change. It exits 1 on a data problem (missing price, or a model priced that day that disagrees with the file): fix that first.
- **Or, since 2026-12-02, in one command:** `python3 terminal.py daily [--date YYYY-MM-DD]` runs steps 2c and 3 in order (`update_bars.py` → `daily_watch.py` → `sync_watchlist.py` → `check_daily.py` → `portfolio_stress.py`), verifies each new bar against the day's close and fingerprints the bars (sha256). A day with no saved closes prints "NO LIVE BARS" and writes nothing. A missed day is caught up oldest first with `--date`; `python3 terminal.py doctor` lists every trading day with no prices file.

**4. Fresh SEC filing sweep and top-down alert triage.**
- Run `python3 tools/catalyst_radar.py` (no network): every dated event, deadline and passed event in the next 45 days, ethics-exclusion expiries counted down (INTU 2027-01-22), each valued name's 5-day buy-window velocity split into price and model, research freshness against the 30-day and 90-day marks, and the unvalued names with an event inside the window. An event inside 30 days with no implied move goes to Tier 1.
- Run the filing sweep (MetricDuck, above), plus **one Massive 8-K Disclosures call** for the same tickers (`tools/connector_playbook.md`, "daily AI-tagged 8-K sweep"). It flags guidance, executive departures, material charges, restatements, cybersecurity, trial results and regulatory decisions even on a flat-price day. Read `supporting_text` before classifying, and deduplicate by accession with the MetricDuck sweep.
- Classify every new filing and every alert as one of:
  - **Thesis-Confirming:** supports the variant perception or a scenario at or above Expected;
  - **Thesis-Breaking:** trips or approaches a Kill Switch, or moves a fact toward the Bad case;
  - **Noise:** no change to any model input, with a one-line reason.
- Work the alerts top down:
  - **BUY / IN BUY WINDOW:** re-read the report, check the blocking gates, size from the engine. Nothing is bought without the user.
  - **NEAR BUY WINDOW:** within 10% of the top of the buy window. Check what else is blocking.
  - **NO BUY PRICE:** close to buy-below, but no price passes every price gate. Don't wait for the price; the Bad case or the evidence has to change.
  - **BELOW BUY WINDOW:** the price fell under the window's floor; rebuild the Bad case.
  - **BIG MOVE / DAY MOVE:** find and cite the cause before trusting the levels. A changed story means a new valuation.
  - **EVENT IN N DAYS / UNDATED EVENT.** Before the event, write:
    - (a) the KPI expectation: what number in the release confirms or breaks the thesis, and what the market expects if a source exists;
    - (b) the Massive options-implied move (`valuation-3y` step 3).
    - (c) IV ramp vs the 90-day baseline, open-interest strike clusters and unusual-trade direction: **not on our plan** (`NOT_ENTITLED` 2026-11-28). Write "not on plan", never a guess.

    An undated event gets a dated estimate with its basis (rule 44).
  - **EVENT PASSED.**
    - Run the MetricDuck earnings pipeline (`tools/connector_playbook.md`): `get_earnings_reports` → `get_filing_index(lens="management_outlook")` → `compare_earnings_calls` + `get_ir_documents` + `get_filing_section`.
    - Log the outcome next to the prediction in `events/scorecard.csv` with `tools/csvrow.py` (one row, never overwritten; rule 17).
    - Classify it, and refresh the model if a Kill Switch or a scenario input moved.
  - **STALE RESEARCH:** refresh with the `valuation-3y` skill.

**5. One step forward: the priority ladder.** Take the highest tier that has work. One finished step beats three started.

| Tier | When | What |
|---|---|---|
| **1. Urgent** | Any day; preempts the rest | A Thesis-Breaking filing; a name in or near a buy window; a tripped or nearly tripped Kill Switch; an event inside 7 days with no implied move. Update the model, report and `master.csv` the same day, and re-score the name in `compounder_scores.csv` if the business-quality evidence moved. Every valuation runs `python3 tools/base_rates.py <TICKER>` and answers its WARNING and FLAG lines in the report. |
| **2. Discovery rotation** | Tuesday and Thursday | The next facet from the handoff, one per run, A → B → … → H, then back to A (the active macro regime may move a facet forward: `python3 tools/macro_regime.py playbook`). **First** run `python3 tools/discovery.py seen <tickers>` on the screen's results, and skip any name already rejected or pruned unless a new filing (accession) shows a fundamental inflection. **Then** score the survivors with `python3 tools/discrepancy.py triage <candidates.csv>` (nothing is dropped silently: every row is CORE_PASS, SMALL_CAP_PASS or FLAGGED with reasons) and log every name the facet judged with `tools/discovery.py add`. Proxies rank, measured inputs decide (rule 58): a row whose score rests on a proxy (P/B for P/TBV, FCF for AFFO, a 2-year drawdown) can be staged, not underwritten first; check any claim in a brief against the saved file. Pull full 5-year price windows only for the name being valued; others carry "2 years only" or a bound (rule 59). |
| **3. Backlog deepening and pruning** | Monday, Wednesday, Friday | The top item of the handoff's "Next work": a valuation (with `tools/base_rates.py <TICKER>`), a drawdown pull, a first pass made full, a universe re-check. Plus **ruthless pruning**: nominate any name whose thesis no longer passes the North Star, or which has been WATCH with no buy window for 60+ days with nothing new. Nominations go to the handoff for the user; never delete a `master.csv` row (statuses change, rows stay). |

**Compounder scores (Tier 1 and Tier 3).** Whenever a valuation is completed or materially updated, score the name with `python3 tools/compounder.py add <T> --date <today> --roiic … --fcf … --moat … --owner … --variant … --kill "…; …" --source coverage/<T>/report-<date>.md`. The tool computes the total and the tier; the report's North Star section holds the evidence for each subscore. A subscore without primary-source evidence stays unscored: leave the name `Unscored` rather than guess one number. The score ranks what deserves the engine's time; it never changes the engine's decision. Tiers: T1-Generational ≥ 80, T2-Compounder 65–79, T3-Cyclical/Watch 50–64, Prune < 50. A newly added `master.csv` ticker gets an `Unscored` row the same day (`tools/check_coverage.py` requires one).

**Tier 2: the 8-facet complete market rotation (A–H, since 2026-11-28).** Every facet starts inside `config/framework.yaml` (`universe.sectors`, US-listed; the Core Tier ≥ $500M market value and ≥ $5M average daily trading, or the Small-Cap Discrepancy Tier $200M–$500M or $1M–$5M with a 2% size cap via `"small_cap": true`) and the exclusions in `../CLAUDE.md`, which are unchanged. Growth below 15% is no longer an exclusion: a slower durable business is a compounder or a cyclical and must clear the same 15% expected / 5% compounded / strict Gate 4 hurdles. `python3 tools/discovery.py facets` prints the list. The five earlier lenses (A–E) are methods inside these facets: hidden segments in A; filing signal plus cluster buying in H; ecosystem adjacency in any facet; dislocated quality and pricing power in B.

| Facet | Looks for | How |
|---|---|---|
| **A. High-growth and hidden-segment compounders** | Revenue growth ≥ 15%, or a small segment growing fast enough to change the company within 3 years | `get_filing_section(…, "table_segment_reporting")`, `get_xbrl_facts(search="<segment> revenue", period_history=true)`; `compare_earnings_calls(dimensions=["revdecomp"])`; growth model |
| **B. Mature quality, GARP and buyback cannibals** | < 15% growth, high ROIC, shrinking share count, a −20% to −40% worst 2-year fall (the Gate-4 sweet spot: E[V3] / Bad needs only 1.90x–2.53x, i.e. 1.15³ ÷ (1 + dd)) | ROIC/ROIIC and FCF-after-stock-pay screens (`screen_companies`); gross margin rising while volumes hold across 8 quarters; price-increase language in calls; growth model labelled compounder |
| **C. Financials** | Banks, insurers, exchanges, asset managers | Six-year average ROE ÷ P/TBV and the Gordon fair P/TBV (rule 7, `tools/base_rates.py`); financial or growth model |
| **D. Trough-cycle industrials, materials, energy, homebuilders** | A cyclical at or below mid-cycle with a fortress balance sheet | 5-year normalized owner FCF, never TTM; a TTM margin above 1.35x the 5-year median is a peak-margin trap (`tools/discrepancy.py triage` flags it); growth model on normalized FCF |
| **E. REITs, infrastructure, regulated utilities** | AFFO yield plus growth near or above 15%, a NAV discount, covered dividend | `engine/real_assets.py` (`type: real_asset`); payout ≤ 100% of AFFO, net debt / EBITDA ≤ 7x or a leverage note |
| **F. Clinical biotech and life-science catalysts** | A dated readout in 3–12 months, cash runway past it plus 12 months, a net-cash floor | Rule 8; biotech model; 2% single-event cap |
| **G. Special situations, spin-offs, sum-of-parts, small-cap gems** | Holding companies, net-cash stubs, spin-offs, $200M–$500M names | `coverage/<T>/sotp.json` + `python3 tools/sotp_check.py`; `"small_cap": true` (2% cap) |
| **H. Full-market anomaly intersection** | About 10,000 US stocks: air-pockets, slow-bleed washouts and volume-confirmed breakouts that also show insider cluster buying, an AI-tagged 8-K or a filing signal | `tools/dislocation_sql.py full` on stored grouped bars (budget with `tools/dislocation_sql.py budget`) × one US-wide Massive Form 4 call (`transaction_code=P`, ≥ 2 distinct buyers) × Massive 8-K Disclosures × MetricDuck `screen_filing_signals`; at least two must fire, and the cause is cited before a name counts |

- **Zero forced picks.** A lens that finds nothing worth valuing writes "none". Never pick the least-bad name (rule 26).
- **Discovery log.** Every name a lens judges gets one row in `watchlist/discovery_log.csv` (`tools/discovery.py add`): date, lens, ticker, market value in $M (blank if not measured), status (`staged`, `promoted`, `rejected`, `pruned`), the primary signal, the rejection or kill reason, and the screen query. Check it first (`tools/discovery.py seen`), so quota isn't spent re-screening a rejected name. A lens that judged nothing still writes "none" in the handoff with its screen parameters and the count returned. `tools/calibration_audit.py` turns this log into each lens's yield.
- **Staged, never auto-added.** Survivors go to the handoff's "Discovery & Pruning candidates" with the lens, the one-line variant perception and the evidence (accessions). A name enters `master.csv` as `CANDIDATE` only after a hand session or the user accepts it.

Record the step in the report's "Step taken forward today", with the files changed, and update that name's `next_step` (and status) in `master.csv` so tomorrow doesn't redo it.

**6. Dual-track learning.** Two kinds of lesson, kept apart.
- **Engineering / process mistakes:** a wrong number, a missed alert, a tool bug, a skipped step.
  - Record it in the report's "Mistakes found and fixed today" and in a dated `## <today>` entry in `../../docs/lessons-learned.md`.
  - If code could have caught it, fix the code and add a regression test that fails on the old code (rule 16).
  - A repeat of a logged mistake becomes a standing rule.
- **Investment Signal Lessons:** what a filing, call or price pattern turned out to mean ("a rise in deferred revenue led the beat", "a quiet Q&A preceded a guide-down").
  - Log each under a `**Signal Lessons**` heading in the dated lessons entry, with the company, the evidence (accession or scorecard row) and the outcome.
  - A Signal Lesson becomes a **Standing Rule** in the digest only after it holds for **2 or more companies**. Cite each validation in the rule.

**7. Weekly calibration (first trading day of the week).**
- Run `python3 tools/calibration_audit.py` (read-only, no network) and paste its numbers into the handoff's "Today": event hit rate and realized vs implied moves, buy-window movers (with "model changed" marking rebuilt models), research aging, discovery-facet yield (A–H), the quality-vs-price matrix, and (since 2026-11-28) sections 5–8: the macro regime and 155-year analogs (`tools/macro_regime.py`), the asymmetry matrix (`tools/discrepancy.py watchlist`), the base-rate and exit-ERP findings (`tools/base_rates.py`) and the portfolio overlap and crisis stress (`tools/portfolio_stress.py`: daily and downside betas from `watchlist/bars_2y/`, return clusters at |ρ| ≥ 0.60), and section 9, the catalyst radar (`tools/catalyst_radar.py`). Then add the causes and judgment below; the audit supplies the numbers, never the reasons.
- **Buy-window movers:** read the last week's daily reports and `history.csv`. Which names moved toward or away from their buy windows, and why (cited cause)?
- **Scorecard forecast audit:** for each event scored in `events/scorecard.csv` this week, compare the predicted scenario and chance with the outcome. Keep a running hit rate and the size of misses.
- **Top-3 Conviction and Bottom-2 Prune nominations:**
  - Top 3: the names ranked by compounded return and then worst case (from the engine, not by hand), with their compounder tier and score (`compounder_scores.csv`; "Unscored" until scored).
  - Bottom 2: the weakest theses, nominated for pruning.
  - Both go to the handoff for the user.
- **Rule promotion:** fold repeated mistakes and twice-validated Signal Lessons into the standing rules or a code check.
- Record the calibration in the handoff's "Today". On calibration days it takes the Tier 2 or Tier 3 slot.

**8. Hand off.**
- Write `../logs/<today>/handoff.md` so tomorrow's run can start from it alone: start from the latest handoff, keep what is still true, drop what is finished, add today.
- Use these sections, in this order:
  - `## Where things stand`: watchlist size, BUY or not, buy windows, holds, ethics, connectors, the **SEC filing watermark** (newest accession and acceptance time read), the **Next Discovery Facet** (A–H and the date it runs) and the active macro regime;
  - `## Next work, in order`;
  - `## Discovery & Pruning candidates`: staged discovery names, pruning nominations, a pointer to `watchlist/discovery_log.csv`;
  - `## Open decisions for the user`: only questions not yet answered; drop any the user has decided;
  - `## Known gaps`;
  - `## Today`.
- `tools/check_daily.py` requires `## Next work`.

**9. Full verification gate, then commit and summary.**
- Run all of these; every one must pass:

  ```bash
  python3 -m unittest discover tests                    # repo root (needs: python3 -m pip install -r requirements.txt)
  cd framework-v2 && python3 -m unittest discover tests  # engine, tools and both checks
  python3 tools/check_coverage.py                        # 0 discrepancies
  python3 tools/check_daily.py <today>                   # report filled, mistakes logged, handoff written
  python3 tools/session_guard.py --expect-branch claude/cool-brown-mganav   # still on the branch, nothing diverged
  for d in coverage/*/; do python3 tools/check_report.py "$d"; done   # 0 untraced numbers (folders with no report say so and pass)
  python3 terminal.py doctor                             # v2.1: coverage, both pytest suites, missed days, stale dates, CRLF ledgers
  python3 tools/macro_regime.py > /dev/null && python3 tools/base_rates.py > /dev/null   # read-only tools still run
  python3 tools/discrepancy.py watchlist > /dev/null && python3 tools/portfolio_stress.py > /dev/null
  python3 tools/catalyst_radar.py > /dev/null && python3 tools/update_bars.py   # radar runs; bars take the day's closes
  ```

- Commit the day's files and push to **`claude/cool-brown-mganav`**: `git push -u origin claude/cool-brown-mganav`, retrying network errors up to 4 times with backoff. If the push is rejected, fetch and merge; never force.
- End with a **plain-language summary in exactly 6 bullets:**
  1. BUY or no BUY;
  2. closest to a buy (with its window);
  3. events in the next 30 days;
  4. today's step forward;
  5. mistakes or lessons;
  6. anything the user must decide.
