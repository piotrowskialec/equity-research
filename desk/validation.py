"""The rejection engine: walk-forward tests, cost stress, multiple-testing controls and
robustness gates.

Its job is to reject strategies, not to find them. Parameters are chosen on the in-sample
period only; the out-of-sample period is used once, for the gates. A strategy is approved
for paper trading only if it clears every gate (`validation` in config/desk.yaml). Every
configuration tried and every decision is written to the experiment ledger, so the trial
count behind the deflated Sharpe ratio is the real one.

References: Bailey and Lopez de Prado (2012, 2014) for the probabilistic and deflated
Sharpe ratios; Politis and Romano (1994) for the block bootstrap; Pardo (1992) for
walk-forward analysis.
"""
import json
import math
import uuid
from dataclasses import asdict
from statistics import NormalDist

import numpy as np
import pandas as pd

from desk import ledger
from desk.backtest import expected_max_sharpe, metrics
from desk.execution import simulate

EULER_GAMMA = 0.5772156649015329
_N = NormalDist()

DEFAULT_GATES = {
    "min_is_sharpe": 0.0,               # chosen configuration must work in-sample at all
    "min_oos_sharpe": 0.3,              # annualized, net of base costs
    "max_oos_drawdown": -0.35,          # worst peak-to-trough loss allowed out of sample
    "min_trades": 10,                   # out-of-sample round trips
    "cost_multiple": 2.0,               # stress multiple applied to every cost
    "min_sharpe_at_cost_multiple": 0.0,
    "min_wf_sharpe": 0.2,               # stitched walk-forward test windows
    "min_wf_efficiency": 0.5,           # walk-forward Sharpe / in-sample Sharpe of chosen configs
    "min_dsr": 0.95,                    # deflated Sharpe probability
    "min_neighbor_ratio": 0.5,          # neighbours keep at least half the best Sharpe
    "subperiods": 3,
    "min_positive_subperiods": 2,
    "require_beats_benchmark": True,    # out-of-sample Sharpe at least buy-and-hold's
}


def _metrics(net, ppy, pos=None):
    out = metrics(net, ppy, pos) if len(net.dropna()) >= 2 else {}
    for key in ("cagr", "vol", "sharpe", "max_dd", "exposure", "trades_per_year"):
        out.setdefault(key, np.nan)
    return out

# ---------------------------------------------------------------- statistics

def probabilistic_sharpe(returns, sr_benchmark=0.0):
    """Probability that the true per-period Sharpe exceeds sr_benchmark, given the sample's
    length, skewness and kurtosis (Bailey and Lopez de Prado, 2012)."""
    r = pd.Series(returns).dropna()
    n = len(r)
    sd = r.std(ddof=1)
    if n < 3 or not sd > 0:
        return float("nan")
    sr = r.mean() / sd
    g3, g4 = r.skew(), r.kurt() + 3.0
    var = 1.0 - g3 * sr + (g4 - 1.0) / 4.0 * sr ** 2
    if not var > 0:
        return float("nan")
    return _N.cdf((sr - sr_benchmark) * math.sqrt(n - 1) / math.sqrt(var))


def deflated_sharpe(returns, n_trials, trial_sr_std):
    """Deflated Sharpe ratio (Bailey and Lopez de Prado, 2014): the probabilistic Sharpe
    against the Sharpe the best of n_trials would show by luck. trial_sr_std is the
    standard deviation of the per-period (not annualized) Sharpe ratios across trials."""
    sr0 = 0.0
    if n_trials >= 2 and trial_sr_std > 0:
        sr0 = trial_sr_std * ((1.0 - EULER_GAMMA) * _N.inv_cdf(1.0 - 1.0 / n_trials)
                              + EULER_GAMMA * _N.inv_cdf(1.0 - 1.0 / (n_trials * math.e)))
    return {"dsr": probabilistic_sharpe(returns, sr0), "sr0_per_period": sr0}


def bootstrap_sharpe(returns, periods_per_year, n_boot=1000, block=None, ci=0.90, seed=7):
    """Circular block bootstrap confidence interval for the annualized Sharpe ratio."""
    r = pd.Series(returns).dropna().to_numpy(dtype=float)
    n = len(r)
    if n < 20:
        return (float("nan"), float("nan"))
    block = block or max(1, int(round(n ** (1.0 / 3.0))))
    rng = np.random.default_rng(seed)
    n_blocks = int(math.ceil(n / block))
    stats = np.empty(n_boot)
    for b in range(n_boot):
        idx = ((rng.integers(0, n, n_blocks)[:, None] + np.arange(block)[None, :]).ravel()[:n]) % n
        s = r[idx]
        sd = s.std(ddof=1)
        stats[b] = s.mean() / sd * math.sqrt(periods_per_year) if sd > 0 else 0.0
    lo, hi = np.quantile(stats, [(1.0 - ci) / 2.0, 1.0 - (1.0 - ci) / 2.0])
    return float(lo), float(hi)


