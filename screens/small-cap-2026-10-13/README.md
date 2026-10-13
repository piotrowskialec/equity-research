# Small-cap screen: 2026-10-13

**Winner: GRBK (Green Brick Partners)** at $61.83. It passes all 5 gates at today's price, its margins come from its core business, and it is the only finalist whose price assumes a lower return on equity than it has actually earned.

Data: SEC filings via MetricDuck, with prices at the 2026-10-12 close. Yahoo Finance and Wikipedia are blocked in this environment, so `screener.py` was not run. The same gates were applied to every US SEC filer through MetricDuck instead. That universe is wider than the S&P 600.

## The 5 gates
| # | Gate | Threshold |
|---|---|---|
| 1 | Domicile | US issuers only |
| 2 | Size | $100M ≤ market cap ≤ $3.0B |
| 3 | Valuation | Price / trailing sales ≤ 2.0x |
| 4 | Profitability | Net margin ≥ 10%, ROE ≥ 12%, FCF > 0 |
| 5 | Balance sheet | Net cash, OR (net debt / EBITDA ≤ 1.5x AND debt / equity ≤ 0.60) |

After the gates, a by-hand quality review checks whether the margin is organic. It looks at net income vs operating cash flow, 3-year revenue CAGR, and the multi-year margin trend.

## Mistakes in the first run, and their fixes
| # | Mistake | Fix | Effect |
|---|---|---|---|
| 1 | Used stored market caps, some months old | Re-priced every candidate near a threshold at the 2026-10-12 close | INSP (now 2.30x P/S), APAM (2.10x), ASIC (2.42x) and MNTN (2.34x) drop out. GRBK and TDC come in after falling below $3B. |
| 2 | Applied D/E ≤ 0.60 to every company | Gate 5 allows net-cash companies through at any D/E, as the protocol says | No net-cash name had been wrongly excluded, but the logic now matches the protocol |
| 3 | Trusted the database's "total debt" | Checked the debt notes in the filings for names with missing or implausible debt figures | CSV shows $6M of debt in the database but $526M in its 10-Q (D/E 1.88), so it fails. TRN's debt is untagged (liabilities $7.09B vs equity $1.14B), so it fails. |
| 4 | Required a P/S figure to exist | Re-screened without the P/S filter and computed P/S by hand | No names were missed (62 = 46 above 2.0x + 16 at or below) |
| 5 | Ranked by trailing ROE | Ranked by valuation against each company's own ROE history | The top-ROE names were the most distorted (one-off gains, tax benefits, catastrophe-free years) |

## Gate and quality audit (live prices)
| Ticker | Gates 1–5 | Margin quality | Verdict |
|---|---|---|---|
| **GRBK** | **Pass:** P/S 1.34x, margin 14.7%, ROE 15.7%, FCF $111.6M, ND/EBITDA 0.25x, D/E 0.12 | Net margin 13.6–18.5% in each of FY2021–25 and 13.1–18.7% in each of the last 8 quarters | **Winner** |
| SKWD | Pass: P/S 1.54x, margin 10.8%, net cash | Net margin has fallen 5 quarters running (12.8% to 10.0%). The Q1 2026 acquisition added $383M of goodwill and intangibles, $366M of debt and 10% more shares. | Overvalued in both models |
| ITIC | Pass: P/S 1.86x, no debt | FY2022–25 margins 8.4% / 9.7% / 12.0% / 12.9%; title-insurance volumes move with the housing cycle | Overvalued |
| AMSF | Pass: P/S 1.38x, no debt | Margin fell from 20.2% to 14.0%. FY2025 operating cash flow was $11M against $47M of net income. Dividends are 133% of earnings. | Overvalued |
| TILE | Pass: P/S 1.41x, ND/EBITDA 0.52x | FY2021–25 margins 4.6% / 1.5% / 3.5% / 6.6% / 8.4%; only the trailing year (10.1%) clears 10%. Revenue CAGR 2.2%. | Overvalued |
| HMN | Pass, barely (ND/EBITDA 1.49x, ROE 12.2%) | FY2021–25 margins 12.8% / 1.4% / 3.0% / 6.4% / 9.5% | Cyclical; fails the quality review |
| HIPO | Pass | Last 3 quarters' net margins 5.0% / 5.8% / 7.0%. A single quarter (Q3 2025, about $98M) makes up about 80% of trailing net income. | Distorted |
| BLBD | Pass | Q3 FY26 net income of $185.3M vs operating income of $62.7M; underlying margin about 8–9% | Distorted |
| PSIX | Pass | FY25 net income $114.0M vs operating cash flow $24.1M | Distorted |
| NUTX | Pass | Arbitration revenue, a $38.4M fee reversal, restatements | Distorted; also fails the ethics screen |
| HRTG, UVE | Pass | A year with few catastrophes; multi-year margins of −23% to 7.5% | Cyclical |
| TDC | Pass: P/S 1.69x, no debt after repaying $450M | Net margin 27% vs operating margin 7.5% (tax benefit). Guiding revenue down 4–6% for Q3. | Distorted |
| GPOR | Pass: P/S 1.90x, D/E 0.50 | Margins track gas prices (Q2 revenue −27.7%) | Excluded: fossil-fuel extraction (ethics screen) and commodity margins |
| UNB | Pass, barely (P/S 1.99x) | Bank with equity at about 5.5% of assets; gate 5 does not measure deposit leverage | Excluded as too leveraged for this protocol |
| UPWK, BLKB, WLFC, ECPG, CSV, TRN | **Fail gate 5** (D/E 1.18 / 17.2 / 3.28 / 4.13 / 1.88 / untagged) | | |
| INSP, APAM, ASIC, MNTN, EPAC, FTK, TRS, CTS, MGRC, NPKI, BKTI, INOD, ADMA | **Fail gate 3** at live prices | | |
| XPEL, BHF | **Fail gate 4** (FCF −$4.5M; operating cash flow −$538M) | | |
| QTWO, AVPT, EXPO, IPAR, TDW, ITRI, DORM, GEO, VNT, OII, ATMU, EXLS, FIZZ | **Fail gate 2** (above $3.0B at live prices) | | |
| SPNT | **Fail gate 1** (Bermuda) | | |

