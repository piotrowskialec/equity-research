# Desk controls test: 2026-10-13

Research-integrity controls tested in the style of a SOX 404 workpaper (`python3 -m desk.controls 2026-10-13`). These are not controls over financial reporting and this is not audit advice.

| Control | Description | Type | Frequency | Risk | Assertion | Sample | Exceptions | Conclusion |
|---|---|---|---|---|---|---|---|---|
| DC-01 | Ethics gate and exclusions: no excluded ticker or ethics-failed idea reaches an active plan | Automated | Per cycle | High | Occurrence | 2 | 0 | **Effective** |
| DC-02 | Risk limits: each active plan within risk per idea, notional cap and reward/risk; book within heat and position limits | Automated | Per cycle | High | Valuation | 2 | 0 | **Effective** |
| DC-03 | No look-ahead: engine and every indicator pass the causality tests | Automated | Per change | High | Accuracy | 1 | 0 | **Effective** |
| DC-04 | Experiment ledger complete: every decision has its configurations, with commit and data checksum | Automated | Per run | Medium | Completeness | 12 | 0 | **Effective** |
| DC-05 | Provenance: every candidate evidence item cites a source; history files match the manifest | IT-dependent manual | Per cycle | Medium | Existence | 10 | 0 | **Effective** |
| DC-06 | Paper books balance: debits equal credits; assets equal capital plus net income | Automated | Per update | Medium | Accuracy | 1 | 0 | **Effective** |
| DC-07 | Reconciliation: paper book agrees with the journal and the trade plans, with no unexplained items | IT-dependent manual | Per cycle | Medium | Completeness | 2 | 0 | **Effective** |
| DC-08 | Research-only boundary: no broker, order-routing or live-trading code in the repository | Automated | Per change | High | Occurrence | 2 | 0 | **Effective** |

Sampling: DC-05 draws a seeded random sample of 10 evidence items (seed 13, reproducible); the other controls test the full population because it is small.

## Exceptions
- None.

Deficiency scale: Effective; Deficiency; Significant deficiency (one exception on a high-risk control); Material weakness (more than one exception on a high-risk control).
