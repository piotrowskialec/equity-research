"""Unit tests for the desk tooling. Run: python3 -m unittest discover tests"""
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from desk import indicators as ind
from desk import ledger, paper, validation
from desk.backtest import metrics, run
from desk.execution import CostModel, simulate
from desk.risk import overlay


def ohlcv(n=400, seed=1):
    rng = np.random.default_rng(seed)
    idx = pd.bdate_range("2020-01-01", periods=n)
    close = pd.Series(100 * np.exp(np.cumsum(rng.normal(0, 0.01, n))), index=idx)
    open_ = close.shift(1).fillna(close.iloc[0]) * (1 + rng.normal(0, 0.002, n))
    high = pd.concat([open_, close], axis=1).max(axis=1) * (1 + rng.uniform(0, 0.01, n))
    low = pd.concat([open_, close], axis=1).min(axis=1) * (1 - rng.uniform(0, 0.01, n))
    vol = pd.Series(rng.integers(1_000, 5_000, n).astype(float), index=idx)
    return open_, high, low, close, vol


class IndicatorValues(unittest.TestCase):
    def test_moving_averages(self):
        x = pd.Series([1.0, 2, 3, 4, 5])
        self.assertTrue(np.allclose(ind.sma(x, 3).dropna(), [2, 3, 4]))
        self.assertAlmostEqual(ind.wma(x, 3).iloc[2], 14 / 6)

    def test_rsi_extremes(self):
        up, down = pd.Series(np.arange(1.0, 40)), pd.Series(np.arange(40.0, 1, -1))
        self.assertEqual(ind.rsi(up).iloc[-1], 100.0)
        self.assertEqual(ind.rsi(down).iloc[-1], 0.0)

    def test_constant_series(self):
        c = pd.Series(np.full(60, 10.0))
        self.assertTrue(np.allclose(ind.macd(c).dropna(), 0.0))
        bb = ind.bollinger(c).dropna()
        self.assertTrue(np.allclose(bb["upper"], bb["lower"]))

    def test_atr_constant_range(self):
        c = pd.Series(np.full(40, 10.0))
        self.assertAlmostEqual(ind.atr(c + 1, c - 1, c).iloc[-1], 2.0)

    def test_obv(self):
        c = pd.Series([10.0, 11, 10, 10, 12])
        v = pd.Series([100.0, 200, 300, 400, 500])
        self.assertEqual(ind.obv(c, v).tolist(), [0, 200, -100, -100, 400])

    def test_pivots_use_previous_bar(self):
        h, l, c = pd.Series([12.0, 1]), pd.Series([8.0, 1]), pd.Series([10.0, 1])
        p = ind.pivots(h, l, c).iloc[1]
        self.assertEqual((p.p, p.r1, p.s1, p.r2, p.s2), (10, 12, 8, 14, 6))

    def test_oscillator_bounds(self):
        h = pd.Series(np.arange(1.0, 30)); l, c = h - 1, h.copy()
        self.assertAlmostEqual(ind.stochastic(h, l, c, smooth_k=1)["k"].iloc[-1], 100.0)
        self.assertAlmostEqual(ind.williams_r(h, l, c).iloc[-1], 0.0)

    def test_trend_systems_follow_trend(self):
        t = np.r_[np.linspace(100, 150, 80), np.linspace(150, 100, 80)]
        c = pd.Series(t); h, l = c + 1, c - 1
        st = ind.supertrend(h, l, c)
        self.assertEqual(st["direction"].iloc[70], 1.0)
        self.assertEqual(st["direction"].iloc[-1], -1.0)
        sar = ind.psar(h, l)
        self.assertLess(sar["sar"].iloc[70], l.iloc[70])
        self.assertGreater(sar["sar"].iloc[-1], h.iloc[-1])


