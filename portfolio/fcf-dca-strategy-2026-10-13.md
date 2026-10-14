# FCF and DCA strategy for the brokerage portfolio (2026-10-13)

Research and education only; not investment advice, and nothing here places orders. Weights come from the brokerage positions page (2026-10-13 close). This repo is public, so share counts, prices paid, dollar values and the account number are deliberately left out; everything is expressed as weights and percentages. Every number below is reproduced by `python3 models/portfolio_fcf_dca.py` (illustrative $100,000 account); pass your own account value and monthly amount to size it.

**Bottom line**
- **The book is priced for very fast growth.** Its weighted FCF yield is 1.52%, against a 5.24% risk-free 10-year Treasury.
- **Concentration is the main risk.** AMD alone is 28% of the portfolio, and semiconductors (AMD, NVDA and MU) are 45.5%. AMD's price implies true FCF compounding 34% a year for 10 years.
- **The strategy:** keep every winner (no forced sales and no realized tax), and steer all new money by FCF quality:
  - toward AAPL, MSFT, GOOGL, NVDA, META, IBM and AMZN;
  - nothing to AMD while it is above 15% of the book;
  - nothing to IONQ or MP while their free cash flow is negative.
- **DCA as a method:** history favours a lump sum 63% of the time, so DCA earns its place for money that arrives monthly and for discipline, not for higher returns.

## 1. What you own
| Ticker | Weight | Gain | FCF yield | True FCF yield | Growth the price implies (10 yr) | Target weight |
|---|---|---|---|---|---|---|
| AMD | **28.2%** | +500% | 0.87% | 0.69% | **35%/yr** | 12% (cap 15%) |
| NVDA | 10.6% | +61% | 2.32% | 2.19% | 18%/yr | 12% |
| GOOGL | 8.2% | +12% | 1.25% | n/a | 26%/yr | 12% |
| AAPL | 8.2% | +160% | 2.73% | n/a | 15%/yr | 12% |
| MSFT | 7.7% | +82% | 1.67% | 1.36% | 25%/yr | 12% |
| META | 7.1% | +15% | 2.16% | 1.09% | **28%/yr** | 10% |
| IBM | 6.8% | +66% | **6.87%** | n/a | 3%/yr | 8% |
| MU | 6.7% | −8% | **5.84%** | n/a | 5%/yr | 5% |
| TSLA | 6.1% | −16% | 0.38% | n/a | **43%/yr** | 4% |
| IONQ | 4.0% | −37% | −3.57% | n/a | negative FCF | 2% (no adds) |
| MP | 3.9% | −29% | −7.77% (est.) | n/a | negative FCF | 2% (no adds) |
| AMZN | 2.4% | +3% | −0.27% | n/a | negative FCF (capex) | 6% |
| Cash | 0.05% | | | | | |

Definitions:
- **FCF yield:** trailing-12-month free cash flow divided by market cap.
- **True FCF yield:** FCF minus stock compensation, where that was found. It is the repo's standard in `docs/methodology.md`.
- **Implied growth:** the 10-year FCF growth that equates today's market cap to a DCF at a 10% discount rate with 3% terminal growth. It uses true FCF where available, otherwise reported FCF.

How to read the table:
- **IBM and MU** are the only holdings whose cash yield beats Treasuries. MU's is a peak-of-cycle memory year, so treat it as cyclical.
- **AMD, META and TSLA** need sustained growth of 28-43% a year for a decade just to earn 10%. That is a bet on growth, not on cash flow.
- **GOOGL and META** have FCF temporarily depressed by record AI capex: Alphabet's 2026 capex guide is $195-205B and Meta's is $130-145B. Their yields will look better if that spending pays back.
- **AMZN** is negative for the same reason: its trailing-12-month operating cash flow was $161B, but capex took FCF to −$7.6B.

