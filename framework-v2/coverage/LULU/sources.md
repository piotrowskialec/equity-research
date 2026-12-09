# LULU sources (lululemon athletica), collected 2026-12-02

| Item | Value | Source |
|---|---|---|
| Close | $103.89 on 2026-12-01 | Massive `/v1/open-close/LULU/2026-12-01` |
| Shares | 106.57M | MetricDuck overview (10-Q to 2026-08-02) |
| Revenue TTM | $11,090M (+1.74% YoY) | MetricDuck overview |
| FCF by quarter | Q3 FY24 122.18, Q4 1,166.41, Q1 FY25 -271.22, Q2 150.78, Q3 82.44, Q4 959.67, Q1 FY26 87.06, Q2 225.16 ($M); 8-quarter sum 2,522.48 | MetricDuck `fcf` quarterly; latest 10-Q [0001397187-26-000127](https://www.sec.gov/Archives/edgar/data/1397187/000139718726000127/lulu-20260802.htm) |
| Stock pay TTM | $91.23M | MetricDuck `stock_comp` TTM, same 10-Q |
| **fcf0** | **$1,170M** = 2,522.48 / 2 - 91.23 (8-quarter average, smooths the Q1 FY25 inventory build) | computed, ESTIMATE |
| Cash / debt | $1.39B cash and short-term investments; no debt (leases not counted) | MetricDuck overview |
| Margins | Operating margin FY2024 23.67%, FY2025 19.91%, TTM 17.84% | 10-K [0001397187-26-000020](https://www.sec.gov/Archives/edgar/data/1397187/000139718726000020/lulu-20260201.htm); overview |
| 5-year multiples | P/E median 31.1x (p25 16.3x); EV/FCF median 32.1x (p25 19.5x) | MetricDuck overview (full) |
| EV / FCF after stock pay today | 8.3x | computed |

## Build sheet (judgment, written before the first run)
Americas revenue falling (FY2025 -1.0%), China +28.9%, tariffs on margin. Bad: revenue -5% then -2%, FCF margin 7%, 8x (a no-growth apparel multiple). Expected: +3-5%, 11%, 14x (well under the 5-year p25 of 19.5x). Strong: +6-8%, 13%, 18x. Buybacks 3-5% a year (6.4% last year).

# Rebuild on Q3 FY2026 results, collected 2026-12-09

The release came out after the 2026-12-08 close (call 4:30 pm New York), so the $96.12 close does not yet reflect it.

| Item | Value | Source |
|---|---|---|
| Close | $96.12 on 2026-12-08 | Massive grouped daily bar 2026-12-08 (`watchlist/prices/2026-12-08.csv`) |
| Shares | 104.01M at 2026-11-01 (106.57M a quarter earlier) | 10-Q [0001397187-26-000150](https://www.sec.gov/Archives/edgar/data/1397187/000139718726000150/lulu-20261101.htm) |
| Cash / debt | $1,159.87M cash, no debt (leases not counted) | same 10-Q |
| Q3 FY2026 | Revenue $2,343.39M (-8.7%); Americas -16%, comps -13% (Americas -19%); operating margin 11.4% incl. 360 bp from $85.5M IEEPA tariff refunds, about 7.8% without them; EPS $1.74 incl. $0.56 refunds | release [0001397187-26-000149](https://www.sec.gov/Archives/edgar/data/1397187/000139718726000149/lulu-20261202.htm) |
| Outlook | Q4 revenue $3.030-3.130B (-14% to -17%); FY2026 revenue $10.260-10.360B (-7% to -8%); FY2026 EPS $9.56-9.78 ex footwear exit, which includes $1.43 of tariff refunds (9M); footwear exit charges $30-35M in Q4; $1.0B buyback increase (2026-12-02), ~$1.3B remaining | same release (management guidance: a claim, not a fact) |
| Revenue TTM | $10,871.4M = Q4 FY25 3,640.80 + Q1 2,471.60 + Q2 2,415.63 + Q3 2,343.39 | MetricDuck income, quarterly (10-K 0001397187-26-000020 and the three 10-Qs) |
| FCF TTM | $1,305.41M = 959.67 + 87.06 + 225.16 + 33.52 | MetricDuck `fcf` quarterly |
| Stock pay TTM | $97.71M = 24.40 + 29.19 + 21.09 + 23.03 | MetricDuck `stock_comp` quarterly |
| Tariff refunds in FCF | $161.4M after tax = $1.43 x 112.84M (9M average diluted shares, Q1-Q3) (ESTIMATE; one-off, excluded) | release; computed in code |
| fcf0 basis A | $1046.3M = 1,305.41 - 161.4 - 97.71 (TTM, ex refunds, after stock pay) | computed in code, ESTIMATE |
| fcf0 basis B | $856.4M = guided FY2026 underlying net income $911.6M (EPS 9.67 mid - 1.43 refunds = 8.24 x 110.63M, Q1-Q3 diluted and Q4 at period-end 104.01M) + TTM D&A $557.77M - TTM capex $612.94M | computed in code from guidance, ESTIMATE |
| **fcf0** | **$950M** = average of A and B (951.4, rounded; 8.7% of TTM revenue). The old 8-quarter average ($1,170M) carried FY2024 cash flow the guide no longer supports. | ESTIMATE |
| EV / fcf0 today | 9.3x | computed |

## Build sheet (judgment, written 2026-12-09 before the run)
The trend got worse, not better: Americas comps -19%, a Q4 guide of -14% to -17% after Cyber Five, and margin held up only by refunds. A new CEO and the footwear exit are a plan, not evidence. Year 1 runs from the TTM base: Q4 at the guide (~$3.08B), then FY2027 Q1-Q3 at -6% / -3% / 0% / +3% by scenario.

| Scenario | Chance | Growth y1 / y3 | FCF margin y3 | EV/FCF y3 | Shares/yr |
|---|---|---|---|---|---|
| Bad | 30% | -9% / -3% | 6% | 8x | -3% |
| Weak | 30% | -7% / 0% | 8% | 10x | -4% |
| Expected | 28% | -5% / +3% | 10% | 13x | -5% |
| Strong | 12% | -3% / +6% | 12.5% | 17x | -5% |

Changes from the 2026-12-02 model: Bad and Weak weights up 5 points each (the guide cut confirms the downside path); margins 1 point lower (the underlying Q3 operating margin was ~7.8%); multiples 1-3x lower; year-1 growth now negative in every case (the Q4 guide alone is -15%). Expected multiple 13x is still under the 5-year EV/FCF p25 of 19.5x.
