---
name: foundation-30y-projection
description: LEGACY (retired 2026-11-24). Builds a 30-year foundation memo. Do not use for new work; the repo moved to 3-year projections. For "what is X worth", fair value, scenarios, a deep dive or a first pick, use the valuation-3y skill in framework-v2 instead. Use this only when the user explicitly asks to re-run or read an old 30-year memo.
---

# Foundation memo with 30-year projection (LEGACY)

> Retired 2026-11-24: the repo uses 3-year projections only. New work goes through `framework-v2/.claude/skills/valuation-3y`. See `docs/lessons-learned.md`.

This skill turns one ticker into three files, the same way the VEEV, DHR and LONN memos were built:
- `memos/<TICKER>-foundation-memo-<date>.md`
- `memos/<ticker>-30y-projection.csv`
- a reproducible model config

The value lies in using **one consistent method**, so memos can be compared with each other. Don't improvise a different valuation approach per company. Put company-specific judgment into the inputs and the narrative.

Read `references/method.md` before computing anything. It records real mistakes from earlier memos (a wrong price source, SBC ignored, cash double-counted) and how to avoid them.

## Workflow

### 1. Gather data (primary sources first)
- **US filers:** load the MetricDuck tools via ToolSearch.
  - `get_company_overview(depth="full")` gives price, EV, the 5-year multiple distribution and segments.
  - `get_financials` (annual, 5–10 yrs; income + cashflow, then quarterly cashflow + balance for TTM) gives OCF, capex, SBC, debt and shares.
  - `get_stock_price` gives the dated close.
- **Non-SEC filers** (e.g. Swiss/EU), or anything MetricDuck lacks: use research subagents (deep-research skill) saving to `research_notes/<Company> 30 year projection/`. Typical split is three tracks: financials, strategy/guidance/risks, and market data/valuation.
- **Always also fetch:**
  - current guidance and any public long-range target (used to calibrate the base case);
  - pending M&A or disposals;
  - the buyback authorization;
  - the next results date;
  - the main competitive threat;
  - governance and ethics facts.
- **Record sources and dates.** Write down every figure's source and date as you go. The memo must link each SEC filing or release.

### 2. Compute owner FCF and the balance-sheet bridge
Follow `references/method.md` §2–3. Write the arithmetic out in the memo, line by line, so a reader can recompute it. Cross-check the year-0 owner-FCF margin against the last reported full year.

### 3. Run the model
Write `models/configs/<ticker>.json` per `references/config-schema.md`, then run:

```bash
python3 .claude/skills/foundation-30y-projection/scripts/projection.py models/configs/<ticker>.json memos/<ticker>-30y-projection.csv
```

The script prints:
- EV and owner-FCF yield;
- the reverse-DCF table;
- the scenario table (10- and 30-yr prices and returns);
- the probability-weighted path;
- fair values;
- Kelly;
- the base-case exit-multiple sensitivity.

Then sanity-check:
- **Base case vs targets:** does it hit, but not wildly beat, the company's own public target?
- **Bull case realism:** is 30-yr bull revenue more than ~20x today? If so, flag it.
- **Sensitivity:** does the verdict flip within a plausible exit-multiple range? Say so either way.

If a company needs a variant the engine lacks (e.g. a variance bridge), write a small company-specific `models/<ticker>_model.py` in the repo's style (inputs at the top, standard library only) instead of bending the engine.

### 4. Write the memo
Use `templates/foundation-memo-template.md` and the latest memos (`memos/*-foundation-memo-*.md`) as the style reference. Required elements:
- **Header:** pricing date, price source and alternatives, data cutoff, the model run command, a one-line verdict (BUY / WATCH / PASS per method.md §6), and fair value at the hurdles.
- **§1 Comparison table:** compare against every other foundation memo in `memos/` on the same columns (price, fair value, base return, expected return, severe-bear return, implied growth vs delivered growth). This cross-company view is the main reason the method exists.
- **§2 Financials:** a multi-year table with growth, margins, OCF, capex, SBC, the owner-FCF row and diluted shares. For half-year or quarterly comparisons, add change columns (Δ, Δ%, margin bp), flag material variances (±10% or a large absolute amount; ±200bp margins), and give a short variance bridge with driver narratives (driver, outlook, action).
- **§3 Valuation:** the EV table, the reverse-DCF table, a scenario-definition table with a "what it means" column, a results table (10- and 30-yr), the probability-weighted YoY path (years 1, 2, 3, 5, 10, 15, 20, 25, 30; the full path is in the CSV), the exit-multiple sensitivity, fair value and sizing. Include currency notes for non-USD names.
- **§4 Catalysts:** dated, with "what to watch".
- **§5 Tranche plan; §6 Exit triggers including the ethics gate; §7 Ethics and governance; §8 Estimates, proxies and limitations.** List every estimated input explicitly.
- **End line:** "Research and analysis, not personalized financial advice."

Label figures as primary (filing) / single-source / estimate. Never fill a gap with a remembered number. If something was not found, say so.

### 5. Wrap up
- Add the model and config to `models/README.md`.
- If the new memo changes an earlier conclusion, add a dated correction note to the earlier memo or report, as the VEEV memo did for the biology report.
- Commit and push to the working branch.
- Send the memo and CSV to the user.
- Summarise for the user: the verdict, fair value vs price, the scenario table, the tranche levels, how this company ranks against the other memos, and the top data caveats.
