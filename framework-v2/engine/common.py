"""Shared maths for every company type: turn scenarios into one answer, then one decision.

A scenario is (probability, price at the horizon, dividends paid per share over the horizon).
Settings come from config/framework.yaml, the single source for targets and limits.
"""
import math
import os
import re
from datetime import date, datetime

import yaml

try:
    from zoneinfo import ZoneInfo
    NY = ZoneInfo("America/New_York")
except Exception:  # no tz database: fall back to the container date (UTC)
    NY = None

HORIZON = 3  # years
CONFIG_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config", "framework.yaml")


def ny_today():
    """Today's date in New York, where our markets are. The container clock is UTC, so after 7pm
    New York (8pm in summer) date.today() is already tomorrow (rule 45). Added 2026-11-28."""
    if NY is None:
        return date.today()
    return datetime.now(NY).date()


def load_config(path=CONFIG_PATH):
    with open(path) as fh:
        cfg = yaml.safe_load(fh)
    if cfg["investor"]["horizon_years"] != HORIZON:
        raise ValueError("config horizon_years and engine HORIZON disagree")
    return cfg


def validate_scenarios(scenarios):
    for k, s in scenarios.items():
        if not 0 <= s["prob"] <= 1:
            raise ValueError(f"scenario {k!r} has probability {s['prob']}, outside 0-1")
    total_p = sum(s["prob"] for s in scenarios.values())
    if abs(total_p - 1) > 1e-6:
        raise ValueError(f"scenario probabilities sum to {total_p:.4f}, not 1")


def summarize(price_now, scenarios, years=HORIZON, buy_return=0.15, trim_return=0.05):
    """Expected return, worst case, and the buy / trim prices.

    scenarios: {name: {"prob": p, "price": price at horizon, "divs": dividends per share}}
    buy_return / trim_return: required annual return to buy / below which to trim.
    """
    validate_scenarios(scenarios)
    if price_now <= 0:
        raise ValueError("price must be positive")

    # Value at the horizon per scenario: price plus dividends (dividends counted at the horizon,
    # not reinvested: a small understatement). A share can't be worth less than zero.
    end = {k: max(s["price"], 0.0) + s.get("divs", 0.0) for k, s in scenarios.items()}
    expected_end = sum(scenarios[k]["prob"] * v for k, v in end.items())

    # Average of log returns: penalizes big losses (what compounding actually feels).
    log_mean = sum(scenarios[k]["prob"] * math.log(max(v, 1e-9) / price_now) for k, v in end.items())

    worst = min(end, key=end.get)
    return {
        "expected_value_at_horizon": expected_end,
        # Price-free summaries used for the buy window: the compounded return at price p is
        # (geometric_mean_end / p) ** (1/years) - 1, and the worst case is worst_end / p - 1.
        "geometric_mean_end": math.exp(sum(scenarios[k]["prob"] * math.log(max(v, 1e-9)) for k, v in end.items())),
        "worst_end": end[worst],
        "expected_return_per_year": (expected_end / price_now) ** (1 / years) - 1,
        "compounded_return_per_year": math.exp(log_mean / years) - 1,
        "worst_scenario": worst,
        "worst_total_return": end[worst] / price_now - 1,
        "chance_of_loss": sum(scenarios[k]["prob"] for k, v in end.items() if v < price_now),
        "buy_below": expected_end / (1 + buy_return) ** years,
        "trim_above": expected_end / (1 + trim_return) ** years,
        "per_scenario_return_per_year": {
            k: (max(v, 1e-9) / price_now) ** (1 / years) - 1 for k, v in end.items()
        },
    }


def history_years(c):
    """Years of price history behind worst_drawdown_2y, or None if drawdown_since is missing or bad."""
    try:
        return (date.fromisoformat(c["price_date"]) - date.fromisoformat(c["drawdown_since"])).days / 365.25
    except (KeyError, TypeError, ValueError):
        return None


