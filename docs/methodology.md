# Methodology

> **2026-11-24: the repo uses 3-year projections only** (`framework-v2/`). The 10- and 30-year valuation rules below are kept for the legacy memos in `memos/`.

These rules apply to every memo and screen in this repo. Read [`lessons-learned.md`](lessons-learned.md) first: it records past mistakes and the rule that prevents each. The investor profile and exclusions are in [`CLAUDE.md`](../CLAUDE.md).

## 1. Data sources and how much to trust them
| Source | Used for | Trust |
|---|---|---|
| SEC filings via the MetricDuck connector | Financial statements, guidance, risk factors, debt and commitment notes | Primary; every figure links to its filing |
| Bigdata.com | News, sentiment, 13F fund flows, job postings, transcripts | Secondary; cited by source and date |
| Analyst targets, third-party DCFs, aggregator multiples | Cross-checks only | Unverified unless confirmed against a filing |
| Anthropic Economic Index | Observed AI usage by task | Context only; no trend series |

If a figure can't be verified, the memo says so.

## 2. True free cash flow
**True FCF = operating cash flow − capex − stock comp − one-off items** (for example a breakup fee, a deferred-tax swing, or acquisition interest not yet in the run rate). Stock comp is treated as a real cost. Valuations use enterprise value net of debt, cash, and liquid investments; illiquid stakes get no credit.

## 3. Valuation
1. **Reverse DCF:** solve for the 10-year true-FCF growth the current enterprise value implies, at 9%, 10% and 11% discount rates with 3% long-run growth after year 10.
2. **Scenario model:** bear, base and bull cases (plus a severe bear where disruption is plausible). Each case has a fading growth path, a share-count change and an exit multiple.
3. **Common exit multiples** when comparing companies: bear 12x, base 16.7x (1/(9% − 3%)), bull 22x true FCF. This stops one name looking better only because of a richer assumed multiple.
4. **Fair value:** the base-path DCF at 9% and 10%, plus a probability-weighted value across scenarios.
5. **Ranking:** by probability-weighted *geometric* 10-year return (which penalizes downside), then by bear-case loss.

## 4. Position sizing
- **Kelly** (multi-outcome, against a 4% risk-free rate) is reported, but because scenario probabilities are judgment, positions are capped at **¼-Kelly or 7% of the portfolio, whichever is lower**.
- **Ruin check:** the severe-bear loss at full position size must stay under about 5% of the portfolio.
- **Build in tranches,** each tied to a verifiable checkpoint (an earnings print or a tax season), not to the calendar.
- **Price discipline:** add while the expected return is ≥10%; hold between 6% and 10%; trim when it falls to 6% or less, or when a position exceeds 10% of the portfolio.

## 5. Exit triggers
Every memo lists three measurable triggers (growth, cash-flow quality, balance sheet or dilution). There is also an **ethics gate**: a new regulator finding of deceptive practice means an immediate exit.

## 6. Disclosure
Every memo ends with its estimates, proxies, limitations and anything not verified. Corrections to earlier work are stated in the memo, not quietly changed.
