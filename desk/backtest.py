"""Vectorized backtests with no look-ahead, plus metrics, splits, sweeps and event studies.

Timing convention: a signal computed from data up to and including bar t's close sets the
position held over bar t+1 (`lag=1`). For series that are monthly AVERAGES (Shiller S&P 500,
gold, 10-year yield) use `lag=2`: the average for month t is only fully known at month-end,
and holding over month t+1 still overlaps the averaging window, which flatters trend rules.

Costs are charged on every change in position, in basis points of notional traded.
Uninvested capital earns `cash_rate` (annual %, aligned to the bars) or zero if not given;
zero cash understates timing strategies against buy-and-hold.
"""
import numpy as np
import pandas as pd

PERIODS_PER_YEAR = {"daily": 252, "weekly": 52, "monthly": 12}


def run(prices, signal, cost_bps=5.0, lag=1, cash_rate=None, periods_per_year=252):
    """Simulate holding `signal` (target exposure in [-1, 1]) on `prices`.

    Returns a DataFrame with asset return, position, cost, net strategy return and equity.
    """
    px = prices.astype(float).dropna()
    sig = signal.reindex(px.index).ffill().fillna(0.0).clip(-1.0, 1.0)
    ret = px.pct_change().fillna(0.0)
    pos = sig.shift(lag).fillna(0.0)
    turnover = pos.diff().abs().fillna(pos.abs())
    cost = turnover * cost_bps / 1e4
    cash = 0.0
    if cash_rate is not None:
        rate = cash_rate.reindex(px.index).ffill().fillna(0.0) / 100.0 / periods_per_year
        cash = (1.0 - pos.abs()).clip(lower=0.0) * rate.shift(1).fillna(0.0)
    net = pos * ret + cash - cost
    return pd.DataFrame({"asset_ret": ret, "pos": pos, "cost": cost, "net": net,
                         "equity": (1.0 + net).cumprod()})


def metrics(net, periods_per_year, pos=None):
    """Performance statistics for a return series (risk-free rate taken as zero)."""
    net = net.dropna()
    n = len(net)
    if n < 2:
        return {}
    years = n / periods_per_year
    equity = (1.0 + net).cumprod()
    cagr = equity.iloc[-1] ** (1.0 / years) - 1.0 if equity.iloc[-1] > 0 else -1.0
    sd = net.std(ddof=1)
    vol = sd * np.sqrt(periods_per_year)
    sharpe = net.mean() / sd * np.sqrt(periods_per_year) if sd > 0 else np.nan
    downside = np.sqrt((np.minimum(net, 0.0) ** 2).mean())
    sortino = net.mean() / downside * np.sqrt(periods_per_year) if downside > 0 else np.nan
    drawdown = equity / equity.cummax() - 1.0
    max_dd = drawdown.min()
    out = {
        "start": str(net.index[0].date()), "end": str(net.index[-1].date()), "years": round(years, 1),
        "cagr": cagr, "vol": vol, "sharpe": sharpe, "sharpe_tstat": sharpe * np.sqrt(years),
        "sortino": sortino, "max_dd": max_dd, "calmar": cagr / abs(max_dd) if max_dd < 0 else np.nan,
        "worst_bar": net.min(), "best_bar": net.max(),
    }
    if pos is not None:
        pos = pos.reindex(net.index).fillna(0.0)
        invested = pos != 0
        out["exposure"] = invested.mean()
        out["hit_rate"] = (net[invested] > 0).mean() if invested.any() else np.nan
        out["trades_per_year"] = (pos.diff().abs() > 0).sum() / years
    return out


def evaluate(prices, signal, periods_per_year, oos_start=None, **run_kwargs):
    """Run a backtest and return metrics for full sample, in-sample and out-of-sample,
    alongside buy-and-hold over the same bars."""
    bt = run(prices, signal, periods_per_year=periods_per_year, **run_kwargs)
    rows = {"strategy_full": metrics(bt["net"], periods_per_year, bt["pos"]),
            "buy_hold_full": metrics(bt["asset_ret"], periods_per_year)}
    if oos_start is not None:
        ins, oos = bt.index < pd.Timestamp(oos_start), bt.index >= pd.Timestamp(oos_start)
        rows["strategy_is"] = metrics(bt["net"][ins], periods_per_year, bt["pos"][ins])
        rows["strategy_oos"] = metrics(bt["net"][oos], periods_per_year, bt["pos"][oos])
        rows["buy_hold_oos"] = metrics(bt["asset_ret"][oos], periods_per_year)
    return bt, pd.DataFrame(rows).T


def sweep(prices, make_signal, grid, periods_per_year, **run_kwargs):
    """Metrics for every parameter value in `grid` (a list of dicts passed to make_signal).
    Report how many configurations were tried: the best Sharpe out of N is biased upward."""
    rows = []
    for params in grid:
        bt = run(prices, make_signal(prices, **params), periods_per_year=periods_per_year, **run_kwargs)
        rows.append({**params, **metrics(bt["net"], periods_per_year, bt["pos"])})
    return pd.DataFrame(rows)


def expected_max_sharpe(n_trials, years):
    """Approximate Sharpe the best of `n_trials` zero-skill strategies would show by luck
    (annualized), using E[max of N standard normals] ~ sqrt(2 ln N). Compare the best
    in-sample Sharpe of a sweep against this before calling it an edge."""
    if n_trials < 2:
        return 0.0
    return float(np.sqrt(2.0 * np.log(n_trials)) / np.sqrt(years))


def forward_returns(prices, events, horizons):
    """Event study: forward returns after bars where `events` is True versus all bars.

    `horizons` is a list of bar counts. Overlapping windows mean the observations are not
    independent; report the number of distinct episodes alongside these statistics.
    """
    px = prices.astype(float).dropna()
    ev = events.reindex(px.index).fillna(False).astype(bool)
    rows = []
    for h in horizons:
        fwd = px.shift(-h) / px - 1.0
        for label, mask in (("event", ev), ("all", pd.Series(True, index=px.index))):
            sample = fwd[mask].dropna()
            if sample.empty:
                continue
            rows.append({"horizon": h, "set": label, "n": len(sample), "mean": sample.mean(),
                         "median": sample.median(), "pct_positive": (sample > 0).mean(),
                         "p10": sample.quantile(0.10), "p90": sample.quantile(0.90)})
    return pd.DataFrame(rows)


def episodes(events, min_gap):
    """Count distinct episodes in a boolean series (events separated by at least min_gap bars)."""
    idx = np.flatnonzero(events.fillna(False).to_numpy())
    if len(idx) == 0:
        return 0
    return int(1 + (np.diff(idx) > min_gap).sum())