## Valuation of the finalists (`models/smallcap_valuation.py`)
The same residual-income model is used for every company, with scenario ROEs taken from each company's own filed history:

- **Bear:** 75% of the lower of its worst FY2021–25 ROE and its TTM ROE.
- **Base:** the lower of TTM ROE and the 5-year median.
- **Bull:** the higher of the two.
- **Discounting:** 10% cost of equity, weighted 25/50/25.

Two variants set the range:

- **Strict:** ROE fades fully to the 10% cost of equity by year 10, with no terminal value. This is the floor.
- **Persistent:** ROE fades halfway, then holds that level, growing 3% a year.

| Ticker | Price | Strict FV | Persistent FV | Upside (strict / persistent) | ROE the price implies (strict) | 5-yr median ROE |
|---|---|---|---|---|---|---|
| **GRBK** | $61.83 | $59.51 | $94.24 | **−4% / +52%** | **18.5%** | **25.1%** |
| SKWD | $59.88 | $34.04 | $52.08 | −43% / −13% | 29.1% | 15.9% |
| AMSF | $24.96 | $16.39 | $20.17 | −34% / −19% | 36.3% | 18.5% |
| TILE | $35.20 | $14.24 | $21.40 | −60% / −39% | 45.0% | 16.0% |
| ITIC | $289.21 | $159.73 | $172.94 | −45% / −40% | 34.0% | 12.3% |

GRBK is first under both variants. It is the only finalist priced below its demonstrated return on equity: the price implies 18.5%, while its 5-year median is 25.1% and its worst year was 18.0%. Each of the others would need ROE well above anything it has earned.

## GRBK brief
| Metric | Value |
|---|---|
| Market cap / P/S | $2.66B / 1.34x |
| P/E (TTM) / P/B | 9.2x / 1.35x (book value per share $45.93, parent equity only) |
| Net margin / operating margin (TTM) | 14.7% / 21.2% |
| ROE (TTM) / 5-yr median | 15.7% / 25.1% |
| Book value per share growth | $17.23 (FY2021) → $43.02 (FY2025): 25.7% a year |
| Revenue: 3-yr CAGR (FY22→FY25) / TTM YoY | 5.1% / −5.5% |
| Net debt / EBITDA, D/E | 0.25x, 0.12 |
| Share count | 50.76M (FY2021) → 43.01M, down 15% |

**Margin is organic:** operating income is well above net income in every period, and there is no below-the-line gain.

**Cash conversion is the real weakness:**

- Over FY2021–25, operating cash flow was $451M against $1,461M of net income (31%). Inventory grew $1,249M.
- Profits went into land and homes under construction. That is why book value compounded at 25.7% a year.
- In a housing downturn that land could be written down. Gross margin has already fallen from 34.1% (FY2024) to about 30% as buyer incentives rise.

**Governance flag:**

- In May 2026 the company filed an amended FY2025 10-K (10-K/A). It restated revenue for closing-cost incentives and interest-rate buy-downs (ASC 606), which are now recorded as a revenue reduction.
- Restated revenue and cost of sales both fell; net income was unchanged.
- The auditor's opinion was changed to "internal control not effective" (material weakness). Remediation is in progress.

**Catalysts:**

- **Q3 2026 results**, expected late October (estimated; Q2 was filed July 29). Q2 net new orders were up 19% to 1,079.
- **The FY2026 10-K**, about February 2027: it should show whether the material weakness has been remediated.
- **Buybacks continue:** share count is down 1.3% over the past year.
- **Mortgage rates:** affordability is the main driver of buyer incentives.

**Thesis killers:**

- Two consecutive quarters with net margin below 12%.
- Two consecutive quarters with net orders down year on year.
- Land or inventory impairments.
- The material weakness not remediated in the FY2026 10-K.
- Any new restatement that changes net income.

**Levels (rule-based):**

- **Starter** at or below $62. That is the strict-model fair value, with a strict-bear downside of −21% to $49.
- **Add** at or below $55 (persistent bear value).
- **Full position** at or below $49 (strict bear value).
- **Persistent-model fair value:** $79 (base case), $94 (probability-weighted).

**Limitations:**

- Scenario ROEs, the 10% cost of equity, and the fade shape are judgment calls. The ranking is robust to them, but the dollar values are not.
- Payout ratios are trailing.
- GRBK is outside the tech coverage list in `CLAUDE.md`. It is included because this protocol screens all US small caps.

## Files
- `screener.py`: the corrected yfinance screener. Fixes are listed in its docstring. Every ticker gets a pass or fail reason in `screener_audit.csv`.
- `generate_universe.py`: S&P 600 universe with a User-Agent fix, plus an optional `--include-midcap` flag that adds the S&P 400.
- `valuation.txt`: output of `python3 models/smallcap_valuation.py`.