## 2. Target allocation (judgment, labelled)
| Tier | Names | Target | Rule |
|---|---|---|---|
| A: durable FCF at scale | AAPL 12, MSFT 12, GOOGL 12, NVDA 12, META 10, IBM 8 | 66% | Main destination for new money |
| B: cyclical, capex-depressed or richly valued | AMD 12 (hard cap 15%), AMZN 6, MU 5, TSLA 4 | 27% | Add only below target; AMD gets nothing while above its cap |
| C: negative FCF | IONQ 2, MP 2 | 4% | Hold or exit; never add |
| Cash | | 3% | Dry powder for the price-disciplined adds below |

On these targets the book's weighted FCF yield rises from 1.52% to 1.95%. That still trails Treasuries: this remains a growth portfolio, but a less concentrated one with more cash generation behind it.

## 3. The DCA plan
**Mechanics.** Each month, split the contribution across names that are below target, in proportion to how far below they are. Names excluded that month get nothing:
- IONQ and MP (negative FCF);
- any name at or above its cap;
- any name above target.

Prices are held flat in this projection, so it shows where money goes, not what it will be worth. Contributions are expressed as a share of today's account value per month, for 24 months.

| Destination (share of new money) | 1% of the account per month | 2% of the account per month |
|---|---|---|
| MSFT | 19% | 18% |
| AAPL | 18% | 17% |
| GOOGL | 18% | 17% |
| META | 14% | 14% |
| AMZN | 14% | 12% |
| NVDA | 10% | 12% |
| IBM | 8% | 9% |
| MU | — | 1% |
| AMD weight after | 28.2% → **22.7%** | 28.2% → **19.0%** |
| Semiconductors after | 45.5% → 38.6% | 45.5% → 35.0% |

Run your own numbers locally with `python3 models/portfolio_fcf_dca.py <account value> <monthly> <months>`.

**Price discipline on top of the schedule.** Skip a month's purchase in a name whose price has run more than 10% above its 50-day average. Hold that slice as cash and redeploy it on pullbacks. For the names with house memos, the memo levels win: NVDA's accumulation zone is at or below $162 (`portfolio/watchlist.md`), so its DCA slice goes to cash until then.

**The AMD decision is yours.** The position is up about 500%, and gains are taxable on sale in this individual (taxable) account. Two honest paths:
1. **Dilute only:** no sales, and let new money shrink AMD. Expect it to stay at about 19-23% of the book for two years at these contribution levels.
2. **Trim to the 15% cap now:** sell about 47% of the AMD position, using long-term lots first. Roughly 83% of the sale proceeds would be realized gain.

The model doesn't choose for you. Path 2 cuts the single-stock risk sooner, and path 1 avoids the tax.

## 4. DCA vs lump sum: what history says
S&P 500 monthly data, 1871-2026, price only:

| Approach | Lump sum ahead | Lump sum's mean edge |
|---|---|---|
| 6-month DCA vs lump sum | 61% of 1,863 windows | +1.3% of capital |
| 12-month DCA vs lump sum | 63% of 1,857 windows | +3.1% of capital |

Markets rise more often than they fall, so money invested sooner usually ends ahead. DCA is still the right tool here for two reasons:
- Your new money arrives monthly, so investing it as it arrives is effectively a lump sum each month.
- In a regime with a 5.24% 10-year yield, an oil shock and stretched valuations, a rule that buys more shares when prices fall protects against regret and bad timing.

If you receive a windfall, history favours investing most of it at once. Splitting it over 3-6 months is a reasonable compromise when valuations are this high.

## 5. What would change the plan
- **AMD:** FCF growth that actually compounds above 30% for several quarters would justify a higher cap. A memory or AI-capex downturn would argue for trimming sooner.
- **GOOGL, META and AMZN:** if their capex stops converting to revenue growth, move their targets down. If FCF recovers, move them up.
- **IONQ and MP:** re-admit to the DCA only after two consecutive quarters of positive operating cash flow net of capex.
- **Ethics gate:** any regulator finding of deceptive practice removes a name from new purchases (`config/desk.yaml`).

