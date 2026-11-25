# Watchlist (3-year framework)

One row per company. Levels come from each report and go stale after 30 days. Growth-model rows (RELY, MIAX, SEIC, TROW) corrected 2026-11-25 after the engine fix in `docs/lessons-learned.md`.

| Ticker | Rating | Price (date) | Buy below | Trim above | Expected / compounded per yr | Worst case | Next event | Report |
|---|---|---|---|---|---|---|---|---|
| RELY | WATCH | $21.46 (2026-11-24) | $21.44 (at the level) | $28.17 | 15.0% / 9.9% | −45% | Q4 FY26, ~2027-02-17 (est.) | [report](../coverage/RELY/report-2026-11-24.md) |
| AII | WATCH | $29.79 (2026-11-24) | $27.49 (+8% away) | $36.12 | 12.0% / 7.9% | -41% | Q4 FY26, 2027-02-24 (est.) | [report](../coverage/AII/report-2026-11-24.md) |
| HCI | WATCH | $189.69 (2026-11-24) | $163.03 (+16% away) | $214.19 | 9.3% / 6.3% | -35% | Q4 FY26, 2027-02-24 (est.) | [report](../coverage/HCI/report-2026-11-24.md) |
| SEIC | WATCH | $102.8 (2026-11-24) | $88.97 (+16% away) | $116.89 | 9.6% / 7.6% | −28% | Q4 FY26, 2027-01-27 (est.) | [report](../coverage/SEIC/report-2026-11-24.md) |
| MIAX | WATCH | $37.75 (2026-11-24) | $36.28 (+4% away) | $47.67 | 13.5% / 10.3% | −34% | Q4 FY26, 2027-02-24 (est.) | [report](../coverage/MIAX/report-2026-11-24.md) |
| TROW | WATCH | $103.09 (2026-11-24) | $78.05 (+32% away) | $102.55 | 4.8% / 3.2% | −36% | Q4 FY26, 2027-02-03 (est.) | [report](../coverage/TROW/report-2026-11-24.md) |
| SLDE | WATCH | $25.09 (2026-11-24) | $18.95 (+32% away) | $24.89 | 4.7% / 1.4% | -46% | Q4 FY26, 2027-02-23 (est.) | [report](../coverage/SLDE/report-2026-11-24.md) |
| MSFT | WATCH | $496.13 (2026-11-24) | $232.19 (+114% away) | $305.05 | −10.7% / −13.1% | −60% | Q2 FY27, ~2027-01-27 (est.) | [report](../coverage/MSFT/report-2026-11-25.md) |

Not valued: XZO (fails the $5M daily-trading floor: $4.3M 20-day average), ETOR and SII (foreign filers; latest full data 2025-12-31, older than the 30-day rule), MKTX (pending $167 cash takeover by ICE).

## Candidates from the 2026-11-25 screen (not rated yet)
Found by the screen; the engine rates them only after a full `valuation-3y` report. Details and sources: [`screens/2026-11-25-candidates/README.md`](../screens/2026-11-25-candidates/README.md).

| Sector | Ticker | Why it's here | Next event (basis in `event_dates.csv`) |
|---|---|---|---|
| Growth | EVER | FCF after stock pay 12.5% of EV, revenue +24%, no debt | Q4 results ~2027-02-22 (est.) |
| Growth | QNST | FCF after stock pay 9.6% of EV, revenue +29% | FQ2 results ~2027-02-04 (est.) |
| Growth | HALO | FCF after stock pay 6.3% of EV, revenue +45%; fell 27% in 20 days | Q4 results ~2027-02-16 (est.) |
| Financial | ACGL | ROE at its 6-year average (18%); 11.8% normalized earnings yield | Q4 results ~2027-02-08 (est.) |
| Financial | AX | ROE 15.8–21.4% for 6 years; 11.7% normalized earnings yield | FQ2 results ~2027-01-28 (est.) |
| Financial | ZION | P/B 1.18; 10.8% normalized earnings yield | Q4 results ~2027-01-19 (est.) |
| Biotech | JANX | Trades below cash ($645M value vs $946M cash) | JANX007 data, 1H 2027 (guidance) |
| Biotech | WVE | Value near cash; obesity readout | WVE-007 Phase 2a data, 2027 (guidance) |
| Biotech → growth | KURA | Approved drug; value near cash | **ASH 2026, early December** (guidance) |