class IndicatorsAreCausal(unittest.TestCase):
    """The value at bar t must not change when later bars are deleted."""

    def test_all(self):
        o, h, l, c, v = ohlcv()
        fns = {
            "sma": lambda o, h, l, c, v: ind.sma(c, 20), "ema": lambda o, h, l, c, v: ind.ema(c, 20),
            "hma": lambda o, h, l, c, v: ind.hma(c, 16), "kama": lambda o, h, l, c, v: ind.kama(c),
            "rsi": lambda o, h, l, c, v: ind.rsi(c), "macd": lambda o, h, l, c, v: ind.macd(c),
            "stoch": lambda o, h, l, c, v: ind.stochastic(h, l, c), "stochrsi": lambda o, h, l, c, v: ind.stoch_rsi(c),
            "cci": lambda o, h, l, c, v: ind.cci(h, l, c), "adx": lambda o, h, l, c, v: ind.adx(h, l, c),
            "boll": lambda o, h, l, c, v: ind.bollinger(c), "kelt": lambda o, h, l, c, v: ind.keltner(h, l, c),
            "donch": lambda o, h, l, c, v: ind.donchian(h, l), "squeeze": lambda o, h, l, c, v: ind.squeeze(h, l, c).astype(float),
            "st": lambda o, h, l, c, v: ind.supertrend(h, l, c), "psar": lambda o, h, l, c, v: ind.psar(h, l),
            "ichi": lambda o, h, l, c, v: ind.ichimoku(h, l, c), "ha": lambda o, h, l, c, v: ind.heikin_ashi(o, h, l, c),
            "mfi": lambda o, h, l, c, v: ind.mfi(h, l, c, v), "cmf": lambda o, h, l, c, v: ind.cmf(h, l, c, v),
            "vwap": lambda o, h, l, c, v: ind.vwap(h, l, c, v, n=20), "slope": lambda o, h, l, c, v: ind.linreg_slope(c),
            "gk": lambda o, h, l, c, v: ind.garman_klass_vol(o, h, l, c),
        }
        for name, fn in fns.items():
            full = pd.DataFrame(fn(o, h, l, c, v))
            for t in (150, 260, 399):
                part = pd.DataFrame(fn(o.iloc[:t + 1], h.iloc[:t + 1], l.iloc[:t + 1], c.iloc[:t + 1], v.iloc[:t + 1]))
                a, b = full.iloc[t].to_numpy(float), part.iloc[-1].to_numpy(float)
                self.assertTrue(np.allclose(a, b, equal_nan=True), f"{name} looks ahead at bar {t}")


class Engine(unittest.TestCase):
    def test_no_look_ahead(self):
        _, _, _, c, _ = ohlcv(2000)
        same_bar = np.sign(c.pct_change()).fillna(0)
        self.assertLess(abs(metrics(run(c, same_bar, 0)["net"], 252)["sharpe"]), 1.0)

    def test_net_equals_gross_minus_costs(self):
        _, _, _, c, _ = ohlcv()
        sig = (c > ind.sma(c, 20)).astype(float)
        bt = simulate(c, sig, CostModel(fee_bps=1, half_spread_bps=2, slippage_bps=3, holding_bps_annual=10), 252)
        comps = bt[["fees", "spread_slippage", "impact", "other"]].sum(axis=1)
        self.assertTrue(np.allclose(bt["net"], bt["gross"] - comps))

    def test_round_trip_cost(self):
        c = pd.Series(100.0, index=pd.bdate_range("2021-01-01", periods=10))
        sig = pd.Series([0, 1, 1, 0, 0, 0, 0, 0, 0, 0], index=c.index, dtype=float)
        bt = simulate(c, sig, CostModel(fee_bps=5, half_spread_bps=0, slippage_bps=0), 252)
        self.assertAlmostEqual(bt["cost"].sum(), 2 * 5 / 1e4)

    def test_overlay_caps_exposure(self):
        _, _, _, c, _ = ohlcv()
        r = c.pct_change().fillna(0)
        exp = overlay(pd.Series(5.0, index=c.index), r, target_vol=0.5, max_gross=1.0)
        self.assertLessEqual(exp.abs().max(), 1.0)


