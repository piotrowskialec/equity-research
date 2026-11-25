# Market scanner run, 2026-11-25 (candidate screen)

- Connector check: MetricDuck get_stock_price(MSFT) ✅ (close 2026-11-23); Massive /v2/aggs/ticker/MSFT/prev ✅. Bigdata.com and FMP not used (off).
- Tools: MetricDuck screen_companies (5 runs), compare_companies (3), get_metric_history (stock_comp 23, roe 10); Massive daily aggregates (5); web search (5).
- Output: `screens/2026-11-25-candidates/` (README and 6 data files).
- Shortlist: EVER, QNST, HALO, ACGL, AX, ZION, JANX, WVE, KURA. No ratings: models not built yet.
- Gaps: debt and cash missing for NBIX, DUOL, FRSH; options-implied moves and 2-year drawdowns not pulled; earnings dates estimated.

## Corrections (same day)
- Trading floor now measured over 20 days for all nine shortlisted names (was 18 days for JANX, unmeasured for HALO, ACGL, AX, ZION).
- Acquisition-driven exclusions (OMC, EVTC, LYTS, DNOW, ALSN, GVA, JBTM) now backed by goodwill history (`goodwill_checks.csv`).
- Event dates now carry a basis (`event_dates.csv`); KURA's next event identified (ASH 2026 oral presentations, early December).
- HALO's 27% fall in 20 days explained in the README (Q3 reaction, downgrade, Merck patent dispute).
- AX risk note written from memory replaced with "not yet checked".
