# equity-research

[![tests](https://github.com/piotrowskialec/equity-research/actions/workflows/tests.yml/badge.svg)](https://github.com/piotrowskialec/equity-research/actions/workflows/tests.yml)

Research for an ethical investor, not a gambler. Research and education only: nothing here places orders, connects to a broker or is investment advice.

## Objective
Find stocks in **every US equity facet** (growth, compounders, financials, biotech, cyclicals, real assets, special situations; widened 2026-11-28 from biotech, financial and growth) worth owning **before** their next earnings report, trial result, FDA decision or rate decision, and value them **3 years out**.

- Buy only when the expected return is at least **15% a year** and the compounded return (which punishes big losses) at least **5% a year**, and the worst case is survivable.
- The Bad case must be at least as bad as the stock's real worst 2-year fall over 5 years (**Gate 4, strict**: a stock can't become a buy just by falling).
- Being early means knowing the event date and what the price already assumes (the options-implied move), then acting only on evidence. It does not mean guessing outcomes.
- Every prediction is logged before the event and scored after it, so the system's accuracy is measured, not assumed.

## Status (as of the 2026-11-27 close)
| Item | Now |
|---|---|
| Watchlist | 47 names in [`watchlist/master.csv`](framework-v2/watchlist/master.csv) (expansion blitz 2026-11-28); 13 valued; every facet has at least one name |
| BUY | **None** |
| Buy windows | Only MIAX ($32.51–35.21; close $37.85) and RELY ($19.58–20.57; close $21.84) can become a BUY at some price. The other 11 can't with today's Bad cases; AII is closest (asymmetry gap −3.1%); GNTX (valued 2026-11-28) is below buy-below ($19.87 vs $20.76) but has no window |
| Holds | None. HCI's sum-of-parts hold was cleared on 2026-11-28; HCI stays WATCH on price and Gate 4 |
| Newest candidates | STC, KRT, TIPT, SPG, O, HST, OSPN, MLI, SSD (expansion blitz 2026-11-28), JKHY, EIKN (Small-Cap Tier), KURA (ASH readout 2026-12-12, est.; implied move ±17.7%, an upper bound) |
| Next events | HALO UK patent trial 2026-11-30; PATH earnings 2026-12-03 (est.); KURA at ASH 2026-12-12 (est.); MU earnings 2026-12-16 (est.) |
| Open decisions | None ([handoff](framework-v2/logs/2026-11-27/handoff.md)) |

The latest daily report is [`framework-v2/watchlist/daily/2026-11-27.md`](framework-v2/watchlist/daily/2026-11-27.md). Each session starts from the latest handoff in [`framework-v2/logs/`](framework-v2/logs/).

## Where to start
The active system is **[`framework-v2/`](framework-v2/)**.

| What | Where |
|---|---|
| Rules | [`framework-v2/CLAUDE.md`](framework-v2/CLAUDE.md) |
| Targets, limits, allowed sectors | [`framework-v2/config/framework.yaml`](framework-v2/config/framework.yaml) |
| Folder map and every tool | [`framework-v2/README.md`](framework-v2/README.md) |
| The daily routine (steps 0–9) | [`framework-v2/watchlist/DAILY_ROUTINE.md`](framework-v2/watchlist/DAILY_ROUTINE.md) |
| Latest handoff: where things stand, next work | [`framework-v2/logs/2026-11-27/handoff.md`](framework-v2/logs/2026-11-27/handoff.md) |
| Valuation models | [`framework-v2/engine/`](framework-v2/engine/) |
| Upcoming events and prediction scorecard | [`framework-v2/events/`](framework-v2/events/) |
| Company reports (one folder per ticker) | [`framework-v2/coverage/`](framework-v2/coverage/) |
| Watchlist: rating, buy-below, trim-above | [`framework-v2/portfolio/watchlist.md`](framework-v2/portfolio/watchlist.md) |
| Screens and raw data pulls | [`framework-v2/screens/`](framework-v2/screens/) |
| **Lessons learned (read first)** | [`docs/lessons-learned.md`](docs/lessons-learned.md) |

```bash
cd framework-v2
python3 -m engine engine/examples/biotech-example.json   # value a company
python3 -m unittest discover tests                       # check the models and tools
python3 tools/daily_watch.py                             # re-price every valued name at the latest close
python3 tools/catalyst_radar.py                          # next 45 days of events, deadlines and expiries
python3 tools/check_coverage.py                          # every report and ledger matches the engine
```

## How a company is valued
| Type | Value comes from |
|---|---|
| Growth | Free cash flow after stock pay, priced at a year-3 multiple |
| Compounder, cyclical, special situation | As growth; cyclicals on 5-year normalized owner free cash flow, never peak margins; holding companies add a sum-of-parts file (`coverage/<T>/sotp.json`) |
| Financial (banks, insurers, brokers, lenders) | Tangible book value grown by kept earnings, priced at a year-3 price / book; buybacks at market price |
| Capital-light financial (asset managers, exchanges) | As growth: free cash flow after stock pay, plus dividends |
| Biotech | Each drug: peak sales × chance of approval (industry pass rates by trial stage), plus cash, minus spending |
| Real assets (REITs, infrastructure, regulated utilities) | AFFO per share grown and priced at a year-3 P/AFFO, plus dividends |

Each model gives the same answer: expected and compounded return per year, chance of loss, worst case, buy-below and trim-above prices, the buy window (the prices at which every price gate passes, often none) and a decision made by the engine, not by hand. After every run, `tools/base_rates.py` tests the model against the live 10-year yield and corporate base rates; its flags are questions for the report, never a gate.

**Limits:**
- At most 5% of the portfolio per company.
- At most 2% in any company whose value depends on a single trial or FDA decision, and at most 10% in all such companies together.
- At most 2% in a Small-Cap Tier company ($200M–$500M market value, or $1M–$5M traded a day).
- Never sized from the Kelly formula.

**Never:** gambling, predatory or payday lending (pawn and buy-now-pay-later lenders included), tobacco, controversial weapons, Berkshire Hathaway, Costco, Eli Lilly, or any company found by a regulator to have used deceptive practices in the last 3 years.

## Risk and market tools (read-only, no network)
| Tool | Shows |
|---|---|
| `tools/macro_regime.py` | Rates, inflation, labor, funding and energy against their history, 155-year forward analogs, and the live cross-asset and sector pulse from a 22-ETF daily tape (`macro/market_tape.csv`) |
| `tools/discrepancy.py` | The asymmetry matrix for valued names, and a 0–100 triage score for new candidates |
| `tools/portfolio_stress.py` | Overlap, shared risks, daily and downside betas, return correlations and clusters (2-year daily closes in `watchlist/bars_2y/`), and four historical crisis templates next to each Bad case |
| `tools/catalyst_radar.py` | The next 45 days of events and deadlines, ethics-exclusion expiries, buy-window velocity and research freshness |
| `tools/calibration_audit.py` | The weekly numbers: event hit rate, movers, research age, discovery yield, plus all of the above |

## Data sources (as of 2026-11-28)
Endpoint-level detail, checked on our plan: [`framework-v2/tools/connector_playbook.md`](framework-v2/tools/connector_playbook.md).

| Order | Source | Status | Used for |
|---|---|---|---|
| 1 | **MetricDuck** (claude.ai connector) | ✅ Working: 20 tools | SEC financial statements, filing text, earnings dates and call transcripts, screens, filing signals. Every figure links to its filing. |
| 1 | **Massive** | ✅ Working (about 5 calls a minute) | Prices, daily bars, grouped full-market bars, option contract lists and daily option closes (implied moves via `framework-v2/tools/implied_move.py`) |
| 1 | Massive Fed Economy endpoints (treasury yields, inflation, expectations, labor, funding) | ✅ On our plan (checked 2026-11-28) | The macro regime (`macro/snapshots.csv`) |
| 1 | Massive 8-K Disclosures (AI-tagged) and insider endpoints (Holdings, Activity, Form 4) | ✅ On our plan (checked 2026-11-28) | Daily 8-K sweep for thesis-breaking items; insider buying and ownership |
| — | Massive spot VIX (index bars), options Greeks / IV, open interest by underlying, unusual options trades | ❌ Not on our plan (NOT_ENTITLED, 2026-11-28); upgrade declined for now | — (write "not on plan", never a guess) |
| — | Massive options-chain snapshot, earnings calendar | ❌ Not on our plan (since 2026-11-24) | — |
| 2 | Web search and fetch | ✅ Working | Company releases, trial details (ClinicalTrials.gov), FDA dates, news. Cited with link and date. |
| — | Bigdata.com | ❌ Off: out of credits (last checked 2026-11-25) | — |
| — | FMP | ❌ Off: plan too low (last checked 2026-11-25) | — |
| — | Slack, BigQuery | ❌ Not connecting (2026-11-28: Slack needs sign-in; BigQuery fails to connect) | — |

**Legacy:** the 30-year foundation memos in [`memos/`](memos/) were retired on 2026-11-24 and are kept only as a record.

**Known gaps:**
- No source for analyst estimates is connected, so "beat or miss versus expectations" can't be measured yet.
- The macro archive in `data/history/` was retrieved 2026-10-13; the regime marks every stale input, and the VIX there is dated 2026-09-22.
- Direct access to ClinicalTrials.gov, FDA and SEC sites from the cloud environment is untested or blocked; `framework-v2/config/framework.yaml` lists the hosts to allow.
- Scenario chances and year-3 multiples are judgment calls and are labelled as such.

Run [`framework-v2/tools/connector_check.md`](framework-v2/tools/connector_check.md) at the start of any session that produces numbers.

## Skills and agents
- **Skill:** `valuation-3y` builds a full company report.
- **Agents:**
  - `market-scanner`: keeps the event calendar, checks prices against buy and trim levels, and screens facets A–H for new names.
  - `fundamentals-analyst`: scores each event against our prediction.
  - `risk-analyst`: checks limits, the worst cases and overlap between holdings.
  - `report-writer`: writes the weekly report, decisions first.
- **Supporting skills:** `deep-research`, `dataviz`, `pdf`, `loop`.

## Tests
CI ([`.github/workflows/tests.yml`](.github/workflows/tests.yml)) runs on Python 3.11 and 3.13: the root tests, the `framework-v2` tests, the coverage, daily and report checks, and every read-only tool above. Install `requirements.txt` first (`python3 -m pip install -r requirements.txt`).

## Older work (v1, kept for reference)
Everything outside `framework-v2/` (except `docs/`) is the earlier 10- and 30-year approach and the trading desk. None of it is maintained, and its prices date from mid-October 2026. This includes:
- `memos/` and `models/`: INTU, ADSK, NVDA, DECK, VEEV, LONN, DHR.
- `screens/`, `research_notes/` and `reports/`.
- The trading desk in `desk/`, `backtests/`, `research/` and `config/desk.yaml`.

The root `CLAUDE.md` sets the role, the universe and the exclusions, and points all new work to `framework-v2/`, which follows `framework-v2/CLAUDE.md`.
