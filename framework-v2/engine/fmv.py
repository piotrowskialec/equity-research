"""Present-day fair market value (FMV_0) and a 5-year owner-earnings DCF cross-check. v2.1, added 2026-12-02.

Growth-type models (`"type": "growth"`) that carry an `"fmv_config"` block only. Every other model gets None, so
legacy models run exactly as before. The engine's decision (gates, buy-below, trim-above) does not use FMV_0: it is a
cross-check printed next to the decision, with its own margin of safety and FMV buy-below.

Waterfall, per scenario ($M unless per share):
  1. Year-3 operating EV = w x EBIT_3 x EV/EBIT + (1 - w) x FCF_3 x EV/FCF.
     FCF_3 is the engine's year-3 FCF; EBIT_3 = revenue_3 x the scenario's `ebit_margin_y3` (fmv_config.scenarios);
     EV/FCF = the scenario's `multiple_y3`; EV/EBIT = the scenario's `ev_ebit_y3` if given, else multiple_y3 x
     (1 - tax_rate) (the same multiple on after-tax operating profit: earnings basis next to cash basis).
     w = `ebit_weight` (default 0.5).
  2. + PV of the three years' FCF, each discounted at Ke. FCF is before buybacks (buybacks at fair value are neutral).
  3. + haircutted net cash today = (cash + other_cash) x (1 - cash_haircut) - debt - other_claims.
  4. - the contingent-liability reserve (base), except in scenarios listed in `skip_scenarios` (their margin
     already carries the cost: no double count).
  5. Equity today E0 = EV_3 / (1 + Ke)^3 + PV(FCF) + net cash - reserve; FMV_0 = E0 / shares today.
  6. Conditional treasury-stock-method (TSM) warrant dilution: when the scenario's projected year-3 price (or a Monte
     Carlo path's simulated one) is above the strike, the warrants are exercised at year 3:
     FMV_0 = (E0 + strike x W / (1 + Ke)^3) / (shares + W).
  Ke = rf + beta x ERP + small_cap_premium + governance_spread_bps / 10,000.

Outputs: FMV_0 per scenario, the Deterministic Base (the "Expected" scenario), the scenario-weighted FMV_0, margin of
safety = 1 - price / FMV_0, FMV buy-below = FMV_0 x ((1 + Ke) / (1 + hurdle))^3 (the price that still earns the
hurdle if value compounds at Ke), cash-haircut sensitivity (cash_haircut_sensitivity, e.g. 0% / 40% / 60%),
contingent-liability sensitivity (base / bear / P95) and a Ke sensitivity.

5-year owner-earnings DCF (cross-check, per scenario):
  years 1-3: the engine's FCF;
  years 4-5: NOPAT grows at g_t, fading linearly from the scenario's growth_y3 to terminal_growth by year 5, and ROIC
             fades linearly from roic_now to sector_median_roic; owner earnings OE_t = NOPAT_t x (1 - g_t / ROIC_t);
             NOPAT_3 = EBIT_3 x (1 - tax_rate);
  terminal value at year 5 = blend x Gordon [OE_6 / (Ke - g_T), OE_6 = NOPAT_5 x (1 + g_T) x (1 - g_T / median ROIC)]
                           + (1 - blend) x exit multiple [OE_5 x multiple_y3];
  equity = discounted OE + discounted TV + haircutted net cash - reserve, then the same conditional TSM.
Research only, not advice.
"""
from .common import HORIZON

DCF_YEARS = 5


def ke_of(fc):
    """(Ke, parts) from fmv_config["ke"]."""
    k = fc["ke"]
    parts = {"rf": k["rf"], "beta": k.get("beta", 1.0), "erp": k["erp"],
             "small_cap_premium": k.get("small_cap_premium", 0.0),
             "governance_spread": k.get("governance_spread_bps", 0) / 10_000}
    ke = parts["rf"] + parts["beta"] * parts["erp"] + parts["small_cap_premium"] + parts["governance_spread"]
    return ke, parts