def _history_gate(c, result, t):
    """(passed, reason) for gate 4: bad case vs the real worst fall, on enough history."""
    dd = c.get("worst_drawdown_2y")
    if dd is None:
        return False, "MISSING worst_drawdown_2y in model.json"
    need = t.get("drawdown_history_years", 5)
    yrs = history_years(c)
    if yrs is None:
        return False, "MISSING or bad drawdown_since (first close behind worst_drawdown_2y)"
    listed = c.get("listed_on")
    young = False
    if listed:
        try:
            young = (date.fromisoformat(c["drawdown_since"]) - date.fromisoformat(listed)).days <= 31
        except (TypeError, ValueError):
            return False, "bad listed_on date"
    if yrs < need - 0.02 and not young:
        return False, (f"drawdown measured on {yrs:.1f} years of prices (since {c['drawdown_since']}); "
                       f"need {need} or since listing")
    ok = result["worst_total_return"] <= dd + 1e-9
    return ok, (f"bad case {result['worst_total_return']:.0%} vs real worst 2-year drawdown {dd:.0%} "
                f"({yrs:.1f} years of prices)")


# ------------------------------------------------------------------------------------------ v2.1 Gate 4
# The legacy Gate 4 measures the Bad case's loss from the price being rated against the real worst 2-year fall, so a
# stock that has already fallen fails more as it gets cheaper (SBC, 2026-12-01: it had to rally to $9.29 to pass).
# v2.1 (user brief 2026-12-02) replaces it, for every model that carries a "historical_trough" block, with a stress
# floor that does not move with the price: the Bad case must reach the stock's real trough, in dollars (adjusted for
# the change in net cash per share since then) or as a multiple. A separate loss-budget gate keeps the history's
# lesson in the sizing. Models without the block keep the legacy gate unchanged (backward compatible: no rating of a
# legacy report moves until its model is migrated on evidence).
MULTIPLE_KEY = {"growth": "multiple_y3", "financial": "price_to_book_y3", "real_asset": "price_to_affo_y3"}
MULTIPLE_BASIS = {"growth": "EV / FCF after stock pay", "financial": "P / TBV", "real_asset": "P / AFFO"}


def _basis(text):
    return re.sub(r"[^a-z]", "", str(text).lower())


def uses_floor_gate(c):
    """True when the model opts into the v2.1 dollar / multiple floor (a "historical_trough" block)."""
    return isinstance(c.get("historical_trough"), dict)


def max_size_for(c, cfg):
    """The engine's size limit: 5%, 2% single-event, capped at 2% for the Small-Cap Tier, and lowered further by an
    optional model "size_cap" (user decision 2026-12-02: a volatile name that fails the loss budget at its normal size
    is sized down, to 2-3%, never given a looser budget). A size_cap needs a "size_cap_reason" and can only lower the
    limit."""
    lim = cfg["limits"]
    single = bool(c.get("single_event", c["type"] == "biotech"))
    size = lim["max_per_single_event_company"] if single else lim["max_per_company"]
    if c.get("small_cap", False):
        size = min(size, lim.get("max_per_small_cap_company", size))
    cap = c.get("size_cap")
    if cap is not None:
        if not 0 < cap <= size:
            raise ValueError(f"size_cap {cap} must be above 0 and at most the engine's limit {size}")
        if not c.get("size_cap_reason"):
            raise ValueError("size_cap needs a size_cap_reason")
        size = cap
    return size


