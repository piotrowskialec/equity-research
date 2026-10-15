# Research plan: bulletproof balance sheet screen
*Opened 2026-10-15. Owner: research desk. Status is tracked in the session task list.*

## Question
Which US-listed mid/small cap ($300M–$15B) has (1) a bulletproof balance sheet, (2) an economic moat, (3) a cheap valuation and (4) a long growth runway? Which is the single best risk-adjusted buy for an ethical, long-term, downside-aware investor?

**Standard:** "no mistakes". Every figure comes from SEC filings (MetricDuck XBRL and filing text) or is labelled. Every pass and fail is logged.

## Phase 1: Protocol (done)
| Gate | Test | Why |
|---|---|---|
| A, size | Market cap $300M–$15B at the latest close | User mandate |
| B, balance sheet | Cash + short-term investments ≥ debt + converts + finance/operating leases (checked in filing notes, not just XBRL); D/E ≤ 0.25; current ratio ≥ 1.5; FCF > 0 in ≥ 4 of 5 years; goodwill + intangibles < 50% of equity; no going concern, material weakness or auditor change (2 yrs); pensions, commitments, guarantees and litigation each < 10% of net cash or equity | "Bulletproof" has to survive a recession and a closed credit market |
| C, moat | ROIC ≥ 15% TTM and 5-yr median ≥ 12%; gross margin ≥ 35% (≥ 60% software, ≥ 30% industrials); named moat source | Returns above the cost of capital that persist are the measurable trace of a moat |
| D, cheap | EV / owner FCF (after SBC) ≤ 20 (yield ≥ 5%); P/E 0–25; vs own 5-yr median; normalized FCF for cyclicals | Net cash makes EV the right base; SBC is a real cost |
| E, runway | Revenue 3-yr CAGR ≥ 8% or TTM ≥ 10%, plus a named structural driver | The user wants long-term expansion |
| Exclusions | Pharma, conglomerates, low-margin retail, fossil fuels, weapons, gambling, tobacco, adult content; banks and insurers (net cash not meaningful) | CLAUDE.md and the ethical-investor preference |

**Score (0–100):** balance sheet 30, moat 25, valuation 25, runway 20.

## Phase 2: Sector screens (5 parallel researchers, MECE)
| # | Cluster | Notes file |
|---|---|---|
| 2a | Semis, semicap, components, hardware | `semis_hardware.md` |
| 2b | Software, internet, IT services, fintech platforms | `software_internet.md` |
| 2c | Non-pharma healthcare, consumer brands/services, communication | `healthcare_consumer_comm.md` |
| 2d | Industrials, materials, homebuilders (no REITs) | `industrials_materials.md` |
| 2e | Foreign private issuers (20-F/40-F) | `foreign_issuers.md` |

Each produces: a full pass/near-miss/fail log, forensic checks on its top 3–6, and a ranked, scored table.

## Phase 3: Independent controls (coordinator)
- **3a. Universe-wide red-flag sweep.** Screen filing signals across the whole universe for material weakness, going concern, restatement and covenant stress. Any finalist that appears is disqualified.
- **3b. Reconciliation of finalists.** Independently re-pull the top cross-sector finalists' balance sheets (cash, debt, leases, equity, shares, price) and reconcile them against the cluster notes. Any break of more than 2% or $10M is investigated and resolved, or the name is downgraded.

## Phase 4: Synthesis
- **4a.** Merge all clusters into one ranked list on the common score, and record the gate audit trail.
- **4b.** Run a 30-year projection on the #1 name (foundation-30y-projection skill: reverse DCF, 4 scenarios, fair value, tranche plan, exit triggers, ethics gate).
- **4c.** Write the report (`reports/Bulletproof balance sheet screen.md`) and the foundation memo for #1.

## Phase 5: Delivery
Commit and push to `claude/biology-stock-research`, send the files, and summarize. The summary covers the winner, the runners-up, what failed and why, and the residual data gaps.

## Known risks to the plan
- MetricDuck's sector codes are incomplete (semis sit in OTHER/IND), so screens use tags plus no-sector passes.
- FPIs: valuation is withheld by MetricDuck, so market cap is computed by hand.
- Free plan: compare_companies is capped at 3 peers.
- An XBRL "no debt" result is not proof, so the filing notes are checked.
