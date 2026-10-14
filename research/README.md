# Research

One folder per cycle date (`<date>/`, UTC):

| File | Written by |
|---|---|
| `scanner.md` | Market Scanner: snapshot, unusual activity, news, calendar, watchlist |
| `fundamentals.md` | Fundamentals Analyst: coverage grid, deep dives, rates hurdle, memo reconciliation |
| `candidates/<agent>.json` | Each proposing agent's candidate ideas (schema in `docs/trading-desk.md`) |
| `candidates.md`, `candidates.json` | Merged and pre-screened list (`python3 -m desk.consolidate <date>`) |
| `risk_review.md`, `approved.json` | Risk Analyst: sizing, clusters, stress tests, decisions |
| `trade_plans.md`, `trade_plans.json` | Trade Planner: entry, stop, targets, scenarios, monitoring levels |
| `controls.md` | Desk controls workpaper (`python3 -m desk.controls <date>`) |

Other folders: `notes/<date>-<topic>/` holds deep-research notes, and `paper/book.csv` is the paper-trading book.

Research and education only. Nothing here is an order or investment advice.
