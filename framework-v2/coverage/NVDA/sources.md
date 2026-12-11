# NVDA sources (NVIDIA Corporation), collected 2026-12-11

Market date 2026-12-10 (Thursday; run on Friday 2026-12-11 before the open). Every number carries its source. Estimates are labelled. Research only, not advice.

## What the company is
Accelerated computing: data-center GPUs, systems and networking (Compute & Networking segment) plus Graphics. Fiscal year ends late January. Q3 FY2027 (to 2026-10-25) revenue $115,844M, +104.5% on Q3 FY2026 ($56,645M = 9M 147,811 - H1 91,166). Rubin systems started shipping in Q3 FY2027 (10-Q MD&A).

## Price and recent move (rule 10)
| Date | Close | Source |
|---|---|---|
| 2026-11-10 | $168.785 | MetricDuck get_stock_price (IEX) |
| 2026-12-03 | $150.50 | same |
| 2026-12-04 | $138.66 | same (Form 12b-25 late-filing notice, material weaknesses) |
| 2026-12-09 | $132.89 | same |
| 2026-12-10 | **$125.57** (Massive grouped bar, `watchlist/prices/2026-12-10.csv`, used in the model) | Massive |

The fall from 2026-11-10 to 2026-12-10 is -25.6%, above rule 10's 15% line. Explained by filed events: the 2026-12-04 12b-25 notice, the 2026-12-09 10-Q (material weaknesses, the board's independent investigation of the CEO, possible export-control fines "could be material"), the derivative suits filed 2026-12-04 and 2026-12-08. Press (comparison only, not inputs): [Motley Fool 2026-12-07](https://www.fool.com/coverage/stock-market-today/2026/12/07/stock-market-today-dec-7-nvidia-falls-after-delayed-10-q-filing-discloses-material-internal-control-weaknesses/), [heygotrade 2026-12-10](https://www.heygotrade.com/en/news/nvidia-nvda-stock-news-december-11-2026/). The IEX print of $125.65 on 2026-11-20 followed by $165.19 on 2026-11-23 was not checked against Massive: not used.

## Inputs (filed figures, $M)
| Item | Value | Source |
|---|---|---|
| Revenue Q1 / Q2 / Q3 FY2027 | 81,615 / 96,221 / 115,844 | 10-Qs [Q1 0001045810-26-000052](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000052/nvda-20260426.htm), [Q2 0001045810-26-000075](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm), [Q3 0001045810-26-000101](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm) |
| **revenue0_mn (TTM to 2026-10-25)** | **361,807** = 215,938 (FY2026) - 147,811 (9M FY2026) + 293,680 (9M FY2027) | MetricDuck get_metric_history revenues TTM; 10-K FY2026 [0001045810-26-000021](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm) |
| Revenue FY2024 / FY2025 / FY2026 | 60,922 / 130,497 / 215,938 | 10-Ks via MetricDuck get_financials |
| Operating income Q1 / Q2 / Q3 FY2027 | 53,536 / 63,734 / 77,520 (operating margin 65.6% / 66.2% / 66.9%) | 10-Qs |
| Pre-tax income 9M FY2027 / tax 9M | 220,427 / 37,130; tax rate 16.84% | XBRL, 10-Q Q3 |
| Operating cash flow TTM | 158,863 = 102,718 + 122,675 - 66,530 | MetricDuck TTM (10-K, 10-Qs) |
| Capex TTM | 10,140 | same |
| Stock pay TTM | 7,675 | MetricDuck get_metric_history stock_comp TTM |
| Interest income 9M FY2027 / Q3 | 1,618 / 581 | XBRL InvestmentIncomeInterest, 10-Q Q3 |
| Cash and equivalents (2026-10-25) | 29,089 | 10-Q Q3 balance sheet |
| Marketable debt securities | 24,423 | 10-Q Q3 Note (Cash and Investments) |
| Marketable equity securities | 44,219 current + 4,669 long-term in other assets (lock-ups to December 2027; $21.0B under short-term lock-ups) | same |
| Debt | 32,371 long-term, 0 current | 10-Q Q3 balance sheet |
| **net_debt_mn** | **-21,141** = 32,371 - 29,089 - 24,423 | computed |
| **shares_mn** | **24,063** (balance sheet 2026-10-25) | 10-Q Q3 |
| Dividends | $6,000M in Q2 and in Q3 FY2027 ($0.25 a share a quarter) vs $974M in all of FY2026 | cash flow statements |
| Buybacks | 19,312 / 19,732 / 22,122 in Q1 / Q2 / Q3 FY2027; shares -0.35% a quarter | same |
| Equity investments | $114B total and $20B more committed at 2026-10-25; $11B more bought or committed to 2026-12-07 | 10-Q MD&A |
| Supply and capacity commitments | $390B; $8B prepaid to suppliers | 10-Q MD&A |
| Neocloud cloud-service commitments | $32B (typically 6 years) | 10-Q MD&A |
| Guarantees | up to $105B for ~4.25 GW at SB Energy's PORTS-Pike campus (OpenAI 20-year leases), effective as leases start | 10-Q MD&A |

## Free cash flow, owner basis (rule 12)
| Step | $M | Source |
|---|---|---|
| GAAP operating cash flow TTM | 158,863 | above |
| less capex | -10,140 | above |
| less stock pay | -7,675 | above |
| less after-tax interest income on cash and debt securities (counted in net_debt_mn) | -1,828.6 = 2,199 x (1 - 16.84%); 2,199 = 1,618 (9M) + 581 **ESTIMATE** for Q4 FY2026 (Q3 FY2027 repeated; Q4 FY2026 alone not pulled) | above |
| **fcf0** | **139,219.4 (38.48% of revenue)** | |

- No finance-lease check was pulled for this run (rule 16a): `footnote_leases` not read. MISSING; the Q3 10-Q leases note is about 310 words and goes in the next refresh.
- Working capital took cash in the TTM (receivables +18.1B and inventory +8.1B in Q3 alone), so TTM OCF is below earnings. Not normalized up.
- Equity investments (FY2026 investing outflow 52.2B in total) are left out of FCF. Some fund customers (frontier labs, neoclouds), so part of the revenue rests on NVIDIA's own financing: the Bad case carries it, not fcf0.
- EV / fcf0 at $125.57: (125.57 x 24,063 - 21,141) / 139,219.4 = **21.6x**.

## Build sheet (judgment, written before the first run; inputs frozen after it)
Year-3 value = owner FCF margin x revenue x EV/owner-FCF multiple, plus kept cash, plus dividends (17% of FCF = $24.0B a year run-rate / fcf0). Base revenue $361,807M, margin 38.48%, starting multiple 21.6x. Q3 FY2027 revenue annualized is $463B, so flat quarters from here already mean +28% on the TTM: year-1 growth is mostly already in the order book unless quarters fall.

Cost of equity 13.56% = 5.06% + 1.5 x 5% + 1.0% governance. Beta 1.5 and the premium are judgment (no measured beta; see `model.json` notes). Adjustment: marketable equities at 75% (+36,666). Non-marketable investments (~$65B ESTIMATE) not counted. Contingent: modelled export-fine and litigation range, median $2B, P95 $15B (not filed: NVIDIA "cannot estimate").

| Scenario | Chance | Growth y1 / y3 | Year-3 revenue (approx.) | Margin y3 | Multiple | Shares a year | Why |
|---|---|---|---|---|---|---|---|
| Bad | 25% | +10% / -30% | ~250,000 | 25% | 14x | 0% | AI capital-spending digestion: neoclouds can't finance builds (10-Q names the strain), customer financing unwinds, quarters fall from the $116B Q3. Fixed supply ($390B) and cloud ($32B) commitments squeeze margin. 14x a cyclical-trough multiple. Buybacks stop. |
| Weak | 30% | +20% / -10% | ~410,000 | 33% | 18x | -0.5% | Growth stalls after Rubin's first year; revenue ends near the Q3 run-rate less a downturn year; margin down 5 points on price competition (custom chips) and commitments. |
| Expected | 30% | +35% / +5% | ~615,000 | 37% | 20x | -1.0% | The run-rate holds and grows a little; growth fades to +5% by year 3; margin slightly under today's; multiple a little below today's 21.6x. Buybacks continue. |
| Strong | 15% | +50% / +20% | ~880,000 | 40% | 24x | -1.5% | Rubin and inference demand keep compounding; supply grows; margin holds near the peak. |

Chances: Bad and Weak together 55% because the 10-Q itself says neoclouds face financing and power delays, NVIDIA now guarantees and funds part of its own demand ($105B guarantee, $32B cloud commitments, $114B investments), and a semiconductor boom has not yet been followed by its bust in this record. Judgment.

## First run (2026-12-11) and levers (rule 69)
FAIRLY VALUED: 35% chance worth more than $125.57; median $97.41; 80% range $43.85-$206.95. At correlation 0 / 1: 23% / 39% (OVERVALUED at 0, so it is marked \*).

| Lever, alone | Chance |
|---|---|
| Model as run | 35% |
| Beta 1.0, no governance premium | 41% |
| Beta 1.3 | 36% |
| Every year-3 multiple +4x | 45% |
| Non-marketable investments added at 50% (+32,500) | 35% |
| Bad 15% / Expected 40% | 43% |

No single lever takes it near UNDERVALUED (75%). The price asks for the Expected case or better, valued at about today's multiple.

## Eligibility and ethics (2026-12-11)
Industry: semiconductors; not in any excluded category; not in `never_tickers`.

| Search (one regulator per search, rule 41) | Result |
|---|---|
| SEC (web, "Nvidia SEC enforcement settlement order") | SEC order 2022-05-06 (Release 33-11060, File 3-20844): violated Securities Act 17(a)(2)/(3) and the reporting rules over crypto-mining disclosure; $5.5M; [order](https://www.sec.gov/files/litigation/admin/2022/33-11060.pdf), [press release](https://sec.gov/news/press-release/2022-79). **Outside the 3-year window** (before 2023-12-11). |
| FTC (web, "Nvidia FTC consent order deceptive") | None. Only the Arm merger challenge (dismissed 2022, competition) |
| State attorneys general (web, "Nvidia state attorney general settlement") | None. A 2024 advocacy letter, no action; private crypto class action settled for $290M (not a regulator) |
| Commerce / BIS (web, "Nvidia Bureau of Industry and Security export penalty Megaspeed 2026") | No penalty against NVIDIA found. Commerce and DOJ investigating Megaspeed; BIS added seven Megaspeed-linked entities to the Entity List |
| China SAMR (web, "Nvidia China SAMR anti-monopoly decision Mellanox") | Preliminary finding 2025-09-15 that NVIDIA breached Mellanox merger conditions: an antitrust finding, not deceptive practice |
| 10-Q Q3 FY2027 Note 10 and Item 4 | SEC, DOJ, Commerce and multiple state authorities investigating Megaspeed, export compliance, the CEO's relationships, internal controls, board decisions and **public disclosures**. Securities class actions (incl. Lynn v. NVIDIA, Section 11, bond offering of June 2026) and derivative suits (Jennis, Arrington, Sherrill). Material weaknesses; 10-K ICFR opinion no longer to be relied on. |

Classification: no regulator finding of deceptive practice inside 3 years, but open government investigations include NVIDIA's disclosures. Under rules 24 and 32 this is the user's call: `hold_reason` set (board ⚑). Limit: web searches, not a pull of each regulator's database.
