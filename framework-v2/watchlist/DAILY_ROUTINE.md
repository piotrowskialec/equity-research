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
- **Workspace size:** the `store_as` workspace is SQLite with a **64 MB limit**. Pass one workspace handle to every `store_as` call (rule 20). After querying a large table (the grouped daily bar is about 12,000 rows), `DROP TABLE` it in `query_data` before storing the next.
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

**2. Massive grouped bar close.** Call `call_api("/v2/aggs/grouped/locale/us/market/stocks/<date>", store_as="grouped")`, then run `query_data` for the `master.csv` tickers (dots for classes) selecting `T, c, v*vw/1e6`. Then `DROP TABLE grouped`.

**3. Watchlist price export and run.**
- Save the closes as `prices/<date>.csv` (`ticker,close,day_value_mn,source`, LF line endings, `master.csv` symbols).
- Run `python3 tools/daily_watch.py`, plus `python3 tools/sync_watchlist.py` after any model change. It exits 1 on a data problem (missing price, or a model priced that day that disagrees with the file): fix that first.

**4. Fresh SEC filing sweep and top-down alert triage.**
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
| **1. Urgent** | Any day; preempts the rest | A Thesis-Breaking filing; a name in or near a buy window; a tripped or nearly tripped Kill Switch; an event inside 7 days with no implied move. Update the model, report and `master.csv` the same day, and re-score the name in `compounder_scores.csv` if the business-quality evidence moved. |
| **2. Discovery rotation** | Tuesday and Thursday | The next lens from the handoff, one per run, A → B → C → D → E, then back to A. **First** run `python3 tools/discovery.py seen <tickers>` on the screen's results, and skip any name already rejected or pruned unless a new filing (accession) shows a fundamental inflection. **Then** log every name the lens judged with `tools/discovery.py add`. |
| **3. Backlog deepening and pruning** | Monday, Wednesday, Friday | The top item of the handoff's "Next work": a valuation, a drawdown pull, a first pass made full, a universe re-check. Plus **ruthless pruning**: nominate any name whose thesis no longer passes the North Star, or which has been WATCH with no buy window for 60+ days with nothing new. Nominations go to the handoff for the user; never delete a `master.csv` row (statuses change, rows stay). |

**Compounder scores (Tier 1 and Tier 3).** Whenever a valuation is completed or materially updated, score the name with `python3 tools/compounder.py add <T> --date <today> --roiic … --fcf … --moat … --owner … --variant … --kill "…; …" --source coverage/<T>/report-<date>.md`. The tool computes the total and the tier; the report's North Star section holds the evidence for each subscore. A subscore without primary-source evidence stays unscored: leave the name `Unscored` rather than guess one number. The score ranks what deserves the engine's time; it never changes the engine's decision. Tiers: T1-Generational ≥ 80, T2-Compounder 65–79, T3-Cyclical/Watch 50–64, Prune < 50. A newly added `master.csv` ticker gets an `Unscored` row the same day (`tools/check_coverage.py` requires one).

**Tier 2 lenses.** Every lens starts inside `config/framework.yaml` (sectors, US-listed, ≥ $500M market value, ≥ $5M average daily trading) and the exclusions in `../CLAUDE.md`.

| Lens | Looks for | How |
|---|---|---|
| **A. Hidden Segment Inflection** | A small segment growing fast enough to change the whole company within 3 years | `get_filing_section(…, "table_segment_reporting")` and `get_xbrl_facts(search="<segment> revenue", period_history=true)`; segment growth vs company growth; `compare_earnings_calls(dimensions=["revdecomp"])` |
| **B. Filing signal plus cluster insider buying** | A positive filing signal confirmed by two or more insiders buying with their own money | One US-wide Massive Form 4 call (`transaction_code=P`, last 2–4 weeks), grouped to tickers with ≥ 2 distinct buyers; paired with MetricDuck `screen_filing_signals` over the same window (`earnings_guidance_raised_8k`, `transcript_guidance_raised`, `earnings_margin_expanded`). Both must fire. Open-market buys only, not grants, exercises or 10b5-1 sales (`tools/connector_playbook.md`) |
| **C. Ecosystem adjacency** | Suppliers, customers and peers of names we already understand | Massive Related Companies for each RATED name; one batched `compare_companies` over the set; keep the names that pass the floors and North Star 1–2 |
| **D. Dislocated quality compounders** | High-ROIC names down sharply for a reason that doesn't touch the moat | ROIC/ROIIC and FCF-after-stock-pay screens (`screen_companies`); price at least 30% off its 2-year high (Massive); the cause cited (News endpoint or a filing) before it counts |
| **E. Secular bottleneck and pricing power** | A scarce input or must-have product with rising prices | Gross margin rising while volumes hold, across 8 quarters (`get_metric_history`); price-increase language in calls (`compare_earnings_calls(dimensions=["scale_claims","competitive"])`); customer concentration in `get_filing_index(lens="competitive_position")` |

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
- Run `python3 tools/calibration_audit.py` (read-only, no network) and paste its numbers into the handoff's "Today": event hit rate and realized vs implied moves, buy-window movers (with "model changed" marking rebuilt models), research aging, discovery-lens yield, and the quality-vs-price matrix. Then add the causes and judgment below; the audit supplies the numbers, never the reasons.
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
  - `## Where things stand`: watchlist size, BUY or not, buy windows, holds, ethics, connectors, the **SEC filing watermark** (newest accession and acceptance time read) and the **Next Discovery Lens** (A–E and the date it runs);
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
  ```

- Commit the day's files and push to **`claude/cool-brown-mganav`**: `git push -u origin claude/cool-brown-mganav`, retrying network errors up to 4 times with backoff. If the push is rejected, fetch and merge; never force.
- End with a **plain-language summary in exactly 6 bullets:**
  1. BUY or no BUY;
  2. closest to a buy (with its window);
  3. events in the next 30 days;
  4. today's step forward;
  5. mistakes or lessons;
  6. anything the user must decide.
