# equity-research

[![tests](https://github.com/piotrowskialec/equity-research/actions/workflows/tests.yml/badge.svg)](https://github.com/piotrowskialec/equity-research/actions/workflows/tests.yml)

Research for an ethical investor, not a gambler. Research and education only: nothing here places orders, connects to a broker or is investment advice.

## Objective
Find stocks in **every US equity facet** (growth, compounders, financials, biotech, cyclicals, real assets, special situations; widened 2026-11-28 from biotech, financial and growth) worth owning **before** their next earnings report, trial result or FDA decision, and value them **3 years out**.

- Buy only when the expected return is at least **15% a year** and the worst case is survivable.
- Being early means knowing the event date and what the price already assumes, then acting only on evidence. It does not mean guessing outcomes.
- Every prediction is logged before the event and scored after it, so the system's accuracy is measured, not assumed.

## Where to start
The active system is **[`framework-v2/`](framework-v2/)**.

| What | Where |
|---|---|
| Rules | [`framework-v2/CLAUDE.md`](framework-v2/CLAUDE.md) |
| Targets, limits, allowed sectors | [`framework-v2/config/framework.yaml`](framework-v2/config/framework.yaml) |
| Folder map and weekly routine | [`framework-v2/README.md`](framework-v2/README.md) |
| Valuation models | [`framework-v2/engine/`](framework-v2/engine/) |
| Upcoming events and prediction scorecard | [`framework-v2/events/`](framework-v2/events/) |
| Company reports (one folder per ticker) | [`framework-v2/coverage/`](framework-v2/coverage/) |
| Watchlist: rating, buy-below, trim-above | [`framework-v2/portfolio/watchlist.md`](framework-v2/portfolio/watchlist.md) |
| Screens | [`framework-v2/screens/`](framework-v2/screens/) |
| **Lessons learned (read first)** | [`docs/lessons-learned.md`](docs/lessons-learned.md) |

```bash
cd framework-v2
python3 -m engine engine/examples/biotech-example.json   # value a company
python3 -m unittest discover tests                       # check the models
```

## How a company is valued
| Type | Value comes from |
|---|---|
| Growth | Free cash flow after stock pay, priced at a year-3 multiple |
| Financial (banks, insurers, brokers, lenders) | Tangible book value grown by kept earnings, priced at a year-3 price / book; buybacks at market price |
| Capital-light financial (asset managers, exchanges) | As growth: free cash flow after stock pay, plus dividends |
| Biotech | Each drug: peak sales × chance of approval (industry pass rates by trial stage), plus cash, minus spending |

Each model gives the same answer: expected return per year, chance of loss, worst case, buy-below and trim-above prices.

**Limits:**
- At most 5% of the portfolio per company.
- At most 2% in any company whose value depends on a single trial or FDA decision, and at most 10% in all such companies together.

**Never:** gambling, predatory or payday lending, tobacco, controversial weapons, or any company found by a regulator to have used deceptive practices in the last 3 years.

## Data sources (as of 2026-11-28)
Endpoint-level detail, checked on our plan: [`framework-v2/tools/connector_playbook.md`](framework-v2/tools/connector_playbook.md).

| Order | Source | Status | Used for |
|---|---|---|---|
| 1 | **MetricDuck** (claude.ai connector) | ✅ Working: 20 tools (there is no `get_guidance_vs_actual`) | SEC financial statements, filing text, earnings dates and call transcripts, screens, filing signals. Every figure links to its filing. |
| 1 | **Massive** | ✅ Working (about 5 calls a minute) | Prices, price history, option contract lists and daily option closes (implied moves via `framework-v2/tools/implied_move.py`) |
| 1 | Massive 8-K Disclosures (AI-tagged) and insider endpoints (Holdings, Activity, Form 4) | ✅ On our plan (checked 2026-11-28) | Daily 8-K sweep for thesis-breaking items; insider buying and ownership |
| — | Massive options Greeks / IV, open interest by underlying, unusual options trades | ❌ Not on our plan (NOT_ENTITLED, 2026-11-28) | — (write "not on plan", never a guess) |
| — | Massive options-chain snapshot, earnings calendar | ❌ Not on our plan (since 2026-11-24) | — |
| 2 | Web search and fetch | ✅ Working | Company releases, trial details (ClinicalTrials.gov), FDA dates, news. Cited with link and date. |
| — | Bigdata.com | ❌ Off: out of credits (last checked 2026-11-25) | — |
| — | FMP | ❌ Off: plan too low (last checked 2026-11-25) | — |
| — | Slack, BigQuery | ❌ Not connecting (2026-11-28: Slack needs sign-in; BigQuery fails to connect) | — |

The repo's `.mcp.json`, which declared a second, unauthenticated `metricduck` HTTP server, was removed on 2026-11-28: it duplicated the claude.ai MetricDuck connector and only produced auth warnings.

**Legacy:** the 30-year foundation memos in [`memos/`](memos/) were retired on 2026-11-24 and are kept only as a record.

**Known gaps:**
- No source for analyst estimates is connected, so "beat or miss versus expectations" can't be measured yet.
- Direct access to ClinicalTrials.gov, FDA and SEC sites from the cloud environment is untested or blocked; `framework-v2/config/framework.yaml` lists the hosts to allow.
- Scenario chances and year-3 multiples are judgment calls and are labelled as such.

Run [`framework-v2/tools/connector_check.md`](framework-v2/tools/connector_check.md) at the start of any session that produces numbers.

## Skills and agents
- **Skill:** `valuation-3y` builds a full company report.
- **Agents:**
  - `market-scanner`: keeps the event calendar and checks prices against buy and trim levels.
  - `fundamentals-analyst`: scores each event against our prediction.
  - `risk-analyst`: checks limits, the worst cases and overlap between holdings.
  - `report-writer`: writes the weekly report, decisions first.
- **Supporting skills:** `deep-research`, `dataviz`, `pdf`, `loop`.

## Older work (v1, kept for reference)
Everything outside `framework-v2/` is the earlier 10- and 30-year approach and the trading desk. None of it is maintained, and its prices date from mid-October 2026. This includes:
- `memos/` and `models/`: INTU, ADSK, NVDA, DECK, VEEV, LONN, DHR.
- `screens/`, `research_notes/` and `reports/`.
- The trading desk in `desk/`, `backtests/`, `research/` and `config/desk.yaml`.

The root `CLAUDE.md` describes v1. Work in `framework-v2/` follows `framework-v2/CLAUDE.md`.
