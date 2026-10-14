"""Standard strategy suite for the research desk. Research and education only.

Usage: python3 backtests/suite.py 2026-10-13

Every rule goes through the rejection engine (desk.validation.evaluate): parameters are
chosen on the in-sample period only, then the out-of-sample, cost-stress, walk-forward,
deflated-Sharpe, robustness and benchmark gates decide. Every configuration and decision
is appended to backtests/ledger.jsonl. Event studies describe the current regime; they are
evidence for judgment, not tradable rules, and are not run through the gates.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from desk import charts, ledger, validation  # noqa: E402
from desk.backtest import episodes, forward_returns  # noqa: E402
from desk.data import load  # noqa: E402
from desk.execution import PRESETS  # noqa: E402

# Latest readings (Bigdata.com market and US country tearsheets, FMP data, 2026-10-13 ~15:50 UTC;
# yields as of the 2026-10-09 close). Used only to place today's state relative to each rule.
LATEST = {"spx": 7788.79, "vix": 15.38, "wti_fut": 94.17, "brent_fut": 106.04, "gold_fut": 4183.30,
          "eurusd": 1.11906, "usdjpy": 158.39, "usdkrw": 1340.98, "ust10y": 5.24}


def sma_trend(p, n):
    return (p > p.rolling(n, min_periods=n).mean()).astype(float)


def tsmom_long_flat(p, lookback):
    return (np.log(p / p.shift(lookback)) > 0).astype(float)


def main(date):
    out = ROOT / "backtests" / "results" / date
    out.mkdir(parents=True, exist_ok=True)
    cfg = yaml.safe_load((ROOT / "config" / "desk.yaml").read_text())["validation"]
    cfg_gates = {k: v for k, v in cfg.items() if k in validation.DEFAULT_GATES}
    run_id = f"suite-{date}-{pd.Timestamp.now(tz='UTC').strftime('%H%M%S')}"
    results, md = [], []

    spx = load("spx_monthly")
    wti = load("wti_daily")
    wti = wti[wti > 0]  # April 2020 printed a negative spot price; returns are undefined there
    gold = load("gold_monthly")
    gold = gold[gold.index >= "1971-01-01"]  # post-Bretton Woods, free-floating price
    fx = load("fx_daily")

    studies = [
        ("S&P 500 trend filter", "spx_sma_trend",
         "Holding the S&P 500 only while it is above its N-month average cuts drawdowns without giving up the risk-adjusted return.",
         spx, sma_trend, [{"n": n} for n in range(6, 13)], 12, "1990-01-01", PRESETS["monthly_index"], 2, {}),
        ("Gold trend filter", "gold_sma_trend",
         "Gold trends: holding it only above its N-month average beats buy-and-hold risk-adjusted.",
         gold, sma_trend, [{"n": n} for n in range(6, 13)], 12, "2005-01-01", PRESETS["commodity_spot_proxy"], 2, {}),
        ("WTI time-series momentum (long/flat)", "wti_tsmom",
         "Oil keeps trending: long WTI when its trailing return is positive, flat otherwise.",
         wti, tsmom_long_flat, [{"lookback": k} for k in (63, 126, 189, 252)], 252, "2010-01-01",
         PRESETS["commodity_spot_proxy"], 1, {}),
    ]
    for ccy, label in (("Euro", "EUR"), ("Japan", "JPY"), ("South Korea", "KRW")):
        s = fx[ccy].dropna()
        studies.append((f"USD trend vs {label} (long USD/flat)", f"usd_tsmom_{label.lower()}",
                        f"The dollar trends against the {label}: long USD when its trailing return is positive.",
                        s, tsmom_long_flat, [{"lookback": k} for k in (63, 126, 189, 252)], 252, "2012-01-01",
                        PRESETS["fx_major"], 1, {}))

    for name, family, hyp, px, fn, grid, ppy, oos, model, lag, gates in studies:
        res = validation.evaluate(name, family, hyp, px, fn, grid, ppy, oos, model, lag=lag, gates={**cfg_gates, **gates}, run_id=run_id)
        results.append(res)
        res["cost_stress"].to_csv(out / f"cost_stress_{family}.csv", index=False)
        res["walk_forward_folds"].to_csv(out / f"walk_forward_{family}.csv", index=False)
        # current state of the chosen rule on the latest bar of history
        sig = fn(px, **res["params"])
        state = "long" if sig.iloc[-1] > 0 else "flat"
        held = int((sig[::-1] == sig.iloc[-1]).cumprod().sum())
        res["current"] = {"state": state, "bars_held": held, "as_of": str(px.index[-1].date())}
        md += [f"### {name}", "", validation.report_markdown(res), "",
               f"Current state (history through {px.index[-1].date()}): **{state}**, held for {held} bars.", ""]

    # ---------------------------------------------------------------- event studies
    ev = ["## Event studies (regime evidence, not tradable rules)", ""]

    r12 = wti / wti.shift(252) - 1
    spike = r12 > 0.5
    fr = forward_returns(wti, spike, [21, 63, 126])
    fr.to_csv(out / "event_wti_12m_gain_over_50pct.csv", index=False)
    ev += ["### After WTI's 12-month gain exceeded 50% (spot, 1987-2026)", "",
           f"Distinct episodes (gap > 63 days): {episodes(spike, 63)}. Latest WTI 12-month change: {r12.iloc[-1]:+.0%} (spot, {wti.index[-1].date()}).", "",
           fr.round(3).to_markdown(index=False), ""]

    brent = load("brent_daily")
    spread = (brent - load("wti_daily")).dropna()
    wide = spread > 15
    fwd = pd.DataFrame({h: spread.shift(-h) - spread for h in (21, 63)})
    sp_rows = [{"horizon_days": h, "n": int(fwd[h][wide].notna().sum()), "mean_change": fwd[h][wide].mean(),
                "median_change": fwd[h][wide].median(), "pct_narrowed": (fwd[h][wide] < 0).mean()} for h in (21, 63)]
    pd.DataFrame(sp_rows).to_csv(out / "event_brent_wti_spread.csv", index=False)
    ev += ["### Brent minus WTI spot spread above $15", "",
           f"Latest spread ${spread.iloc[-1]:.2f} ({spread.index[-1].date()}); spread above $15 on {int(wide.sum())} days in "
           f"{episodes(wide, 21)} episodes. Futures show a much smaller gap (Brent ${LATEST['brent_fut']} vs WTI ${LATEST['wti_fut']}): "
           "the extreme is in physical (dated) Brent.", "", pd.DataFrame(sp_rows).round(2).to_markdown(index=False), ""]

    y10 = load("ust10y_monthly")
    m = pd.DataFrame({"spx": spx, "y10": y10}).dropna()
    hi_rising = (m["y10"] >= 5.0) & (m["y10"] - m["y10"].shift(12) >= 1.0)
    # +2 months: Shiller prices are monthly averages, so start the forward window after the averaging month
    rows = []
    for label, mask in (("10Y >= 5% and up >= 1pp in 12m", hi_rising), ("10Y >= 5%", m["y10"] >= 5.0), ("all months", m["y10"].notna())):
        for h in (6, 12):
            f = (m["spx"].shift(-(h + 1)) / m["spx"].shift(-1) - 1)[mask].dropna()
            rows.append({"condition": label, "horizon_months": h, "n": len(f), "episodes": episodes(mask, 12),
                         "mean": f.mean(), "median": f.median(), "pct_positive": (f > 0).mean(), "p10": f.quantile(0.1)})
    rates = pd.DataFrame(rows)
    rates.to_csv(out / "event_spx_after_high_rising_yields.csv", index=False)
    ev += ["### S&P 500 forward price returns by 10-year yield regime (monthly, 1953-2026)", "",
           f"Today: 10Y {LATEST['ust10y']}% (2026-10-09 close); the monthly series ends {y10.index[-1].date()} at {y10.iloc[-1]:.2f}%. "
           "Episodes overlap heavily with 1979-1985, so treat these as one regime, not many independent draws.", "",
           rates.round(3).to_markdown(index=False), ""]

    vix = load("vix_daily")
    low = vix < 16
    vrows = []
    for h in (21, 63):
        f = (vix.shift(-h) - vix)[low].dropna()
        a = (vix.shift(-h) - vix).dropna()
        vrows.append({"horizon_days": h, "n_low": len(f), "mean_change_low": f.mean(), "pct_up_low": (f > 0).mean(),
                      "p90_low": f.quantile(0.9), "mean_change_all": a.mean()})
    vt = pd.DataFrame(vrows)
    vt.to_csv(out / "event_vix_below_16.csv", index=False)
    ev += ["### What VIX did after closing below 16 (1990-2026)", "",
           f"Today VIX {LATEST['vix']}. Low VIX tends to rise, but slowly; the 90th percentile shows the occasional spike that makes cheap hedges worth holding.", "",
           vt.round(2).to_markdown(index=False), ""]

    # ---------------------------------------------------------------- charts, funnel, summary
    best = results[0]
    bh = (1 + spx.pct_change().fillna(0)).cumprod()
    charts.lines({"Trend filter (net of costs)": best["equity"], "Buy and hold (price only)": bh}, out / "spx_trend_equity.png",
                 "S&P 500 trend filter vs buy-and-hold", "Growth of $1, log scale, 1871-2026 (monthly averages, lag 2)",
                 "Source: Shiller S&P 500 via datahub.io; desk backtest", log=True)
    cs = best["cost_stress"]
    charts.hbars([f"{m:g}x ({b:.0f} bps)" for m, b in zip(cs["multiple"], cs["trade_bps"])], list(cs["sharpe"]),
                 out / "spx_trend_cost_stress.png", "Out-of-sample Sharpe as costs rise",
                 "S&P 500 trend filter, 1990-2026", "Source: desk backtest", fmt="{:.2f}", diverging=True)
    fun = ledger.funnel(run_id=run_id)
    fun.to_csv(out / "funnel.csv", index=False)
    charts.hbars(list(fun["stage"]), [float(v) for v in fun["count"]], out / "funnel.png", "Research funnel",
                 f"Run {run_id}: every configuration counted, failures included", "Source: backtests/ledger.jsonl",
                 fmt="{:.0f}", diverging=False)

    table = pd.DataFrame([{"strategy": r["strategy"], "decision": r["decision"], "params": json.dumps(r["params"]),
                           "oos_sharpe": r["oos"]["sharpe"], "bh_oos_sharpe": r["benchmark_oos"]["sharpe"],
                           "oos_max_dd": r["oos"]["max_dd"], "bh_oos_max_dd": r["benchmark_oos"]["max_dd"],
                           "dsr": r["gates"]["multiple_testing"]["dsr"], "wf_sharpe": r["gates"]["walk_forward"]["wf_sharpe"],
                           "failed": ", ".join(r["failed"]), "current": r["current"]["state"]} for r in results])
    table.to_csv(out / "decisions.csv", index=False)

    head = [f"# Backtest summary: {date}", "",
            "Research and education only. Produced by `python3 backtests/suite.py " + date + "` (the Quant Strategist's suite). "
            "This first cycle's quant run was completed by the orchestrator: the Quant Strategist agent could not run (its intended model was out of usage credits, and the fallback hit the session limit).", "",
            "## Decisions from the rejection engine", "",
            table.assign(oos_sharpe=table.oos_sharpe.round(2), bh_oos_sharpe=table.bh_oos_sharpe.round(2),
                         oos_max_dd=table.oos_max_dd.map("{:.0%}".format), bh_oos_max_dd=table.bh_oos_max_dd.map("{:.0%}".format),
                         dsr=table.dsr.round(2), wf_sharpe=table.wf_sharpe.round(2)).to_markdown(index=False), "",
            "## Research funnel", "", fun.to_markdown(index=False), "",
            "![Funnel](funnel.png)", "", "![S&P trend](spx_trend_equity.png)", "", "![Cost stress](spx_trend_cost_stress.png)", "",
            "## Strategy detail", ""]
    lim = ["## Limitations", "",
           "- S&P 500, gold and 10-year series are monthly averages (lag 2 used); S&P returns exclude dividends, which flatters timing rules relative to a total-return benchmark held all the time but is partly offset by zero interest on cash.",
           "- Energy series are EIA spot prices, not futures: no roll yield, contango or backwardation is captured; costs use a spot proxy preset.",
           "- FX returns exclude interest-rate carry, which is large for USD/JPY and USD/KRW.",
           "- No daily single-stock, S&P 500 or crypto history is available in this environment, so no idea on an individual stock is backtested.",
           "- Cost presets are assumptions; see the cost-stress tables for sensitivity.", ""]
    (out / "summary.md").write_text("\n".join(head + md + ev + lim) + "\n")
    print(table.to_string())
    print(fun.to_string())


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else pd.Timestamp.utcnow().strftime("%Y-%m-%d"))
