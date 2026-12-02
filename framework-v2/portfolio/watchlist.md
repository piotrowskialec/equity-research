# Watchlist (3-year framework)

> **Daily view:** `watchlist/daily/<date>.md` (from `tools/daily_watch.py`) re-prices every name each day; `watchlist/master.csv` lists every name ever researched. This page keeps the levels as of each report and is checked against the engine by `tools/check_coverage.py`.

One row per company. Levels come from each report and go stale after 30 days. Growth-model rows (RELY, MIAX, SEIC, TROW) corrected 2026-11-25 after the engine fix in `docs/lessons-learned.md`.

| Ticker | Rating | Price (date) | Buy below | Trim above | Expected / compounded per yr | Worst case | Next event | Report |
|---|---|---|---|---|---|---|---|---|
| RELY | WATCH | $21.46 (2026-11-24) | $20.57 (+4% away) | $27.03 | 13.4% / 4.1% | −76% | Q4 FY26, ~2027-02-17 (est.) | [report](../coverage/RELY/report-2026-11-26b.md) |
| AII | WATCH | $29.79 (2026-11-24) | $27.49 (+8% away) | $36.12 | 12.0% / 7.9% | −41% | Q4 FY26, 2027-02-24 (est.) | [report](../coverage/AII/report-2026-11-26b.md) |
| HCI | WATCH | $189.69 (2026-11-24) | $149.76 (+27% away) | $196.75 | 6.3% / -2.8% | −78% | Q4 FY26, 2027-02-24 (est.) | [report](../coverage/HCI/report-2026-11-28.md) |
| GNTX | WATCH | $19.87 (2026-11-27) | $20.76 (-4% away) | $27.27 | 16.7% / 12.6% | −33% | Q4 FY26, 2027-01-29 (est.) | [report](../coverage/GNTX/report-2026-11-28.md) |
| SEIC | WATCH | $102.80 (2026-11-24) | $88.97 (+16% away) | $116.89 | 9.6% / 7.6% | −28% | Q4 FY26, 2027-01-27 (est.) | [report](../coverage/SEIC/report-2026-11-26b.md) |
| MIAX | WATCH | $37.75 (2026-11-24) | $35.21 (+7% away) | $46.26 | 12.4% / 7.4% | −55% | Q4 FY26, 2027-02-24 (est.) | [report](../coverage/MIAX/report-2026-11-26c.md) |
| TROW | WATCH | $103.09 (2026-11-24) | $74.61 (+38% away) | $98.03 | 3.3% / -0.2% | −61% | Q4 FY26, 2027-02-03 (est.) | [report](../coverage/TROW/report-2026-11-26c.md) |
| SLDE | WATCH | $25.09 (2026-11-24) | $18.95 (+32% away) | $24.89 | 4.7% / 1.4% | −46% | Q4 FY26, 2027-02-23 (est.) | [report](../coverage/SLDE/report-2026-11-26c.md) |
| MSFT | WATCH | $496.13 (2026-11-24) | $232.19 (+114% away) | $305.05 | -10.7% / -13.1% | −60% | Q2 FY27, ~2027-01-27 (est.) | [report](../coverage/MSFT/report-2026-11-26d.md) |
| EVER | WATCH | $27.53 (2026-11-24) | $23.19 (+19% away) | $30.47 | 8.6% / 1.3% | −70% | Q4 2026, ~2027-02-22 (est.) | [report](../coverage/EVER/report-2026-11-26.md) |
| NMIH | WATCH | $39.46 (2026-11-25) | $32.88 (+20% away) | $43.19 | 8.2% / 5.8% | −43% | Q4 2026, ~2027-02-09 (est.) | [report](../coverage/NMIH/report-2026-11-26.md) |
| SBC | WATCH | $5.97 (2026-11-30) | $4.70 (+27% away) | $6.18 | 6.2% / 1.4% | −54% | FY2026 results, 2027-03-26 (est.) | [report](../coverage/SBC/report-2026-12-01.md) |

Not valued: XZO (fails the $5M daily-trading floor: $4.3M 20-day average), ETOR and SII (foreign filers; latest full data 2025-12-31, older than the 30-day rule), MKTX (pending $167 cash takeover by ICE).

## Candidates from the 2026-11-25 screen (not rated yet)
Found by the screen; the engine rates them only after a full `valuation-3y` report. Notes synced with `watchlist/master.csv` on 2026-11-28. Details and sources: [`screens/2026-11-25-candidates/README.md`](../screens/2026-11-25-candidates/README.md).

| Sector | Ticker | Why it's here | Next event (basis in `event_dates.csv`) |
|---|---|---|---|
| Growth | EVER | **Valued 2026-11-25: WATCH** (row above). Fully taxed FCF after stock pay is 9.1% of EV, not 12.5%: tax losses run out in 2026 | Q4 results ~2027-02-22 (est.) |
| Growth | QNST | FCF after stock pay 9.6% of EV, revenue +29% | FQ2 results ~2027-02-04 (est.) |
| Growth | HALO | **Not enough evidence (2026-11-25, corrected 2026-11-27):** the company's royalty summary puts the US royalty drop in **2029** (the first US rHuPH20 patent expires 2027, but other patents run into 2029); the size of the drop is not disclosed ([note](../screens/2026-11-25-candidates/HALO-2026-11-27.md)) | **UK trial on the '347 patent vs Merck, 2026-11-30** (no preliminary injunction sought, per Merck's 10-Q); Q4 results ~2027-02-16 (est.) |
| Financial | ACGL | **First pass 2026-11-25: WATCH**, buy below $81.79 vs $109.69; 4.3% / 3.2% a year; ethics cleared 2026-11-26 (the $5M NY penalty is the 2019-01-10 DFS order, expired 2022-01-10); held as a first pass until the full report (`coverage/ACGL/`) | Q4 results ~2027-02-08 (est.) |
| Financial | AX | **First pass 2026-11-25: WATCH**, buy below $66.33 vs $87.10; 5.0% / 2.3% a year; real 5-year worst fall −46% (`coverage/AX/`) | FQ2 results ~2027-01-28 (est.) |
| Financial | ZION | P/B 1.18; 10.8% normalized earnings yield | Q4 results ~2027-01-19 (est.) |
| Biotech | JANX | Trades below cash ($645M value vs $946M cash) | JANX007 data, 1H 2027 (guidance) |
| Biotech | WVE | Value near cash; obesity readout | WVE-007 Phase 2a data, 2027 (guidance) |
| Biotech → growth | KURA | Approved drug; value near cash | **ASH 2026: KOMET-008 oral #66, 2026-12-12 (est.:** company abstract list via BioPharmaWatch; ASH program not yet checked) |