def trough_floor(c, result, t):
    """v2.1 Gate 4. (passed, reason, detail): the Bad case's year-3 value (price + dividends) at or below the
    historical trough x (1 + trough_tolerance), the trough adjusted for the change in net cash per share since then;
    or the Bad case's year-3 multiple at or below the trough multiple, when both are on the model's own basis."""
    tr = c["historical_trough"]
    try:
        trough, when = float(tr["price"]), date.fromisoformat(tr["date"]).isoformat()
    except (KeyError, TypeError, ValueError):
        return False, "bad historical_trough: it needs a price and a YYYY-MM-DD date", {}
    tol = t.get("trough_tolerance", 0.05)
    adj, cash_note = trough, ""
    ncps = tr.get("net_cash_per_share")
    if ncps is not None and c.get("net_debt_mn") is not None and c.get("shares_mn"):
        now = -c["net_debt_mn"] / c["shares_mn"]
        adj = trough + (now - float(ncps))
        cash_note = f" + net cash per share {now - float(ncps):+.2f} since then ({float(ncps):.2f} -> {now:.2f})"
    threshold = adj * (1 + tol)
    bad, worst = result["worst_end"], result["worst_scenario"]
    price_ok = bad <= threshold + 1e-9
    detail = {"trough": trough, "date": when, "adjusted_trough": adj, "threshold": threshold, "bad_value": bad,
              "price_ok": price_ok, "multiple_ok": None}
    mult_txt = "multiple path n/a (no trough multiple)"
    tm, key = tr.get("ev_multiple"), MULTIPLE_KEY.get(c["type"])
    if tm is not None and key and worst in c.get("scenarios", {}):
        bad_m = c["scenarios"][worst][key]
        if _basis(tr.get("multiple_basis", "")) == _basis(MULTIPLE_BASIS[c["type"]]):
            detail["multiple_ok"] = bad_m <= float(tm) + 1e-9
            mult_txt = (f"multiple path: Bad {bad_m:g}x vs trough {float(tm):g}x "
                        f"({'pass' if detail['multiple_ok'] else 'fail'})")
        else:
            mult_txt = (f"multiple path n/a (trough {float(tm):g}x is {tr.get('multiple_basis', 'basis not given')}, "
                        f"the model's is {MULTIPLE_BASIS[c['type']]})")
    ok = price_ok or bool(detail["multiple_ok"])
    reason = (f"v2.1 floor: Bad case {bad:.2f} at year 3 vs trough {trough:.2f} ({when}){cash_note} x {1 + tol:.2f} = "
              f"{threshold:.2f} ({'pass' if price_ok else 'fail'}); {mult_txt}")
    return ok, reason, detail


def loss_budget(c, result, cfg, max_size=None):
    """(passed, reason): the size limit times the Bad case's loss from the price stays inside the single-name loss
    budget (limits.max_single_name_loss). v2.1 models only."""
    budget = cfg["limits"].get("max_single_name_loss")
    size = max_size if max_size is not None else max_size_for(c, cfg)
    loss = size * result["worst_total_return"]
    if budget is None:
        return False, "MISSING limits.max_single_name_loss in config/framework.yaml"
    ok = -loss <= budget + 1e-12
    why = (f"size {size:.0%} x Bad case {result['worst_total_return']:.0%} = {loss:.2%} of the portfolio vs budget "
           f"-{budget:.1%}")
    if not ok and result["worst_total_return"] < 0:
        why += (f"; fits the budget at a size of {budget / -result['worst_total_return']:.1%} or less (size_cap; "
                "never a looser budget)")
    return ok, why


