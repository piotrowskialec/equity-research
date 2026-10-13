"""Execution and cost model: R_net = R_gross - C_fees - C_spread/slippage - C_impact - C_other.

A backtest signal is not a fill. Signals are decided on bar t's close and filled on a later
bar (`lag` in desk.backtest.run). Every fill pays fees, half the bid-ask spread and slippage
on the notional traded; large orders also pay square-root market impact. Holding a position
costs borrow (short side) and fund expenses or carry (both sides), accrued per bar.

The presets below are ASSUMPTIONS for liquid instruments, not measured costs. Stress them
with desk.validation.cost_stress before trusting any result.
"""
from dataclasses import asdict, dataclass, replace

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class CostModel:
    fee_bps: float = 0.5              # commissions and exchange fees, per unit of notional traded
    half_spread_bps: float = 1.0      # half the quoted bid-ask spread
    slippage_bps: float = 1.0         # fill worse than the reference price, beyond the spread
    impact_coef: float = 0.0          # square-root impact: coef * daily vol * sqrt(order / ADV)
    order_to_adv: float = 0.0         # order size as a fraction of average daily volume
    borrow_bps_annual: float = 0.0    # stock-loan fee on short exposure
    holding_bps_annual: float = 0.0   # fund expense ratio or carry on gross exposure

    def scaled(self, k):
        """Every cost multiplied by k (for cost stress tests)."""
        return replace(self, **{f: v * k for f, v in asdict(self).items() if f != "order_to_adv"})

    def trade_bps(self):
        """Per-trade cost in bps excluding impact (fees + half spread + slippage)."""
        return self.fee_bps + self.half_spread_bps + self.slippage_bps


PRESETS = {
    "us_large_etf": CostModel(fee_bps=0.3, half_spread_bps=0.5, slippage_bps=1.0, holding_bps_annual=9.0),
    "us_large_cap": CostModel(fee_bps=0.5, half_spread_bps=1.5, slippage_bps=2.0),
    "fx_major": CostModel(fee_bps=0.2, half_spread_bps=0.5, slippage_bps=0.5),
    "commodity_spot_proxy": CostModel(fee_bps=1.0, half_spread_bps=2.0, slippage_bps=3.0, holding_bps_annual=50.0),
    "monthly_index": CostModel(fee_bps=2.0, half_spread_bps=3.0, slippage_bps=5.0, holding_bps_annual=9.0),
    "crypto_major": CostModel(fee_bps=10.0, half_spread_bps=5.0, slippage_bps=10.0),
}


def simulate(prices, signal, model, periods_per_year, lag=1, cash_rate=None, daily_vol=None):
    """Backtest net of the full cost model. Columns: asset_ret, pos, gross, the four cost
    terms, cost (their sum), net and equity, so R_net = R_gross - costs holds row by row."""
    from desk.backtest import run

    bt = run(prices, signal, cost_bps=0.0, lag=lag, cash_rate=cash_rate, periods_per_year=periods_per_year)
    comps = cost_components(bt["pos"], model, periods_per_year, daily_vol)
    out = bt[["asset_ret", "pos"]].copy()
    out["gross"] = bt["net"]
    out = out.join(comps)
    out["cost"] = comps.sum(axis=1)
    out["net"] = out["gross"] - out["cost"]
    out["equity"] = (1.0 + out["net"]).cumprod()
    return out


def cost_components(pos, model, periods_per_year, daily_vol=None):
    """Per-bar costs as fractions of equity, one column per term of the net-return equation.

    pos: position held over each bar (already lagged). daily_vol: optional Series of daily
    return volatility known at each bar, needed for market impact.
    """
    traded = pos.diff().abs().fillna(pos.abs())
    fees = traded * model.fee_bps / 1e4
    spread = traded * (model.half_spread_bps + model.slippage_bps) / 1e4
    if model.impact_coef and model.order_to_adv and daily_vol is not None:
        vol = daily_vol.reindex(pos.index).ffill().fillna(0.0)
        impact = traded * model.impact_coef * vol * np.sqrt(model.order_to_adv)
    else:
        impact = pd.Series(0.0, index=pos.index)
    other = (pos.clip(upper=0.0).abs() * model.borrow_bps_annual
             + pos.abs() * model.holding_bps_annual) / 1e4 / periods_per_year
    return pd.DataFrame({"fees": fees, "spread_slippage": spread, "impact": impact, "other": other})
