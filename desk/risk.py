"""Position sizing and portfolio risk checks for research trade plans.

Sizing rule (config/desk.yaml): each idea risks at most RISK_LIMIT_PER_IDEA of equity
between entry and stop. Units = equity * risk / |entry - stop|; notional is then capped
so no single idea exceeds the per-position notional cap.
"""
import math

import numpy as np
import pandas as pd


def vol_stop(entry, daily_vol, k=2.0, holding_days=10, direction="long"):
    """Stop placed k standard deviations of the expected move over the holding period."""
    dist = entry * daily_vol * k * math.sqrt(holding_days)
    return entry - dist if direction == "long" else entry + dist


def position_size(equity, risk_pct, entry, stop, max_notional_pct=0.10):
    """Units and notional so that a stop-out loses `risk_pct` of equity, capped by notional."""
    per_unit = abs(entry - stop)
    if per_unit <= 0:
        raise ValueError("stop must differ from entry")
    units = equity * risk_pct / per_unit
    notional = units * entry
    cap = equity * max_notional_pct
    if notional > cap:
        units, notional = cap / entry, cap
    return {"units": units, "notional": notional, "notional_pct": notional / equity,
            "risk_pct_at_stop": units * per_unit / equity, "stop_distance_pct": per_unit / entry}


def reward_risk(entry, stop, target):
    return abs(target - entry) / abs(entry - stop)


def daily_vol_from_annual(annual_vol_pct):
    return annual_vol_pct / 100.0 / math.sqrt(252)


def parkinson_vol(high_52w, low_52w, periods=1):
    """Crude annualized volatility proxy from a single high/low range when no price history
    is available (Parkinson estimator on one range observation). Flag it as a proxy."""
    if high_52w <= 0 or low_52w <= 0 or high_52w <= low_52w:
        return float("nan")
    return math.log(high_52w / low_52w) / math.sqrt(4.0 * math.log(2.0) * periods)


def portfolio_heat(plans):
    """Sum of risk-at-stop across plans (list of dicts with 'risk_pct_at_stop')."""
    return float(sum(p["risk_pct_at_stop"] for p in plans))


def correlation(returns):
    """Correlation of aligned return series (DataFrame), pairwise complete."""
    return returns.corr(min_periods=20)


def stress(weights, shocks):
    """P&L in % of equity for each scenario: weights {asset: signed notional fraction},
    shocks {scenario: {asset: % move}}."""
    rows = {}
    for name, moves in shocks.items():
        rows[name] = sum(w * moves.get(a, 0.0) for a, w in weights.items())
    return pd.Series(rows, name="pnl_pct_of_equity")


def ewma_vol(returns, halflife=20, periods_per_year=252):
    """Exponentially weighted annualized volatility of a return series (last value)."""
    var = (returns ** 2).ewm(halflife=halflife).mean()
    return float(np.sqrt(var.iloc[-1] * periods_per_year))


def overlay(signal, returns, target_vol=None, max_gross=1.0, halflife=20, periods_per_year=252):
    """Exposure limits applied after, and independently of, the strategy logic.

    Scales the strategy's signal toward `target_vol` (annualized) using volatility estimated
    from returns through bar t only, then caps gross exposure at `max_gross`. Strategy code
    never sees these limits, so a buggy or overfit signal cannot exceed them.
    """
    exp = signal.clip(-max_gross, max_gross)
    if target_vol:
        vol = np.sqrt((returns ** 2).ewm(halflife=halflife).mean() * periods_per_year)
        exp = (signal * (target_vol / vol.replace(0.0, np.nan))).fillna(0.0)
    return exp.clip(-max_gross, max_gross)
