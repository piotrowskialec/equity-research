# Models

Python 3 standard library only, no dependencies. Inputs are hard-coded from SEC filings (via MetricDuck) as of each pricing date and documented in the matching memo.

| Script | What it produces | Run |
|---|---|---|
| `finalists_comparison.py` | The 10-year expected-return comparison of the finalists, all valued the same way | `python3 models/finalists_comparison.py screens/2026-10-12/finalists_comparison.csv` |
| `intu_challengers.py` | INTU-vs-challenger screen (2026-10-16): every name on INTU's exact engine, valuation-only and company-specific tests, ADBE stress tests | `python3 models/intu_challengers.py screens/intu-challengers-2026-10-16/results.csv` |
| `intu_model.py` | Intuit reverse DCF, scenarios, fair value, Kelly sizing and the 30-year price path | `python3 models/intu_model.py memos/intu-30y-projection.csv` |
| `adsk_model.py` | Autodesk reverse DCF, scenarios, fair value, sizing and the 30-year price path | `python3 models/adsk_model.py memos/adsk-30y-projection.csv` |
| `nvda_model.py` | NVIDIA reverse DCF, scenarios, Kelly sizing and the 30-year price path | `python3 models/nvda_model.py memos/nvda-30y-projection.csv` |
| `lonn_model.py` | Lonza (CHF) owner-FCF reverse DCF, H1 variance bridge, 4 scenarios incl. dividends, fair value and the 30-year YoY price path | `python3 models/lonn_model.py memos/lonn-30y-projection.csv` |
| `dhr_model.py` | Danaher unlevered owner-FCF reverse DCF, 4 scenarios incl. dividends and net debt, fair value and the 30-year YoY price path | `python3 models/dhr_model.py memos/dhr-30y-projection.csv` |
| `veev_model.py` | Veeva owner-FCF reverse DCF, 4 scenarios, fair value, Kelly and the 30-year YoY price path | `python3 models/veev_model.py memos/veev-30y-projection.csv` |
| `eikn_model.py` | Eikon Therapeutics cash runway, rNPV, catalyst scenarios and sizing | `python3 models/eikn_model.py` |
| `portfolio_fcf_dca.py` | FCF yields, implied growth, FCF-based target weights and the DCA schedule for the brokerage portfolio (`portfolio/fcf-dca-strategy-2026-10-13.md`) | `python3 models/portfolio_fcf_dca.py 100000 1000 24` (account value, monthly amount, months) |
| `../screens/2026-10-12/screen.py` | The ranking for the PEG / ROE / P/E batch screen | `cd screens/2026-10-12 && python3 screen.py` |

To update a model, change the inputs at the top of the script (price, shares, net debt, true FCF, scenario paths), re-run it, and record the new date in the memo.

## Shared engine (foundation-30y-projection skill)

`.claude/skills/foundation-30y-projection/scripts/projection.py` runs the same owner-FCF reverse DCF, 4-scenario 30-year projection, fair value, Kelly and exit-multiple sensitivity from a JSON config. Configs in `models/configs/` (`veev.json`, `dhr.json`, `lonn.json`, `klic.json`, `deck.json`) reproduce the per-company models exactly. Re-price by editing `price` (and any changed inputs) and re-running:

```bash
python3 .claude/skills/foundation-30y-projection/scripts/projection.py models/configs/veev.json memos/veev-30y-projection.csv
```