def subperiod_sharpes(returns, periods_per_year, k=3):
    """Annualized Sharpe in k consecutive, equal-length sub-periods."""
    r = pd.Series(returns).dropna()
    return [_metrics(r.iloc[c], periods_per_year)["sharpe"] for c in np.array_split(np.arange(len(r)), k)]

# ---------------------------------------------------------------- trades

def trades(bt):
    """Round trips from a simulate() frame: runs of bars with the same position sign. The
    exit cost, charged on the bar after the run, is attributed back to the trade."""
    pos, net, cost = bt["pos"], bt["net"], bt["cost"] if "cost" in bt else pd.Series(0.0, index=bt.index)
    sign = np.sign(pos)
    run_id = sign.ne(sign.shift()).cumsum()
    rows = []
    for _, labels in sign.groupby(run_id).groups.items():
        direction = sign.loc[labels[0]]
        if direction == 0:
            continue
        last = pos.index.get_loc(labels[-1])
        exit_cost = 0.0
        if last + 1 < len(pos):
            prev, nxt = pos.iloc[last], pos.iloc[last + 1]
            traded = abs(nxt - prev)
            if traded > 0:
                exit_cost = cost.iloc[last + 1] * abs(prev) / traded
        ret = (1.0 + net.loc[labels]).prod() * (1.0 - exit_cost) - 1.0
        rows.append({"entry": labels[0], "exit": labels[-1], "direction": int(direction),
                     "bars": len(labels), "return": ret})
    return pd.DataFrame(rows, columns=["entry", "exit", "direction", "bars", "return"])


def expectancy(trade_frame):
    """Win rate is not alpha: report it next to payoff, expectancy and profit factor."""
    if trade_frame.empty:
        return {"trades": 0, "win_rate": np.nan, "avg_win": np.nan, "avg_loss": np.nan,
                "payoff_ratio": np.nan, "expectancy": np.nan, "profit_factor": np.nan}
    r = trade_frame["return"]
    wins, losses = r[r > 0], r[r <= 0]
    avg_win = wins.mean() if len(wins) else 0.0
    avg_loss = losses.mean() if len(losses) else 0.0
    return {"trades": int(len(r)), "win_rate": len(wins) / len(r), "avg_win": avg_win, "avg_loss": avg_loss,
            "payoff_ratio": avg_win / abs(avg_loss) if avg_loss < 0 else np.inf,
            "expectancy": r.mean(),
            "profit_factor": wins.sum() / abs(losses.sum()) if losses.sum() < 0 else np.inf}

# ---------------------------------------------------------------- tests of a rule

def check_causal(make_signal, prices, params, points=5, tol=1e-9):
    """True if the signal at bar t is unchanged when every later bar is deleted."""
    full = make_signal(prices, **params).reindex(prices.index)
    n = len(prices)
    for frac in np.linspace(0.3, 0.95, points):
        t = int(n * frac)
        part = make_signal(prices.iloc[: t + 1], **params)
        a, b = full.iloc[t], part.reindex(prices.index[: t + 1]).iloc[-1]
        if pd.isna(a) and pd.isna(b):
            continue
        if pd.isna(a) or pd.isna(b) or abs(float(a) - float(b)) > tol:
            return False
    return True


def cost_stress(prices, signal, model, periods_per_year, multiples=(0, 1, 2, 4, 8), lag=1,
                start=None, cash_rate=None):
    """Net performance as every cost is multiplied; `attrs['breakeven_multiple']` is where
    the Sharpe ratio reaches zero (NaN if it never does within the multiples tried)."""
    rows = []
    for m in multiples:
        bt = simulate(prices, signal, model.scaled(m), periods_per_year, lag=lag, cash_rate=cash_rate)
        keep = bt.index >= pd.Timestamp(start) if start is not None else slice(None)
        met = _metrics(bt["net"][keep], periods_per_year, bt["pos"][keep])
        rows.append({"multiple": m, "trade_bps": model.trade_bps() * m, "cagr": met["cagr"],
                     "sharpe": met["sharpe"], "max_dd": met["max_dd"], "trades_per_year": met["trades_per_year"]})
    df = pd.DataFrame(rows)
    breakeven = float("nan")
    for a, b in zip(df.itertuples(), df.iloc[1:].itertuples()):
        if a.sharpe > 0 >= b.sharpe:
            breakeven = a.multiple + (b.multiple - a.multiple) * a.sharpe / (a.sharpe - b.sharpe)
            break
    df.attrs["breakeven_multiple"] = breakeven
    return df


