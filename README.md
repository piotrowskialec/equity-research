# equity-research

Long-horizon, valuation-first equity research for a compounding portfolio. Companies are underwritten on audited SEC data, ranked by expected 10-year return relative to downside risk, and screened for ethics. The operating rules for Claude are in [`CLAUDE.md`](CLAUDE.md).

## Current conclusions (2026-10-12)
| Ticker | Rating | Price | Fair value (10% / 9%) | Memo |
|---|---|---|---|---|
| **INTU** | **Foundation Buy** (with conditions) | $302.75 | $427 / $503 | [INTU memo](memos/INTU-foundation-memo-2026-10-12.md) |
| ADSK | Foundation Watch (INTU fallback), accumulate at ≤ $166 | $235.35 | $197 / $234 (probability-weighted) | [ADSK memo](memos/ADSK-foundation-memo-2026-10-12.md) |
| NVDA | Foundation Watch, accumulate at ≤ $162 | $229.28 | — | [NVDA memo](memos/NVDA-foundation-memo-2026-10-12.md) |
| GRBK | Small-cap pick (2026-10-13): starter ≤ $62, add ≤ $55, full ≤ $49 | $61.83 | $59.51 strict / $94.24 persistent | [small-cap screen](screens/small-cap-2026-10-13/README.md) |

Full levels and checkpoints are in [`portfolio/watchlist.md`](portfolio/watchlist.md). The live dashboard is the "Portfolio valuation screen" artifact pinned in the claude.ai sidebar.

## Repository layout
```
CLAUDE.md                      Analyst role, coverage universe, exclusions, operating rules
.mcp.json                      MetricDuck MCP server config
docs/methodology.md            True FCF, valuation, ranking, sizing and exit-trigger rules
memos/                         Underwriting memos and their 30-year projection CSVs
models/                        Python models that regenerate every number in the memos
screens/<date>/                Batch screens: inputs, scoring script, ranking, telemetry
portfolio/watchlist.md         Ratings, add/hold/trim levels, next checkpoints
portfolio/position-plans.md    Tranche checklists and exit triggers for live positions
templates/                     Memo template
.github/ISSUE_TEMPLATE/        Research-request issue template
```

## Workflow
1. **Screen:** `screens/<date>/` holds the inputs, script and ranking, with telemetry checks on the finalists.
2. **Underwrite:** copy `templates/foundation-memo-template.md` and put the model in `models/`.
3. **Plan:** add the levels to `portfolio/watchlist.md` and the tranches to `portfolio/position-plans.md`.
4. **Refresh:** after each checkpoint (earnings, tax season), re-run the model, update the memo date and levels, and tick the tranche boxes.

## Data and limits
- **Sources:** SEC filings (MetricDuck), Bigdata.com news and fund flows, and the Anthropic Economic Index. See [`docs/methodology.md`](docs/methodology.md) for how much each is trusted.
- **Assumptions:** scenario probabilities, growth paths and exit multiples are judgment calls and are labelled as such in every memo.
- **Not investment advice:** this is research to support your own decisions.
