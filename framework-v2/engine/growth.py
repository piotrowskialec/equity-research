"""Growth companies: value from free cash flow after stock pay.

Each scenario sets revenue growth (year 1 and year 3), the FCF margin reached in year 3,
the EV / FCF multiple the market pays in year 3, and yearly share-count change.
Price in year t = (FCF_t x multiple_t - net debt_t) / shares_t, where net debt falls by the FCF
the company keeps each year (interest earned on that cash is ignored: a small understatement).
Optional "dividend_payout_of_fcf" (default 0): share of each year's FCF paid as dividends,
added to the return as cash (not reinvested). Added 2026-11-24 for dividend payers (TROW).
"""
from .common import HORIZON, interp


def implied_growth(ev, fcf0, rate, terminal=0.03, years=10):
    """FCF growth per year for 10 years that today's EV assumes, at a given required return."""
    def value(g):
        v, f = 0.0, fcf0
        for t in range(1, years + 1):
            f *= 1 + g
            v += f / (1 + rate) ** t
        return v + f * (1 + terminal) / (rate - terminal) / (1 + rate) ** years

    lo, hi = -0.5, 1.5
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if value(mid) < ev else (lo, mid)
    return mid


def project(c):
    """Returns (scenarios for summarize, year-by-year rows)."""
    price, shares = c["price"], c["shares_mn"]
    net_debt = c.get("net_debt_mn", 0.0)
    rev0, fcf0 = c["revenue0_mn"], c["fcf0_mn"]
    if rev0 <= 0:
        raise ValueError("growth model needs positive revenue")
    ev = price * shares + net_debt
    margin0, mult0 = fcf0 / rev0, (ev / fcf0 if fcf0 > 0 else None)

    scenarios, rows = {}, []
    for name, s in c["scenarios"].items():
        rev, sh, nd, divs = rev0, shares, net_debt, 0.0
        payout = s.get("dividend_payout_of_fcf", c.get("dividend_payout_of_fcf", 0.0))
        sc = s.get("share_change", 0.0)
        for t in range(1, HORIZON + 1):
            rev *= 1 + interp(s["growth_y1"], s["growth_y3"], t, 1, HORIZON)
            margin = interp(margin0, s["margin_y3"], t, 0, HORIZON)
            # Cash-burning companies have no meaningful starting multiple: use the end multiple.
            mult = interp(mult0, s["multiple_y3"], t, 0, HORIZON) if mult0 else s["multiple_y3"]
            fcf = rev * margin
            # Cash: the year's FCF is kept unless paid out (a loss year burns cash).
            div_ps = max(fcf, 0.0) * payout / sh
            nd += div_ps * sh - fcf
            divs += div_ps
            # Buybacks (share_change < 0) and issuance (> 0) happen at that year's modelled price:
            # buybacks spend cash, issuance brings it in. Stock pay is already a cost in FCF, so
            # dilution from it is not charged twice. Fixed 2026-11-25: before, kept cash was
            # ignored and buybacks were free. See docs/lessons-learned.md.
            # Negative FCF times a multiple is not a value: count the operations at zero and
            # flag it (see warnings). Cash already burned is still subtracted through net debt.
            ops = max(fcf * mult, 0.0)
            px = (ops - nd) / sh
            if sc and px > 0:
                nd -= sc * sh * px
                sh *= 1 + sc
                px = (ops - nd) / sh
            rows.append({"scenario": name, "year": t, "revenue_mn": round(rev, 1),
                         "fcf_margin": round(margin, 4), "fcf_mn": round(fcf, 1),
                         "multiple": round(mult, 2), "net_debt_mn": round(nd, 1),
                         "shares_mn": round(sh, 2), "dividend": round(div_ps, 2), "price": round(px, 2)})
        scenarios[name] = {"prob": s["prob"], "price": px, "divs": divs}
    return scenarios, rows


def needed_for_return(c, target, scenario="Expected", key="margin_y3", lo=0.0, hi=1.0):
    """The value of one scenario input (margin_y3 or multiple_y3) at which that scenario alone
    returns `target` a year, holding everything else fixed. None if not reachable in [lo, hi].
    Added 2026-11-25 after the MSFT run, where this was worked out by hand."""
    def ret(x):
        d = {**c, "scenarios": {scenario: {**c["scenarios"][scenario], key: x, "prob": 1.0}}}
        s = project(d)[0][scenario]
        total = (s["price"] + s["divs"]) / c["price"]
        return total ** (1 / HORIZON) - 1 if total > 0 else -1.0
    if ret(hi) < target:
        return None
    if ret(lo) >= target:
        return lo
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ret(mid) < target else (lo, mid)
    return hi


def warnings(c, scenarios, rows):
    out = []
    for name in c["scenarios"]:
        last = [r for r in rows if r["scenario"] == name][-1]
        if last["fcf_mn"] <= 0:
            out.append(f"CRITICAL: {name}: FCF is not positive in year 3, so an FCF multiple can't value it; "
                       "operations counted at zero. Use a sales-based check or the biotech model.")
    if c["fcf0_mn"] <= 0:
        out.append("Starting FCF is not positive: the 'growth the price assumes' check is skipped.")
    return out