def net_cash(fc, haircut):
    """Haircutted net cash today, $M: (cash + other_cash) x (1 - haircut) - debt - other_claims."""
    return ((fc["cash_mn"] + fc.get("other_cash_mn", 0.0)) * (1 - haircut)
            - fc["debt_mn"] - fc.get("other_claims_mn", 0.0))


def reserve_for(fc, scenario, level="base_mn"):
    cl = fc.get("contingent_liability") or {}
    if scenario in cl.get("skip_scenarios", ()):
        return 0.0
    return float(cl.get(level, 0.0))


def tsm(equity0, shares, warrants, strike, ke, years=HORIZON, exercised=True):
    """Per-share value today, with the warrants exercised at year 3 when `exercised` (treasury stock method)."""
    if not exercised or not warrants:
        return equity0 / shares
    return (equity0 + strike * warrants / (1 + ke) ** years) / (shares + warrants)


def waterfall(fc, *, shares, fcfs, revenue3, multiple3, ebit_margin3, ev_ebit3=None, y3_price, ke,
              haircut, reserve, fx=1.0):
    """One FMV_0 waterfall. fcfs = [FCF_1, FCF_2, FCF_3] ($M); y3_price decides the warrant exercise; fx scales
    every value (a yen business reported in dollars: 1.0 = today's rate)."""
    tax, w = fc["tax_rate"], fc.get("ebit_weight", 0.5)
    ev_ebit = ev_ebit3 if ev_ebit3 is not None else multiple3 * (1 - tax)
    ebit3 = revenue3 * ebit_margin3
    ev3_fcf, ev3_ebit = max(fcfs[-1] * multiple3, 0.0), max(ebit3 * ev_ebit, 0.0)
    ev3 = w * ev3_ebit + (1 - w) * ev3_fcf
    pv_ev3 = ev3 / (1 + ke) ** HORIZON
    pv_fcf = sum(f / (1 + ke) ** t for t, f in enumerate(fcfs, 1))
    cash = net_cash(fc, haircut)
    equity0 = (pv_ev3 + pv_fcf + cash - reserve) * fx
    war = fc.get("warrants") or {}
    exercised = bool(war) and y3_price > war["strike"]
    per_share = tsm(equity0, shares, war.get("count_mn", 0.0), war.get("strike", 0.0), ke, exercised=exercised)
    return {"ebit_y3_mn": ebit3, "ev_ebit_multiple": ev_ebit, "ev3_ebit_mn": ev3_ebit, "ev3_fcf_mn": ev3_fcf,
            "ev3_mn": ev3, "pv_ev3_mn": pv_ev3, "pv_fcf_mn": pv_fcf, "net_cash_mn": cash, "reserve_mn": reserve,
            "equity0_mn": equity0, "warrants_exercised": exercised, "fmv0": per_share,
            "fmv0_undiluted": equity0 / shares}


def owner_earnings_dcf(fc, *, shares, fcfs, revenue3, ebit_margin3, growth_y3, multiple3, y3_price, ke, haircut,
                       reserve):
    """5-year owner-earnings DCF per share (cross-check). Years 1-3 from the engine, years 4-5 faded."""
    d = fc["dcf"]
    tax, g_t, roic0, roic_m = fc["tax_rate"], d["terminal_growth"], d["roic_now"], d["sector_median_roic"]
    blend = d.get("terminal_blend", 0.5)
    if ke <= g_t:
        raise ValueError(f"Ke {ke:.2%} must exceed terminal growth {g_t:.2%}")
    nopat = revenue3 * ebit_margin3 * (1 - tax)
    oe, years = list(fcfs), []
    for t in range(HORIZON + 1, DCF_YEARS + 1):
        frac = (t - HORIZON) / (DCF_YEARS - HORIZON)
        g = growth_y3 + (g_t - growth_y3) * frac
        roic = roic0 + (roic_m - roic0) * frac
        nopat *= 1 + g
        oe.append(nopat * (1 - g / roic))
        years.append({"year": t, "growth": g, "roic": roic, "nopat_mn": nopat, "owner_earnings_mn": oe[-1]})
    gordon = nopat * (1 + g_t) * (1 - g_t / roic_m) / (ke - g_t)
    exit_tv = max(oe[-1] * multiple3, 0.0)
    tv = blend * gordon + (1 - blend) * exit_tv
    pv_oe = sum(x / (1 + ke) ** t for t, x in enumerate(oe, 1))
    pv_tv = tv / (1 + ke) ** DCF_YEARS
    equity0 = pv_oe + pv_tv + net_cash(fc, haircut) - reserve
    war = fc.get("warrants") or {}
    exercised = bool(war) and y3_price > war["strike"]
    return {"fade": years, "tv_gordon_mn": gordon, "tv_exit_mn": exit_tv, "tv_mn": tv, "pv_owner_earnings_mn": pv_oe,
            "pv_tv_mn": pv_tv, "equity0_mn": equity0, "warrants_exercised": exercised,
            "value": tsm(equity0, shares, war.get("count_mn", 0.0), war.get("strike", 0.0), ke, exercised=exercised)}


