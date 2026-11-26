# MIAX: sources (as of 2026-11-24)

| Figure | Value | Source |
|---|---|---|
| Operating cash flow TTM | $253.70M | MetricDuck |
| Capex TTM | $33.55M | MetricDuck |
| Stock pay TTM | $33.06M | MetricDuck stock_comp |
| Interest on $699M cash, after tax | ~$22M (est.) | computed |
| FCF after stock pay | ~$165M | computed |
| Revenue TTM | $1.50bn (gross, includes rebates) | MetricDuck |
| Shares | 99,945,378 | 10-Q |
| Net cash | $697.3M | MetricDuck |
| Price | $37.75 | Massive close 2026-11-24 |
| 20-day average trading | $43.6M | Massive daily bars |
| Worst 2-year drawdown | -48.0% | Massive daily bars |
| Next report | ~2027-02-24 (est.) | 8-K last year 2026-02-25 |
| Filing | [latest 10-Q](https://www.sec.gov/Archives/edgar/data/1438472/000162828026068667/miax-20260930.htm) | SEC |

## 5-year drawdown and changes after the first run (2026-11-26)
Worst 2-year fall -48.01% since 2025-08-14 (listed 2025-08-14): key closes in `prices.csv` (MetricDuck/IEX before 2024-11-26, Massive after); `python3 tools/drawdown.py coverage/MIAX/prices.csv` reproduces it.

| Date | Field | Old -> new | Why | Effect |
|---|---|---|---|---|
| 2026-11-26 | worst_drawdown_2y, drawdown_since | measured on 2 years of Massive closes -> -0.4801 since 2025-08-14 | 5-year history now required by gate 4 | — |
| 2026-11-26 | Bad growth_y1, growth_y3, margin_y3, multiple_y3, share_change | growth_y1 0.0, growth_y3 0.0, margin_y3 0.09, multiple_y3 10, share_change 0.02 -> growth_y1 -0.15, growth_y3 0.0, margin_y3 0.07, multiple_y3 8, share_change 0.02 | The real worst fall since listing (2025-08-14) is -48.0% (2026-05-14 -> 2026-10-13); the old Bad case (-34%) was milder, as the 2026-11-25 handoff noted. New Bad case: options volumes fall 15% and fee competition cuts FCF after stock pay to 7% of revenue; 8x; share issuance 2% a year | Bad price $25.07 -> $16.90; expected 13.5% -> 12.4%/yr; compounded 10.3% -> 7.4%/yr; buy below $36.28 -> $35.21; rating WATCH -> WATCH (a change away from BUY) |

## Ethics searches (2026-11-26, all required searches)
| Where (search words, date 2026-11-26) | Finding | Date | Deceptive practice? | Counts until |
|---|---|---|---|---|
| 10-Q Q3 2026 legal note (Note 15) | Nasdaq's patent and trade-secret suit (filed 2017) settled: dismissed with prejudice 2026-07-20; MIAX paid $30.0M. Regulators named: SEC, CFTC, NFA, Bermuda Monetary Authority, GFSC (routine reviews) | 2026-07-20 | No: a private suit between companies, not a regulator finding | — |
| SEC (`"Miami International Holdings" OR "MIAX" site:sec.gov "administrative proceeding" OR order OR litigation`) | No enforcement action. SEC dockets show exchange rule and fee proceedings, and MIAX as a party to exchange-wide filings | — | — | — |
| CFTC and NFA (named in the note; `CFTC order "MIAXdx" OR "LedgerX" OR "Dorman Trading" ...`) | No order. MIAXdx answered the CFTC's information requests about the period before MIAX bought it, when FTX owned it (S-1). A 2024 CFTC staff no-action letter on recordkeeping | 2024 | No: requests and a no-action letter, not findings | — |
| FTC (`... site:ftc.gov cases`) | None | — | — | — |
| CFPB (`... site:consumerfinance.gov enforcement`) | None (not a CFPB-regulated business) | — | — | — |
| State attorneys general (`... "attorney general" settlement deceptive`) | None | — | — | — |
| Bermuda Monetary Authority (`"Bermuda Stock Exchange" OR "MIAX" Bermuda Monetary Authority ... enforcement OR fine OR sanction`) and Guernsey GFSC (`"The International Stock Exchange" OR TISE Guernsey Financial Services Commission sanction ...`) | None for BSX, MIAX or TISE. GFSC fined the Channel Islands Stock Exchange £190,000 in 2014 (whether TISE is its successor not confirmed; expired either way) | 2014 | No | — |

Links: [10-Q Q3 2026](https://www.sec.gov/Archives/edgar/data/1438472/000162828026068667/miax-20260930.htm); [S-1 (MIAXdx CFTC requests)](https://www.sec.gov/Archives/edgar/data/1438472/000162828025035343/miamiinternationalholdings.htm); [CFTC no-action release 8960-24](https://www.cftc.gov/PressRoom/PressReleases/8960-24); [SEC AP 3-16526](https://www.sec.gov/enforcement-litigation/administrative-proceedings/3-16526).