def buy_window(c, result, cfg, years=HORIZON):
    """The prices at which the three price-dependent gates pass together, at these scenario values.

    high: the lower of buy-below (gate 2) and the highest price that still compounds at the floor (gate 3);
    low: the lowest price at which the Bad case is still at least as bad as the real drawdown (gate 4:
    worst_end / low - 1 = worst_drawdown_2y). Below `low` the Bad case would have to be rebuilt.
    Added 2026-11-26: AII and NMIH showed "near buy level" although no price could pass every gate.
    Scenario values move a little with price (buybacks at market price), so re-run at the price.
    The "no window" text also gives the Bad case's fall at the top of the return range, so a report
    can quote it from the engine (added 2026-11-26: the NMIH report computed "-32%" by hand).
    """
    t = cfg["targets"]
    high = min(result["buy_below"],
               result["geometric_mean_end"] / (1 + t["min_compounded_return_per_year"]) ** years)
    if uses_floor_gate(c):
        # v2.1: the floor does not move with the price, so there is no lower bound; the loss budget caps the top.
        ok, why, d = trough_floor(c, result, t)
        if not ok:
            return {"low": None, "high": high, "exists": False,
                    "why": (f"no price passes every price gate: the Bad case ({result['worst_end']:.2f}) never "
                            f"reaches the trough floor ({d.get('threshold', float('nan')):.2f}) and the floor does "
                            "not move with the price; rebuild the Bad case on evidence or accept WATCH")}
        size, budget = max_size_for(c, cfg), cfg["limits"].get("max_single_name_loss")
        cap_note = ""
        if budget is not None and budget < size:
            cap = result["worst_end"] / (1 - budget / size)
            if cap < high:
                high, cap_note = cap, f" (capped by the {budget:.1%} loss budget at a {size:.0%} size)"
        if high <= 0:
            return {"low": None, "high": high, "exists": False, "why": "no positive price passes the return gates"}
        return {"low": None, "high": high, "exists": True,
                "why": (f"a price at or below {high:.2f} passes the price gates{cap_note} (other gates permitting); "
                        "the v2.1 Bad-case floor holds at any price")}
    dd = c.get("worst_drawdown_2y")
    if dd is None or dd <= -1:
        return {"low": None, "high": high, "exists": False, "why": "MISSING worst_drawdown_2y"}
    low = result["worst_end"] / (1 + dd)
    if low > high:
        fall_at_high = result["worst_end"] / high - 1
        return {"low": low, "high": high, "exists": False,
                "why": (f"no price passes every price gate: the Bad case is as bad as the real drawdown only at "
                        f"{low:.2f} or above, but the return gates need {high:.2f} or below "
                        f"(at {high:.2f} the Bad case is a {fall_at_high:.0%} fall vs the real {dd:.0%}); "
                        "rebuild the Bad case or accept WATCH")}
    return {"low": low, "high": high, "exists": True,
            "why": f"a price from {low:.2f} to {high:.2f} passes the price gates (other gates permitting)"}


def window_text(w, sep="–"):
    """A buy window as text: "19.58–20.57", or "≤ 4.70" when it has no floor (v2.1 models), or "none"."""
    if not w.get("exists"):
        return "none"
    if w.get("low") is None:
        return f"≤ {w['high']:.2f}"
    return f"{w['low']:.2f}{sep}{w['high']:.2f}"


