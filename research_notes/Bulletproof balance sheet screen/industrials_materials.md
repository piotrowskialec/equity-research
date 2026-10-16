# Bulletproof Balance Sheet Screen: Industrials, Materials and Real-Estate-Adjacent (USD 300M-15B), as of 2026-10-15

STATUS: WORK IN PROGRESS. Saved incrementally. Screen log below is complete; forensic section is pending.

Data: MetricDuck (SEC XBRL plus filing text). Prices are the 2026-10-14 close (the latest available on 2026-10-15) unless marked otherwise. Company overview pages cite SEC EDGAR CIK pages. Market caps come from the overview pages (current price times shares). The screener's "Market Cap" column uses an older snapshot and can differ.

## Which names pass all five gates? Near-misses and why?

### Method notes
- Screens run with `screen_companies`: market cap 300M-15B, D/E <= 0.25, current ratio >= 1.5, P/E > 0. Sectors: IND, MAT, RE, TECH (electrical equipment sits under TECH, e.g. POWL, AYI, FELE) and CONS_DISC (to catch homebuilders).
- MetricDuck's sector tags are noisy. LULU, SHOO, PTON, YETI and NWSA are tagged IND, and pharma names tagged HEALTH leaked into MAT/IND results. Those names are logged as out of scope.
- Companies with no debt tag in XBRL (POWL, IESC, CVCO, IOSP, BMI, EXPO) have a null D/E, so the D/E filter silently drops them. Every named ticker was therefore checked one by one with `get_company_overview`. MHO shows "Total Debt $0.00", which is almost certainly an XBRL tag gap (M/I Homes has senior notes). Treat it as unverified.

(Full screen log table is written below.)