def _scenario_inputs(c, rows, name):
    yr = [r for r in rows if r["scenario"] == name]
    s = c["scenarios"][name]
    return {"fcfs": [r["fcf_mn"] for r in yr], "revenue3": yr[-1]["revenue_mn"], "multiple3": s["multiple_y3"],
            "growth_y3": s["growth_y3"]}


def evaluate(c, scenarios, rows, result, cfg):
    """FMV_0 block for the engine result, or None for a model without fmv_config (legacy fallback)."""
    fc = c.get("fmv_config")
    if not fc or c.get("type") != "growth":
        return None
    ke, parts = ke_of(fc)
    hurdle = cfg["targets"]["buy_return_per_year"]
    shares, price = c["shares_mn"], c["price"]
    base_cut = fc["cash_haircut"]
    out = {"ke": ke, "ke_parts": parts, "cash_haircut": base_cut, "scenarios": {}, "dcf": {}}

    def one(name, haircut=base_cut, level="base_mn", k=ke):
        x = _scenario_inputs(c, rows, name)
        sfc = fc["scenarios"][name]
        return waterfall(fc, shares=shares, fcfs=x["fcfs"], revenue3=x["revenue3"], multiple3=x["multiple3"],
                         ebit_margin3=sfc["ebit_margin_y3"], ev_ebit3=sfc.get("ev_ebit_y3"),
                         y3_price=scenarios[name]["price"], ke=k, haircut=haircut,
                         reserve=reserve_for(fc, name, level))

    def weighted(fn):
        return sum(scenarios[n]["prob"] * fn(n) for n in c["scenarios"])

    for name in c["scenarios"]:
        out["scenarios"][name] = one(name)
        x = _scenario_inputs(c, rows, name)
        out["dcf"][name] = owner_earnings_dcf(
            fc, shares=shares, fcfs=x["fcfs"], revenue3=x["revenue3"],
            ebit_margin3=fc["scenarios"][name]["ebit_margin_y3"], growth_y3=x["growth_y3"], multiple3=x["multiple3"],
            y3_price=scenarios[name]["price"], ke=ke, haircut=base_cut, reserve=reserve_for(fc, name))
    base = fc.get("base_scenario", "Expected")
    fmv_base = out["scenarios"][base]["fmv0"]
    fmv_w = weighted(lambda n: out["scenarios"][n]["fmv0"])
    factor = ((1 + ke) / (1 + hurdle)) ** HORIZON
    out.update({
        "base_scenario": base, "fmv0_base": fmv_base, "fmv0_weighted": fmv_w,
        "margin_of_safety_base": 1 - price / fmv_base, "margin_of_safety_weighted": 1 - price / fmv_w,
        "buy_below_base": fmv_base * factor, "buy_below_weighted": fmv_w * factor, "buy_below_factor": factor,
        "haircut_sensitivity": {f"{h:.2f}": {"base": one(base, haircut=h)["fmv0"],
                                             "weighted": weighted(lambda n, h=h: one(n, haircut=h)["fmv0"])}
                                for h in fc.get("cash_haircut_sensitivity", [base_cut])},
        "contingent_sensitivity": {lvl: {"reserve_mn": float((fc.get("contingent_liability") or {}).get(lvl, 0.0)),
                                         "base": one(base, level=lvl)["fmv0"],
                                         "weighted": weighted(lambda n, lvl=lvl: one(n, level=lvl)["fmv0"])}
                                   for lvl in ("base_mn", "bear_mn", "p95_mn")
                                   if lvl in (fc.get("contingent_liability") or {})},
        "ke_sensitivity": {f"{dk:+.2f}": {"ke": ke + dk, "base": one(base, k=ke + dk)["fmv0"],
                                          "weighted": weighted(lambda n, dk=dk: one(n, k=ke + dk)["fmv0"])}
                           for dk in fc.get("ke_sensitivity", [-0.02, 0.0, 0.02])},
        "dcf_base": out["dcf"][base]["value"],
        "dcf_weighted": weighted(lambda n: out["dcf"][n]["value"]),
    })
    out["dcf_vs_fmv_base"] = out["dcf_base"] / fmv_base - 1
    out["dcf_vs_fmv_weighted"] = out["dcf_weighted"] / fmv_w - 1
    return out