def walk_forward(prices, make_signal, grid, model, periods_per_year, train_bars, test_bars, lag=1,
                 anchored=True, objective="sharpe", cash_rate=None):
    """Re-select parameters on each training window and apply them to the next test window.

    Selection for a test window starting at bar t0 uses net returns only through bar
    t0 - lag, the last bar whose close is known when the first test position is decided.
    The stitched signal is simulated once, so switching costs between folds are charged.
    """
    px = prices.astype(float).dropna()
    n = len(px)
    signals = [make_signal(px, **p).reindex(px.index) for p in grid]
    sims = [simulate(px, s, model, periods_per_year, lag=lag, cash_rate=cash_rate) for s in signals]
    stitched = pd.Series(np.nan, index=px.index)
    folds = []
    t0 = train_bars
    while t0 < n:
        t1 = min(t0 + test_bars, n)
        lo = 0 if anchored else max(0, t0 - train_bars)
        sel_end = t0 - lag + 1
        scores = np.array([_metrics(s["net"].iloc[lo:sel_end], periods_per_year)[objective] for s in sims], dtype=float)
        if np.all(np.isnan(scores)):
            t0 = t1
            continue
        best = int(np.nanargmax(scores))
        stitched.iloc[t0 - lag:t1 - lag] = signals[best].iloc[t0 - lag:t1 - lag].to_numpy()
        folds.append({"train_start": px.index[lo], "train_end": px.index[sel_end - 1],
                      "test_start": px.index[t0], "test_end": px.index[t1 - 1],
                      "params": grid[best], "is_score": scores[best]})
        t0 = t1
    if not folds:
        return {"folds": pd.DataFrame(), "oos": _metrics(pd.Series(dtype=float), periods_per_year),
                "efficiency": np.nan, "param_changes": 0, "net": pd.Series(dtype=float)}
    bt = simulate(px, stitched.fillna(0.0), model, periods_per_year, lag=lag, cash_rate=cash_rate)
    test = bt.index >= folds[0]["test_start"]
    oos = _metrics(bt["net"][test], periods_per_year, bt["pos"][test])
    fold_df = pd.DataFrame(folds)
    for i, f in fold_df.iterrows():
        window = (bt.index >= f["test_start"]) & (bt.index <= f["test_end"])
        fold_df.loc[i, "test_sharpe"] = _metrics(bt["net"][window], periods_per_year)["sharpe"]
    mean_is = fold_df["is_score"].mean()
    params = fold_df["params"].map(lambda p: json.dumps(p, sort_keys=True))
    return {"folds": fold_df, "oos": oos, "net": bt["net"][test],
            "efficiency": oos["sharpe"] / mean_is if mean_is and mean_is > 0 else np.nan,
            "param_changes": int((params != params.shift()).sum() - 1)}


def neighbor_ratio(grid, sharpes, best):
    """Robustness of the chosen point. For a one-parameter grid (ordered along it): the worse
    adjacent configuration's Sharpe over the best's. For larger grids: the median Sharpe over
    the best's (a plateau measure)."""
    s = np.asarray(sharpes, dtype=float)
    if not s[best] > 0:
        return np.nan
    varying = [k for k in grid[0] if len({json.dumps(g[k]) for g in grid}) > 1]
    if len(varying) == 1:
        nb = [s[j] for j in (best - 1, best + 1) if 0 <= j < len(s)]
        return float(min(nb) / s[best]) if nb else np.nan
    return float(np.nanmedian(s) / s[best])

# ---------------------------------------------------------------- the engine

