# Value screen, 2026-12-02

MetricDuck `screen_companies` (latest filings; FCF yield re-priced at the 2026-12-01 close). Filters: P/E 0.1-15, TTM FCF > 0, operating margin > 8%, debt/equity < 0.5 (balance sheet), FCF yield > 8%, market value > $1B, ROIC > 12%. 31 names matched; already-valued names (GNTX, RELY) dropped.

## Removed before ranking
| Reason | Names |
|---|---|
| Excluded industry (gambling, tobacco) | LVS, MO |
| Regulator finding of deceptive practice in the last 3 years (FTC) | HRB (FTC order on "free" filing ads), MTCH (FTC settlement 2025) — exclusion list, not re-checked today |
| Negative book equity (debt/equity not meaningful: fails "clean balance sheet") | HLF, PBI, BBWI, GDDY, IT, ETSY, GTX, MAS |
| Commodity price-takers (oil, gas, refining, shipping, gold): low P/E on cycle prices, not a business discount | PR, PARR, DINO, LPG, INSW, MGY, EOG, RRC, NEM |
| Needs an ethics check first | PXED (for-profit education), NUTX (physician-owned ER billing) |

## Ranked shortlist (judgment: apparent discount first, then balance sheet)
| Rank | Ticker | P/E | EV/FCF (pre stock pay) | Balance sheet | Note |
|---|---|---|---|---|---|
| 1 | LULU | 7.8x | 7.1x | $1.39B cash, no debt | Revenue flat, margin down from 23.7% to 17.8% operating; 5-year median P/E 31x |
| 2 | YELP | 8.8x | 4.4x | No debt besides $75M; $119.8M cash | Stock pay $108M TTM eats 41% of FCF; revenue flat |
| 3 | CTSH | 10.9x | 11.9x | Net cash about 0 | IT services; AI pricing risk |
| 4 | GAP | 5.9x | — | D/E 0.35 | Apparel cyclical |
| 5 | CRUS | 14.5x | — | Net cash | Apple concentration |
| 6 | DFIN | 11.9x | — | D/E 0.31 | Capital-markets cycle |

Valued now: LULU, YELP, CTSH (`coverage/<T>/`). GAP, CRUS, DFIN added to `watchlist/master.csv` as candidates.
