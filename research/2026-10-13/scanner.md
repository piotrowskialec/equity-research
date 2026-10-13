# Market scan: 2026-10-13

Research and education only. Data from the Bigdata.com market and US country tearsheets (FMP and FXStreet data), pulled 15:49-16:04 UTC and saved in `data/snapshots/2026-10-13/`. The Market Scanner agent saved the snapshots and candidate ideas, then stopped at the account's session limit. The orchestrator wrote this file from those snapshots.

## Market summary (16:00 UTC)
| Asset | Last | 1D | 1M | YTD |
|---|---|---|---|---|
| S&P 500 | 7,793 | -0.18% | +1.8% | +13.9% |
| Nasdaq 100 | 30,442 | -0.73% | +3.7% | +20.6% |
| Russell 2000 | 2,775 | -0.71% | -4.4% | +11.8% |
| KOSPI | 6,035 | **-5.46%** | **-12.7%** | +43.2% |
| TAIEX | 48,341 | -1.95% | +4.7% | +66.9% |
| VIX | 15.45 | +1.6% | -2.5% | +3.3% |
| US 10-year (2026-10-09) | 5.24% | +2 bp | +29 bp (1M ago 4.95%) | n/a |
| WTI / Brent futures | $94.10 / $105.87 | +0.4% / -0.7% | -6.0% / +1.2% | +63.2% / +73.2% |
| Gold | $4,182 | -0.2% | -5.1% | -4.7% |
| EUR/USD | 1.12 | +0.3% | -3.4% | -4.8% |
| Bitcoin | $83,413 | +2.0% | +8.6% | -6.0% |

![YTD](../../reports/charts/2026-10-13/cross_asset_ytd.png)

## Unusual activity (desk thresholds)
- **KOSPI -5.46%, EWY -2.85%** (country index threshold 1.5%). The cause could not be confirmed: `DATA MISSING: news on the Oct 13 Korea sell-off; Bigdata.com search credits ran out and web search returned no dated report`. Earlier 2026 KOSPI sell-offs came from foreign selling of chip stocks and from the Middle East conflict ([Peninsula Qatar, Jun 23](https://www.thepeninsulaqatar.com/article/23/06/2026/seoul-stocks-suffer-sharp-losses-as-kospi-plunges-10); [HL](https://www.hl.co.uk/news/south-korean-retail-investors-panic-as-world-beating-stock-gains-vanish)).
- **Coverage single stocks at or beyond 4%:** IONQ -4.15%. Also weak: MP -3.19%, RIOT -2.80%, VRT -2.37%. Stronger: META +2.58% (Bigdata.com portfolio tearsheet, 16:01 UTC).
- **Breadth:** the Russell 2000 is below its 50-day average (2,775 vs 2,928); the momentum factor fell 1.41% against the S&P 500 today.

## Key news
- **Oil:** Iran has launched more than a dozen strikes on shipping near Hormuz since late September, and the US blockade of Iranian ports continues ([Benzinga via Bigdata.com, 05:42 UTC](https://app.bigdata.com/documents/F2871A99CC3217AD69640C527A64CE99)). Counter-evidence: Saudi output rose about 2 mb/d in September as Hormuz shipments resumed, and OPEC cut its 2026 demand-growth forecast to 200k b/d ([MT Newswires via Bigdata.com, 14:18 UTC](https://app.bigdata.com/documents/EB118066E3ACC523B763A617F299ED8F)). Spot Brent (EIA) was $125.44 on Oct 6, versus $105.87 for futures today: the squeeze is in physical barrels.
- **Rates:** the 10-year touched a 24-year high of 5.365% last week. The Fed hiked to 4.00% on Sep 16. Goldman Sachs' CEO said on its Q3 call that markets price about 75 bp more tightening this cycle across the US, UK and Europe ([Benzinga transcript via Bigdata.com, 14:52 UTC](https://app.bigdata.com/documents/262A287207FE1C33A0C564D0349C9D11)).
- **Macro (Bigdata.com country tearsheet):**
  - September payrolls were +29K (consensus 90K); unemployment is 4.2%.
  - August core PCE was 3.0% y/y (consensus 3.3%).
  - ISM manufacturing prices paid were 77.9.
  - Michigan sentiment is 46.3, and 1-year inflation expectations are 4.7%.

## Calendar
| When (UTC) | Event | Consensus |
|---|---|---|
| Oct 14 05:00 / 13:00 | ASML Q3 results | |
| Oct 14 12:30 | **US CPI (Sep)** | 0.6% m/m, 3.6% y/y; core 0.2% / 2.5% |
| Oct 14 18:00 | Fed Beige Book | |
| Oct 15 06:00 | TSMC Q3 results | |
| Oct 15 12:30 | US PPI, retail sales, Empire, Philly Fed | Core PPI 4.4% y/y; retail sales +0.3% |
| Oct 16 03:30 | **Fed Chair Warsh speaks** | |
| Oct 19 02:00 | China Q3 GDP, September activity data | |
| Oct 20 20:45 | Netflix Q3 | |
| Oct 21 | VRT, META, IBM, TSLA Q3 | |
| Oct 28 18:00 | FOMC decision | |

## Watchlist
| Asset | Why | Trigger | Updated (UTC) |
|---|---|---|---|
| SPY | Trend filter long; CPI risk | Hold above ~767.7 (50-day) after CPI | 2026-10-13 16:00 |
| IEF | 10-year at a 24-year high | Entry 89.00-89.30 after CPI; void if 10-year > 5.365% | 2026-10-13 16:04 |
| XLE | Oil shock, extended (RSI 68.7) | Pullback to 62.80-63.50 | 2026-10-13 16:04 |
| VRT | -2.4%, target median +53% | Q3 results Oct 21 | 2026-10-13 16:01 |
| KOSPI / EWY | -12.7% in a month | Cause unknown; watch only | 2026-10-13 16:00 |

## Candidate ideas
XLE long on a pullback, and IEF long conditional on CPI: see `candidates/scanner.json`.

## Data gaps
- Cause of today's KOSPI fall (see above).
- Fresh news after ~16:00 UTC: Bigdata.com credits were exhausted.
- The G7 table lists US CPI at 4.6%, which conflicts with August CPI of 3.4%; treated as a mislabeled series.