def render(f, price, price_date):
    """Printed lines for the engine output (traced by tools/check_report.py)."""
    p = f["ke_parts"]
    L = ["", f"Present-day fair value (v2.1 FMV_0 waterfall; Ke {f['ke']:.2%} = rf {p['rf']:.2%} + beta "
              f"{p['beta']:.2f} x ERP {p['erp']:.2%} + small-cap {p['small_cap_premium']:.2%} + governance "
              f"{p['governance_spread']:.2%}; cash haircut {f['cash_haircut']:.0%})",
         f"{'Scenario':10s} {'EV3 EBIT':>9s} {'EV3 FCF':>8s} {'EV3':>8s} {'PV EV3':>8s} {'PV FCF':>7s} "
         f"{'Net cash':>9s} {'Reserve':>8s} {'Equity0':>8s} {'TSM':>4s} {'FMV_0':>7s} {'DCF 5y':>7s}"]
    for n, s in f["scenarios"].items():
        L.append(f"{n:10s} {s['ev3_ebit_mn']:9.1f} {s['ev3_fcf_mn']:8.1f} {s['ev3_mn']:8.1f} {s['pv_ev3_mn']:8.1f} "
                 f"{s['pv_fcf_mn']:7.1f} {s['net_cash_mn']:9.2f} {s['reserve_mn']:8.1f} {s['equity0_mn']:8.1f} "
                 f"{'yes' if s['warrants_exercised'] else 'no':>4s} {s['fmv0']:7.2f} {f['dcf'][n]['value']:7.2f}")
    L += [f"FMV_0: deterministic base ({f['base_scenario']}) {f['fmv0_base']:.2f}, scenario-weighted "
          f"{f['fmv0_weighted']:.2f}; margin of safety at {price:.2f} ({price_date}): {f['margin_of_safety_base']:+.1%} "
          f"base, {f['margin_of_safety_weighted']:+.1%} weighted",
          f"FMV buy-below (value compounding at Ke, {f['buy_below_factor']:.4f} x FMV_0): {f['buy_below_base']:.2f} "
          f"base, {f['buy_below_weighted']:.2f} weighted",
          "Cash haircut sensitivity (base / weighted): " + "; ".join(
              f"{float(h):.0%} {v['base']:.2f} / {v['weighted']:.2f}" for h, v in f["haircut_sensitivity"].items())]
    if f["contingent_sensitivity"]:
        L.append("Contingent reserve sensitivity (base / weighted): " + "; ".join(
            f"${v['reserve_mn']:.0f}M {v['base']:.2f} / {v['weighted']:.2f}"
            for v in f["contingent_sensitivity"].values()))
    L.append("Ke sensitivity (base / weighted): " + "; ".join(
        f"{v['ke']:.2%} {v['base']:.2f} / {v['weighted']:.2f}" for v in f["ke_sensitivity"].values()))
    L.append(f"5-year owner-earnings DCF: base {f['dcf_base']:.2f} ({f['dcf_vs_fmv_base']:+.1%} vs FMV_0), weighted "
             f"{f['dcf_weighted']:.2f} ({f['dcf_vs_fmv_weighted']:+.1%})")
    return L
