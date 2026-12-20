# Integration — equity-research repo × Muse research system

Dec 19, 2026. Two systems, built in parallel, now mapped to each
other so they compound instead of duplicating.

## The two systems
**This repo (framework-v2, v3 goal Dec 2, 2026):** find undervalued
US companies and measure fair value against market price. 3-year
models, one fair-value method, Monte Carlo FMV distribution, margin
of safety and downside on a ranked board. Deliverable: fair-value
cards + board. Lessons digest in `docs/lessons-learned.md`.

**Muse system (`muse-system/` in this branch):** a self-running
weekly catalyst desk plus evidence machinery. Saturday machinery
screens 2,002 tickers, verifies itself (flag preflight, canary,
health ledger), walk-forwards strategies, marks paper portfolios;
Sunday delivers one catalyst desk. Deliverable: dated catalysts
that decide future profit, with a catalyst outcome ledger scoring
its own calls. Grades (10-year owner-FCF model) stay background.

## Where they already agree
- Owner FCF after stock pay is the cash truth; headline FCF yield
  is never ranked on directly.
- Finance leases are debt (repo rule 16a; Muse lease-loaded grade
  moved MSFT 64 → 61 on exactly this).
- No figure from memory; every number traces to a filing, a model
  run, or a dated record; superseded predictions are marked, never
  overwritten.
- The engine decides; ratings are never set by hand; methodology
  changes carry evidence.
- Ethics exclusions are holds/questions for the owner, never the
  analyst's silent call. (Exclusion lists differ — see below.)
- Failures must be loud: repo CI checks (check_report,
  check_coverage) and Muse preflights (flags, delivery, canary)
  are the same instinct in two codebases.

## Where they diverge (owner decisions, not silent merges)
1. **Hurdle rate:** repo cost of equity ~5.06% (Dec 2) vs Muse
   mandate 9% hurdle over 30+ years. Different questions (fair
   value today vs long-horizon compounding bar); both can stand,
   but a name passing one and failing the other needs a stated
   reason, not an average.
2. **Horizon/method:** 3-year FMV Monte Carlo vs 10-year owner-FCF
   grade. Complementary lenses; the strategy library can register
   the board's verdicts as a shadow strategy and let walk-forward
   + paper evidence arbitrate.
3. **Exclusions:** repo excludes specific large names plus
   gambling/predatory/tobacco/weapons/deceptive-practice; Muse
   mandate carries its own ethics/faith exclusions (kept generic,
   never published). Union applies to any joint output until the
   owner harmonizes the lists.
4. **Data vendors:** repo uses MetricDuck/Massive; Muse demoted
   MetricDuck to cross-check (EDGAR ground truth) after
   discrepancies. Vendor figures are leads in both systems now;
   filings decide.
5. **Cadence:** repo is session-driven; Muse system is scheduled
   and autonomous within guardrails (research only, no trades, no
   money, hard rule: no desk on a failed screen).

## What was integrated in this branch
- `muse-system/` — documents library manifest, operating rules,
  strategy library (code + registry doc), journal, effort
  scorecard. Curated for a public repo: no positions, no account
  details, no mandate-exclusion names, no raw memory bank.
- The full memory bank stays local/private by design. If a private
  repo is created, it can hold the complete record; this public
  repo holds the system, not the person.

## Next integration steps (evidence-gated)
1. Register framework-v2 board verdicts as a shadow strategy in
   the strategy library; walk-forward + paper-mark alongside the
   screen strategies. Champion gates apply to it equally.
2. Feed Muse catalyst ledger outcomes into repo lessons digest
   format; feed repo valuation lessons into Muse backlog.
3. Harmonize exclusion lists and hurdle framing on owner decision.
4. Weekly: Saturday machinery refreshes dashboard data; repo CI
   keeps cards honest; Sunday desk cites board MoS where a name
   overlaps, labelled by source and date.