class Validation(unittest.TestCase):
    def test_psr_noise_and_dsr_penalty(self):
        r = pd.Series(np.random.default_rng(3).normal(0.0005, 0.01, 2500))
        psr = validation.probabilistic_sharpe(r)
        d_few = validation.deflated_sharpe(r, 2, 0.02)["dsr"]
        d_many = validation.deflated_sharpe(r, 1000, 0.02)["dsr"]
        self.assertGreater(psr, d_few)
        self.assertGreater(d_few, d_many)

    def test_walk_forward_uses_only_past(self):
        _, _, _, c, _ = ohlcv(1200)
        make = lambda p, n: (p > p.rolling(n).mean()).astype(float)
        wf = validation.walk_forward(c, make, [{"n": 10}, {"n": 50}], CostModel(), 252, train_bars=500, test_bars=200)
        for _, f in wf["folds"].iterrows():
            self.assertLess(f["train_end"], f["test_start"])

    def test_rejects_noise(self):
        _, _, _, c, _ = ohlcv(3000, seed=11)
        make = lambda p, n: (p > p.rolling(n).mean()).astype(float)
        with tempfile.TemporaryDirectory() as d:
            res = validation.evaluate("noise", "noise", "random walk has no edge", c, make,
                                      [{"n": n} for n in (10, 20, 50, 100)], 252, c.index[1500],
                                      CostModel(), ledger_path=Path(d) / "l.jsonl")
            self.assertEqual(res["decision"], "rejected")
            f = ledger.funnel(Path(d) / "l.jsonl")
            self.assertEqual(int(f.loc[f.stage == "configurations tested", "count"].iloc[0]), 4)


class Paper(unittest.TestCase):
    def test_lifecycle(self):
        import json
        with tempfile.TemporaryDirectory() as d:
            plans, book = Path(d) / "p.json", Path(d) / "b.csv"
            plans.write_text(json.dumps([{"id": "a", "asset": "XLE", "direction": "long", "entry_low": 64,
                                          "entry_high": 66, "stop": 60, "t1": 74, "t2": 78, "status": "active"}]))
            paper.add_plans(plans, book)
            paper.update({"XLE": 65.0}, "2026-10-14T15:00Z", CostModel(0, 0, 0), book)
            b = paper.update({"XLE": 59.0}, "2026-10-15T15:00Z", CostModel(0, 0, 0), book)
            self.assertEqual(b.loc[0, "status"], "closed")
            self.assertAlmostEqual(b.loc[0, "r_multiple"], -1.2)


if __name__ == "__main__":
    unittest.main()


class BackOffice(unittest.TestCase):
    def test_books_balance_and_reconcile(self):
        from desk import accounting, variance
        book = pd.DataFrame([
            {"id": "a", "asset": "SPY", "direction": "long", "status": "closed", "units": 10, "entry_price": 101.0,
             "opened_at": "2026-10-14T15:00Z", "exit_price": 109.0, "closed_at": "2026-10-20T15:00Z", "exit_reason": "target 2",
             "r_multiple": 1.5, "last_price": float("nan"), "last_marked_at": ""},
            {"id": "b", "asset": "IEF", "direction": "long", "status": "open", "units": 100, "entry_price": 89.2,
             "opened_at": "2026-10-14T15:00Z", "exit_price": float("nan"), "closed_at": "", "exit_reason": "",
             "r_multiple": float("nan"), "last_price": 90.0, "last_marked_at": "2026-10-15T15:00Z"},
            {"id": "c", "asset": "XLE", "direction": "long", "status": "pending", "units": 5, "entry_price": float("nan"),
             "opened_at": "", "exit_price": float("nan"), "closed_at": "", "exit_reason": "", "r_multiple": float("nan"),
             "last_price": float("nan"), "last_marked_at": ""}])
        je = accounting.journal(book, 100_000)
        self.assertAlmostEqual(je.debit.sum(), je.credit.sum(), places=6)
        st = accounting.statements(je)
        self.assertTrue(st["balanced"])
        bridge = variance.pnl_bridge(je)
        self.assertAlmostEqual(bridge.amount.iloc[-1], st["income"]["Net income (loss)"], places=6)
        plans = [{"id": "a", "status": "active"}, {"id": "b", "status": "active"}, {"id": "c", "status": "active"}]
        rec = accounting.reconcile(book, je, plans)
        self.assertFalse((rec.category == "investigate").any())

    def test_forecast_accuracy(self):
        from desk import variance
        acc = variance.forecast_accuracy([1, 2, 3], [2, 2, 4])
        self.assertAlmostEqual(acc["bias"], 2 / 3)
        self.assertAlmostEqual(acc["mae"], 2 / 3)