def decide(c, result, warnings, cfg, today=None):
    """BUY only if every gate passes; otherwise WATCH, with the reasons.

    Gates (all from config/framework.yaml):
      1. price is dated and no older than out_of_date_days
      2. price at or below buy-below (expected return >= buy_return_per_year)
      3. compounded return >= min_compounded_return_per_year (blocks long-shot bets whose
         average looks good only because of a rare big win)
      4. the bad case is at least as bad as the stock's real worst 2-year drawdown, measured on
         at least drawdown_history_years of prices (model field "drawdown_since": first close used;
         "listed_on" for younger stocks). Added 2026-11-25: three models used 2 years only and
         understated the real fall (ACGL, AX, NMIH).
         v2.1 (2026-12-02), for models with a "historical_trough" block: the Bad case's year-3 value is at or
         below the real trough x (1 + trough_tolerance), adjusted for net cash per share since then, or its
         multiple is at or below the trough multiple on the same basis (trough_floor); plus
      4b. "worst case within the loss budget": size limit x Bad-case loss <= limits.max_single_name_loss.
      5. no critical model warning
      6. no analyst hold (model field "hold_reason", e.g. a sum-of-parts check still to do)
      7. an event within 30 days of the price date has its options-implied move recorded
         (model fields "next_event_date" and "implied_move"); an event dated before the price
         date fails: its outcome must be recorded and the next event dated (added 2026-11-28:
         a past event with a stale implied_move used to pass)
    Also returns the size limit (capped for "small_cap": true models) and what the worst case would cost the
    portfolio.
    """
    t = cfg["targets"]
    today = today or ny_today()  # New York date, not UTC (fixed 2026-11-28)
    if isinstance(today, str):  # fixed 2026-11-25: a string silently failed the freshness gate
        today = date.fromisoformat(today)
    gates = []

    pd = c.get("price_date")
    try:
        age = (today - date.fromisoformat(pd)).days
        gates.append(("price fresh", age <= t["out_of_date_days"], f"price dated {pd}, {age} days old"))
    except (TypeError, ValueError):
        gates.append(("price fresh", False, "MISSING or bad price_date"))

    gates.append(("price at or below buy-below", c["price"] <= result["buy_below"],
                  f"price {c['price']:.2f} vs buy-below {result['buy_below']:.2f} "
                  f"(expected {result['expected_return_per_year']:.1%}/yr vs {t['buy_return_per_year']:.0%})"))

    gates.append(("compounded return high enough",
                  result["compounded_return_per_year"] >= t["min_compounded_return_per_year"],
                  f"compounded {result['compounded_return_per_year']:.1%}/yr vs "
                  f"{t['min_compounded_return_per_year']:.0%} floor"))

    if uses_floor_gate(c):
        ok, why, _ = trough_floor(c, result, t)
        gates.append(("bad case at least as bad as history", ok, why))
        gates.append(("worst case within the loss budget",) + loss_budget(c, result, cfg))
    else:
        gates.append(("bad case at least as bad as history",) + _history_gate(c, result, t))

    hold = c.get("hold_reason")
    gates.append(("no analyst hold", not hold, hold or "none"))

    ev = c.get("next_event_date")
    try:
        days_to_event = (date.fromisoformat(ev) - date.fromisoformat(pd)).days
        if days_to_event < 0:
            gates.append(("implied move known before a near event", False,
                          f"event {ev} already passed ({-days_to_event} days before price_date); "
                          "record outcome and update next_event_date"))
        elif days_to_event <= 30 and c.get("implied_move") is None:
            gates.append(("implied move known before a near event", False,
                          f"event {ev} is {days_to_event} days after the price date; implied_move MISSING"))
        else:
            gates.append(("implied move known before a near event", True,
                          f"event {ev}, {days_to_event} days out"
                          + (f", implied move {c['implied_move']:.1%}" if c.get("implied_move") is not None else "")))
    except (TypeError, ValueError):
        gates.append(("implied move known before a near event", False, "MISSING or bad next_event_date"))

    critical = [w for w in warnings if w.startswith("CRITICAL")]
    gates.append(("no critical model warning", not critical, "; ".join(critical) or "none"))

    single = bool(c.get("single_event", c["type"] == "biotech"))
    # Small-Cap Discrepancy Tier (added 2026-11-28): a model with "small_cap": true ($200M-$500M market value,
    # $1M-$5M average daily trading) is capped at max_per_small_cap_company. Omitted means False, so no existing
    # model's size changes. It changes no gate.
    small = bool(c.get("small_cap", False))
    max_size = max_size_for(c, cfg)
    rating = "BUY" if all(ok for _, ok, _ in gates) else "WATCH"
    return {"rating": rating, "gates": gates, "single_event": single, "small_cap": small, "max_size": max_size,
            "size_cap": c.get("size_cap") is not None,
            "portfolio_loss_at_worst": max_size * result["worst_total_return"],
            "buy_window": buy_window(c, result, cfg)}


def interp(a, b, t, t0, t1):
    """Straight line from a at t0 to b at t1."""
    if t1 == t0:
        return b
    return a + (b - a) * (t - t0) / (t1 - t0)