def evaluate(name, family, hypothesis, prices, make_signal, grid, periods_per_year, oos_start, model,
             lag=1, gates=None, wf_train=None, wf_test=None, cash_rate=None, run_id=None,
             ledger_path=ledger.LEDGER, record=True):
    """Run one strategy family through every gate and record the outcome.

    Returns a dict with the chosen parameters, in-sample and out-of-sample metrics, each
    gate's values and pass/fail, the cost-stress table, the walk-forward folds and the
    decision ('approved' for paper trading, or 'rejected' with the failed gates).
    """
    g = {**DEFAULT_GATES, **(gates or {})}
    run_id = run_id or uuid.uuid4().hex[:8]
    ppy = periods_per_year
    px = prices.astype(float).dropna()
    oos = px.index >= pd.Timestamp(oos_start)
    causal = check_causal(make_signal, px, grid[0])

    configs = []
    for params in grid:
        sig = make_signal(px, **params).reindex(px.index)
        bt = simulate(px, sig, model, ppy, lag=lag, cash_rate=cash_rate)
        is_m, oos_m = _metrics(bt["net"][~oos], ppy, bt["pos"][~oos]), _metrics(bt["net"][oos], ppy, bt["pos"][oos])
        configs.append({"params": params, "signal": sig, "bt": bt, "is": is_m, "oos": oos_m})
        if record:
            ledger.record({"kind": "config", "run_id": run_id, "family": family, "strategy": name,
                           "params": params, "cost_model": asdict(model), "lag": lag,
                           "oos_start": str(oos_start), "is": is_m, "oos": oos_m}, ledger_path)

    is_sharpes = np.array([c["is"]["sharpe"] for c in configs], dtype=float)
    best = int(np.nanargmax(is_sharpes)) if not np.all(np.isnan(is_sharpes)) else 0
    chosen = configs[best]
    bt = chosen["bt"]
    oos_trades = expectancy(trades(bt[oos]))
    bench = simulate(px, pd.Series(1.0, index=px.index), model, ppy, lag=lag, cash_rate=cash_rate)
    bench_oos = _metrics(bench["net"][oos], ppy, bench["pos"][oos])

    stress = cost_stress(px, chosen["signal"], model, ppy, multiples=(0, 1, g["cost_multiple"], 2 * g["cost_multiple"]),
                         lag=lag, start=oos_start, cash_rate=cash_rate)
    sharpe_at_multiple = float(stress.loc[stress["multiple"] == g["cost_multiple"], "sharpe"].iloc[0])

    n_is = int((~oos).sum())
    wf = walk_forward(px, make_signal, grid, model, ppy, train_bars=wf_train or n_is // 2,
                      test_bars=wf_test or max(n_is // 8, 1), lag=lag, cash_rate=cash_rate)

    n_trials = max(len(grid), ledger.count_trials(family, ledger_path) if record else 0)
    trial_sr_std = float(np.nanstd(is_sharpes, ddof=1) / math.sqrt(ppy)) if len(grid) > 1 else 0.0
    dsr = deflated_sharpe(bt["net"][~oos], n_trials, trial_sr_std)
    years_is = n_is / ppy
    luck = expected_max_sharpe(n_trials, years_is)
    nb_ratio = neighbor_ratio(grid, is_sharpes, best)
    subs = subperiod_sharpes(bt["net"], ppy, g["subperiods"])
    boot = bootstrap_sharpe(bt["net"][oos], ppy)

    gates_out = {
        "causal": {"pass": bool(causal)},
        "preliminary": {"pass": bool(chosen["is"]["sharpe"] > g["min_is_sharpe"]
                                     and chosen["oos"]["sharpe"] >= g["min_oos_sharpe"]
                                     and chosen["oos"]["max_dd"] >= g["max_oos_drawdown"]
                                     and oos_trades["trades"] >= g["min_trades"]),
                        "is_sharpe": chosen["is"]["sharpe"], "oos_sharpe": chosen["oos"]["sharpe"],
                        "oos_max_dd": chosen["oos"]["max_dd"], "oos_trades": oos_trades["trades"]},
        "cost_2x": {"pass": bool(sharpe_at_multiple >= g["min_sharpe_at_cost_multiple"]),
                    "sharpe_at_multiple": sharpe_at_multiple, "multiple": g["cost_multiple"],
                    "breakeven_multiple": stress.attrs["breakeven_multiple"]},
        "walk_forward": {"pass": bool(wf["oos"]["sharpe"] >= g["min_wf_sharpe"]
                                      and (wf["efficiency"] >= g["min_wf_efficiency"])),
                         "wf_sharpe": wf["oos"]["sharpe"], "efficiency": wf["efficiency"],
                         "folds": int(len(wf["folds"])), "param_changes": wf["param_changes"]},
        "multiple_testing": {"pass": bool(dsr["dsr"] >= g["min_dsr"]), "dsr": dsr["dsr"], "n_trials": n_trials,
                             "best_is_sharpe": chosen["is"]["sharpe"], "luck_benchmark_sharpe": luck},
        "robustness": {"pass": bool((nb_ratio >= g["min_neighbor_ratio"] or len(grid) == 1)
                                    and sum(s > 0 for s in subs) >= g["min_positive_subperiods"]),
                       "neighbor_ratio": nb_ratio, "subperiod_sharpes": subs},
        "benchmark": {"pass": bool(not g["require_beats_benchmark"]
                                   or chosen["oos"]["sharpe"] >= bench_oos["sharpe"]),
                      "oos_sharpe": chosen["oos"]["sharpe"], "benchmark_oos_sharpe": bench_oos["sharpe"],
                      "benchmark_oos_max_dd": bench_oos["max_dd"]},
    }
    failed = [k for k, v in gates_out.items() if not v["pass"]]
    decision = "approved" if not failed else "rejected"
    result = {"run_id": run_id, "strategy": name, "family": family, "hypothesis": hypothesis,
              "params": chosen["params"], "lag": lag, "oos_start": str(oos_start), "cost_model": asdict(model),
              "is": chosen["is"], "oos": chosen["oos"], "oos_trades": oos_trades, "benchmark_oos": bench_oos,
              "oos_sharpe_ci90": boot, "gates": gates_out, "failed": failed, "decision": decision}
    if record:
        ledger.record({"kind": "decision", **result}, ledger_path)
    result["cost_stress"] = stress
    result["walk_forward_folds"] = wf["folds"]
    result["equity"] = bt["equity"]
    return result


def report_markdown(result):
    """A compact markdown block for one evaluate() result."""
    fmt = lambda v, p="{:.2f}": "n/a" if v is None or (isinstance(v, float) and math.isnan(v)) else p.format(v)
    r, gt = result, result["gates"]
    lines = [f"**{r['strategy']}**: {r['decision'].upper()}"
             + (f" (failed: {', '.join(r['failed'])})" if r["failed"] else ""),
             "", f"Hypothesis: {r['hypothesis']}", f"Chosen on in-sample data only: `{json.dumps(r['params'])}`, lag {r['lag']}, out-of-sample from {r['oos_start']}.", "",
             "| Gate | Result | Values |", "|---|---|---|"]
    vals = {
        "causal": "signal unchanged when future bars are removed",
        "preliminary": f"IS Sharpe {fmt(gt['preliminary']['is_sharpe'])}, OOS Sharpe {fmt(gt['preliminary']['oos_sharpe'])}, "
                       f"OOS max DD {fmt(gt['preliminary']['oos_max_dd'], '{:.1%}')}, OOS trades {gt['preliminary']['oos_trades']}",
        "cost_2x": f"OOS Sharpe at {gt['cost_2x']['multiple']:g}x costs {fmt(gt['cost_2x']['sharpe_at_multiple'])}; "
                   f"break-even multiple {fmt(gt['cost_2x']['breakeven_multiple'], '{:.1f}')}",
        "walk_forward": f"stitched test Sharpe {fmt(gt['walk_forward']['wf_sharpe'])}, efficiency {fmt(gt['walk_forward']['efficiency'])}, "
                        f"{gt['walk_forward']['folds']} folds, {gt['walk_forward']['param_changes']} parameter changes",
        "multiple_testing": f"deflated Sharpe probability {fmt(gt['multiple_testing']['dsr'])} over {gt['multiple_testing']['n_trials']} trials; "
                            f"luck benchmark {fmt(gt['multiple_testing']['luck_benchmark_sharpe'])} vs best IS {fmt(gt['multiple_testing']['best_is_sharpe'])}",
        "robustness": f"neighbour ratio {fmt(gt['robustness']['neighbor_ratio'])}; sub-period Sharpes "
                      + ", ".join(fmt(s) for s in gt['robustness']['subperiod_sharpes']),
        "benchmark": f"OOS Sharpe {fmt(gt['benchmark']['oos_sharpe'])} vs buy-and-hold {fmt(gt['benchmark']['benchmark_oos_sharpe'])} "
                     f"(buy-and-hold max DD {fmt(gt['benchmark']['benchmark_oos_max_dd'], '{:.1%}')})",
    }
    for k, v in gt.items():
        lines.append(f"| {k.replace('_', ' ')} | {'pass' if v['pass'] else 'FAIL'} | {vals[k]} |")
    e = r["oos_trades"]
    lines += ["", f"Out-of-sample trades: {e['trades']}, win rate {fmt(e['win_rate'], '{:.0%}')}, "
              f"payoff {fmt(e['payoff_ratio'])}, expectancy {fmt(e['expectancy'], '{:.2%}')} per trade, "
              f"profit factor {fmt(e['profit_factor'])}. OOS Sharpe 90% bootstrap interval "
              f"{fmt(r['oos_sharpe_ci90'][0])} to {fmt(r['oos_sharpe_ci90'][1])}."]
    return "\n".join(lines)
