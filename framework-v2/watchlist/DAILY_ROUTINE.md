# Daily routine

One goal: keep every covered company's fair value measured against its latest price, and add new candidates worth measuring. Research only, not advice.

## Dates
The market date is the New York date of the latest finished session: `python3 tools/market_date.py`. Never use the injected or UTC date, never query a weekend or a date after it. A weekday with no bars is a market holiday: no prices file that day.

## Steps (after the US close, about 15 minutes)
1. **Connectors:** `tools/connector_check.md`. No MetricDuck or Massive tools: stop and say so.
2. **Closes:** one Massive grouped daily bar `/v2/aggs/grouped/locale/us/market/stocks/<date>` (`store_as`), select the `master.csv` tickers (dots for share classes) as `T, c, v*vw/1e6`, drop the table, save `watchlist/prices/<date>.csv` (`ticker,close,day_value_mn,source`, `master.csv` symbols). `NOT_AUTHORIZED` is a plan problem (fall back to MetricDuck closes, labelled); an OK reply with 0 rows is a holiday.
3. **Board:** `python3 terminal.py board`. Re-running the same day changes nothing.
4. **One step forward:**
   - A company whose fundamentals changed (a new 10-Q or 10-K, a deal, guidance): update its model and `sources.md`, then `python3 terminal.py value <T>`.
   - Otherwise value the next `CANDIDATE` in `master.csv` with the `valuation-3y` skill.
   - Weekly: refresh `valuation.risk_free_rate` in `config/framework.yaml` (Massive `/fed/v1/treasury-yields`, 10-year) and re-run the board.
5. **Check and hand off:** `python3 terminal.py check`, a dated lessons entry for any mistake, `logs/<date>/handoff.md` (where things stand, next work, open questions), commit and push.
