# Documents — the project library

One home for the frameworks, strategies, research, and records of
Alec's self-running investment research project. Built Dec 19, 2026
under his commission: "create a documents folder and move the session
study frameworks, weaving multi-strategy APIs, build a strategy
library, and walk forward research, build champion selection, and
paper forward testing, build dashboard data and phone artifact, write
operating rules, journal and effort scorecard, schedule autonomous
runs, and end-to-end verification for this full prompt here."

Note on "move": framework originals stay where the running machinery
reads them (cron bodies point at those paths the night before a
desk); this folder holds the library copies and the manifest. Nothing
breaks, everything is findable in one place.

## Layout
- `frameworks/` — governing documents: Oct 22 mandate, weekly desk
  mandate + spec, autonomy charter, quant theory map, system
  hardening standard, system upgrade record, SYSTEM.md.
- `strategy_library/` — `strategy_library.py` (the woven API: every
  strategy plugs into the same picks interface), `registry.json`,
  `STRATEGIES.md`.
- `research/` — walk-forward results (`walkforward_latest.json`).
- `paper/` — paper forward-test ledger (`paper_ledger.json`).
  Hypothetical only; no real money, ever.
- `journal/` — `JOURNAL.md` (dated record of what the system did and
  learned) and `EFFORT_SCORECARD.md` (weekly effort/output accounting).
- `dashboard/` — `dashboard_data.json`, refreshed by Saturday
  machinery; feeds the phone artifact.
- `OPERATING_RULES.md` — the rules the autonomous runs obey.

## The weekly cycle
Saturday 8 p.m. CT machinery: flag preflight → canary → screen →
adopt → health ledger → walk-forward refresh → paper marking →
dashboard data → journal/scorecard append → backlog item.
Sunday 6 p.m. CT: one desk to Alec. That is his whole part.