## 6. Data and limitations
- **Sources are mostly secondary.** FCF figures are search-result summaries of company filings and releases, each labelled with its source in `models/portfolio_fcf_dca.py`, and were refreshed by web search on 2026-10-14. NVDA's comes from SEC XBRL data (via MetricDuck). Once the SEC hosts are allowed, `python3 models/portfolio_fcf_dca.py --sec` replaces them with filing values via OpenBB.
- **Some figures are estimates or differ by definition:** MP is annualized first-half burn. IBM is FY2025 used as the trailing figure (first half 2026 was flat), on IBM's own definition, which excludes financing receivables. META is operating cash flow less property purchases; Meta's own FCF also deducts finance-lease principal and is lower. TSLA is the sum of four reported quarters. The AMZN and MU market caps are estimates from share counts.
- **Stock comp is incomplete:** it was found for NVDA, AMD, MSFT and META only. For the others the true FCF yield is unavailable, and their reported FCF yield overstates owner cash flow.
- **Market caps are used instead of enterprise values.** That understates the cash cushion at NVDA, AAPL, MU and IONQ and the debt at IBM.
- **The target weights and the 15% AMD cap are judgment calls,** not optimized outputs.
- **Before acting:** check the figures against the 10-Q/10-K, and consider taxes and your own circumstances.

Sources (web search, 2026-10-14; secondary unless marked as a filing or company release):
- **AMD:** [Stock Titan](https://www.stocktitan.net/financials/AMD/) (TTM to June 2026, from the 10-Q).
- **MSFT:** [StockAnalysis](https://stockanalysis.com/stocks/msft/financials/cash-flow-statement/) (FCF and stock comp) and [TIKR](https://www.tikr.com/blog/did-microsoft-really-cut-its-capex-heres-the-accounting-move-behind-the-headline).
- **GOOGL:** [Alphabet Q2 2026 slides](https://s206.q4cdn.com/479360582/files/doc_financials/2026/q2/2026q2-alphabet-earnings-slides.pdf) (company) and [8-K exhibit](https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000066/googexhibit991q22026.htm) (filing).
- **META:** [GuruFocus](https://www.gurufocus.com/term/total-free-cash-flow/META) for TTM FCF, the [Q2 8-K exhibit](https://www.sec.gov/Archives/edgar/data/0001326801/000162828026050596/meta-06302026xexhibit991.htm) (filing) for the quarter, and [Macrotrends](https://www.macrotrends.net/stocks/charts/META/meta-platforms/stock-based-compensation) for stock comp.
- **AAPL:** [Stock Titan](https://www.stocktitan.net/financials/AAPL/).
- **IBM:** [Q4 2025 8-K exhibit](https://www.sec.gov/Archives/edgar/data/51143/000005114326000004/ibm-20260128xex991.htm) (filing) and [Q2 2026 release](https://newsroom.ibm.com/2026-07-22-IBM-RELEASES-SECOND-QUARTER-RESULTS) (company).
- **AMZN:** [Nasdaq (Amazon release)](https://www.nasdaq.com/press-release/amazoncom-announces-second-quarter-results-2026-07-30).
- **TSLA:** [Q3 2025 update](https://www.sec.gov/Archives/edgar/data/1318605/000162828025045861/exhibit991.htm) (filing), [Quartr Q4 2025](https://quartr.com/events/tesla-tsla-q4-2025_3ek6D0lv), [Q2 2026 (CleanTechnica)](https://cleantechnica.com/2026/07/25/tesla-1-1-billion-negative-free-cash-flow-betting-the-companys-survival-again/).
- **MU:** [Q4 FY2026 8-K exhibit](https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000018/a2026q4ex991-pressrelease.htm) (filing).
- **MP:** [SEC 10-Q](https://www.sec.gov/Archives/edgar/data/0001801368/000180136826000048/mp-20260630.htm).
- **IONQ:** [Stock Titan](https://www.stocktitan.net/financials/IONQ/) (TTM) and [StockStory](https://stockstory.org/us/stocks/nyse/ionq/news/earnings/ionq-nyseionq-exceeds-q2-cy2026-expectations-guides-for-strong-full-year-sales) (quarter).
