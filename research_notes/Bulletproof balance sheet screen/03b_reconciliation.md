# Phase 3b: Independent reconciliation of finalists (2026-10-16)

Each finalist was re-pulled by the coordinator from MetricDuck (SEC XBRL), independently of the cluster researchers. **Break threshold:** more than 2% or more than $10M; any break is resolved or the name is downgraded.

## Balance-sheet tie-out
| Ticker | Item | Cluster note | Coordinator re-pull | Break? | Resolution |
|---|---|---|---|---|---|
| DECK | Price / mkt cap | $82.82 / $11.32B (10-14) | **$86.58 / $11.84B (10-15 close)** | Price moved +4.5% on 10-15 | Repriced to 10-15; P/E 12.2, EV/owner FCF ~10.0 |
| DECK | Cash | $1,602.6M | $1,602.6M ([10-Q Q1 FY27](https://www.sec.gov/Archives/edgar/data/910521/000091052126000022/0000910521-26-000022-index.htm)) | No | — |
| DECK | Operating leases | $472.3M | $73.4M current + $399.0M non-current = **$472.3M** | No | — |
| DECK | Funded debt | None | No borrowing concept tagged; interest expense $2.5M FY26 (fees on an undrawn facility) | No | Accepted as debt-free. Revolver availability not re-read |
| DECK | Inventory (accrual flag) | −4.9% YoY | $807.6M (6/30/26) vs $849.4M (6/30/25) = **−4.9%** | No | Signal `earnings_accrual_concerning` reflects the normal Q1 seasonal build; Q1 inventory build was −$320.6M vs −$354.1M a year earlier |
| DECK | FCF history | 5/5 positive | FY22 $121M, FY23 $456M, FY24 $944M, FY25 $958M, FY26 $1,097M | No | — |
| GNTX | Net cash | $231.6M after leases | Cash + ST investments $242.8M; debt $3.7M; **plus ~$103M of long-term bond investments not counted** | No (conservative) | Kept $231.6M |
| GNTX | Signals | — | `debt_maturity_near` ($3.7M loan), `tone_cautious`, opex/capex guide lowered, accrual flag | Immaterial | Recorded as risk notes |
| MLI | Shares / mkt cap | 221M post-split, $13.4B (est.) | 221.18M; YoY share change +99.8% confirms the post-split count; 221.18 × $60.60 = **$13.40B** | No | Estimate confirmed |
| MLI | Net cash | $1,395M | Cash + ST $1.42B; debt $5.2M | No | — |
| PRDO | Net cash after leases | $629M | $734.0M − op leases $47.7M − **finance leases $8.9M (missed by cluster)** − failed sale-leaseback $57.2M = **$620.2M** | $8.9M (1.4%) | Corrected to $620.2M; EV/owner FCF 7.3 at 10-15 price |
| ITRN | Mkt cap | $1,178M (10-14, $50.18) | $49.96 × 23.48M = **$1,173M** (10-15) | 0.4% | Repriced |
| ITRN | Q2-26 revenue growth | +21% | **+23.8%** (MetricDuck 6-K summary) | Data difference | Uses +23.8%; still a single quarter |

## Per-ticker red-flag signals (365 days; `screen_filing_signals` with ticker)
| Ticker | Flags | Assessment |
|---|---|---|
| DECK | earnings_accrual_concerning (Q1 FY27 8-K) | Seasonal inventory build, verified above |
| GNTX | debt_maturity_near ($3.7M), tone_cautious, guidance lowered (opex/capex), accrual | Immaterial to solvency; growth caution confirmed |
| MLI | tone_cautious (10-K FY25) | Low |
| PRDO | tone_cautious (10-Q Q1) | Plus known qui tam suits (from cluster notes) |
| ITRN | None | — |

## Auditor-change check
- XBRL `dei:AuditorName` is not indexed by MetricDuck, so I ran a full-text search for "certifying accountant" (the Item 4.01 heading) on 8-Ks from 2024-10-01 to now.
  - **DECK, GNTX, MLI, PRDO:** no matches, so there was **no auditor change**.
  - **ITRN:** both 20-Fs match. Item 16F ("Change in Registrant's Certifying Accountant") is a standard section heading in every 20-F, so the match is not evidence of a change. The cluster researcher read the 20-F and reports the same auditor (Fahn Kanne Grant Thornton Israel) with an effective internal-control opinion. That is accepted but not independently re-read.

## Residual gaps (carried into the report)
- **Material weakness / Item 9A:** taken from the cluster researchers' reads. GNTX and MLI: EY effective opinion. DECK: none found. PRDO: none found. Not re-read by the coordinator.
- **Valuation basis:** ITRN EV/FCF is before SBC and leases. The MLI market cap rests on an inferred post-split share count, which is now confirmed.
- **Gross margin:** PRDO's gross margin is an estimate (no cost-of-revenue tag).