class PaperGates(unittest.TestCase):
    def test_enter_after_time_stop_and_supersede(self):
        import json
        with tempfile.TemporaryDirectory() as d:
            f1, f2, book = Path(d) / "p1.json", Path(d) / "p2.json", Path(d) / "b.csv"
            base = {"asset": "SPY", "direction": "long", "entry_low": 767.7, "entry_high": 780, "stop": 722,
                    "t1": 887, "t2": 920, "time_stop": "2027-10-13", "status": "active"}
            f1.write_text(json.dumps([{**base, "id": "old"}]))
            paper.add_plans(f1, book)
            f2.write_text(json.dumps([{**base, "id": "new", "entry_high": 777, "supersedes": "old",
                                       "monitor_levels": {"enter_after": "2026-10-14T12:30Z CPI"}}]))
            paper.add_plans(f2, book)
            b = paper.update({"SPY": 776.69}, "2026-10-14T08:00Z", CostModel(0, 0, 0), book)
            self.assertEqual(dict(zip(b.id, b.status)), {"old": "superseded", "new": "pending"})
            b = paper.update({"SPY": 776.69}, "2026-10-14T13:00Z", CostModel(0, 0, 0), book)
            self.assertEqual(b.set_index("id").loc["new", "status"], "open")
            self.assertEqual(paper.summary(book)["plans"], 1)


class OpenBBAdapter(unittest.TestCase):
    """Offline: the pure FCF maths and the DATA MISSING path, no network or openbb needed."""

    def test_fcf_from_cash_flow(self):
        from desk.openbb_source import fcf_from_cash_flow
        df = pd.DataFrame({"period_ending": ["2025-06-30", "2026-06-30"],
                           "net_cash_from_operating_activities": [90e9, 100e9],
                           "purchase_of_plant_property_and_equipment": [-8e9, -10e9],
                           "stock_based_compensation": [5e9, 6e9]})
        r = fcf_from_cash_flow(df)
        self.assertEqual(r["period_ending"], "2026-06-30")
        self.assertEqual((r["fcf"], r["sbc"], r["true_fcf"]), (90e9, 6e9, 84e9))
        df["purchase_of_plant_property_and_equipment"] = [8e9, 10e9]  # positive capex convention
        self.assertEqual(fcf_from_cash_flow(df)["fcf"], 90e9)

    def test_missing_data_is_explicit(self):
        from desk.openbb_source import DataMissing, _call, fcf_from_cash_flow
        with self.assertRaises(DataMissing):
            fcf_from_cash_flow(pd.DataFrame({"period_ending": ["2026-06-30"], "stock_based_compensation": [1.0]}))

        def blocked(_):
            raise RuntimeError("ClientHttpProxyError -> 403, message='Forbidden'")
        import desk.openbb_source as ob
        orig = ob._obb
        ob._obb = lambda: None
        try:
            with self.assertRaisesRegex(DataMissing, r"^DATA MISSING: .*allow www\.sec\.gov"):
                _call("sec", "AAPL cash flow", blocked)
        finally:
            ob._obb = orig
