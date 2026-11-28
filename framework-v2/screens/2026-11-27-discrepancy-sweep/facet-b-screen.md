# Facet B screen (MetricDuck screen_companies, 2026-11-28 UTC; values at each company's latest period end; EV/FCF at close re-priced 2026-11-25)
Filters: roic >= 0.15; fcf > 0; debt_to_equity (ss) <= 1; 0 < ev_fcf <= 18; market_cap >= $200M; sectors TECH, HEALTH, CONS_STAPLES, CONS_DISC, IND, MAT, COMM, ENERGY, UTIL (FIN and RE left out, rule 6). 90 matched; top 50 by ROIC returned.
Note: "N/M" debt-to-equity (negative book equity) passed the <= 1 filter; such rows are not "conservative debt" and are not shortlisted (FICO, GTX, HRB, RMNI, MO, RNG, BOX, IT, BRBR, HPQ, BBWI, MAS, GDDY, MTCH and others).
Excluded on rules before any data work: MO (tobacco), SEZL (buy-now-pay-later lender: screen precedent), PXED and MTCH (FTC history: would need the ethics searches first; not pursued today), EVER / RELY / PCTY / HALO / FICO (already in master.csv).
Shortlist rows (ticker | ROIC | FCF | D/E | EV/FCF period-end | EV/FCF at close | market cap):
JKHY | 23.26% | $717.44M | 0.04x | 13.98x | 17.74x | $9.97B
MLI | 24.20% | $689.59M | 0.00x | 17.00x | 14.87x | $13.20B
FOXA | 28.38% | $2.21B | 0.53x | 12.92x | 13.30x | $26.43B
AOS | 20.50% | $561.70M | 0.37x | 14.26x | 16.87x | $7.57B
OSPN | 20.90% | $44.45M | 0.02x | 13.79x | 18.29x | $659.24M
KRT | 20.94% | $64.47M | 0.14x | 16.11x | 9.63x | $1.06B

# Second call (screen_companies tickers=[...]): revenue growth TTM YoY, P/E, op margin, ROE, D/E (period end); DOX not returned (no TTM values)
NFLX 14.65% rev, P/E 19.35, op 31.30%, ROE 51.13%, D/E 0.52, mcap at close $243.92B
DHR 5.52%, 36.47, 20.38%, 8.23%, 0.49, $159.96B
HEI 20.69%, 58.75, 24.04%, 18.71%, 0.51, $47.05B
FOXA 9.01%, 13.02, 38.01%, 17.70%, 0.53, $27.26B
MLI 20.83%, 15.28, 21.51%, 25.81%, 0.00, $11.73B
DECK 6.34%, 9.86, 23.59%, 43.24%, N/A, $11.44B
JKHY 7.53%, 19.20, 25.30%, 24.36%, 0.04, $12.67B
AOS -0.71%, 15.31, 17.49%, 26.69%, 0.37, $9.04B
PCTY 10.63%, 26.70, 21.71%, 24.15%, 0.11, $9.38B
MTDR 1.31%, 8.87, 31.56%, 12.54%, 0.82, $5.93B
GNTX 7.71%, 11.43, 19.10%, 15.84%, 0.00, $4.04B
FUL 1.48%, 15.34, 10.71%, 9.63%, 0.95, $2.68B
GRBK -7.29%, 10.37, 18.23%, 14.23%, 0.09, $2.59B
STC 20.55%, 12.58, N/A, 7.41%, 0.39, $1.48B
KRT 10.98%, 22.40, 11.80%, 30.39%, 0.14, $641.35M
ENOV 3.28%, -1.95, -20.59%, -34.02%, 0.84, $1.65B
OSPN 4.88%, 9.46, 17.90%, 25.88%, 0.02, $859.36M
