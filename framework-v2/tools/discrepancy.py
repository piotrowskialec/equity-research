"""Universal discrepancy and asymmetry pre-screen: read-only, no network, deterministic. Research only.

    python3 tools/discrepancy.py watchlist [--prices watchlist/prices/<date>.csv]
    python3 tools/discrepancy.py triage <candidates.csv> [--as-of YYYY-MM-DD] [--rf PCT]

watchlist: the Asymmetry & Discrepancy Matrix for every coverage model, re-priced at the latest close in
  watchlist/prices/ (daily_watch.revalue, so every level is the engine's). The buy-window law it ranks on:
    Gate 2  price <= E[V3] / 1.15^3           (buy-below)
    Gate 4  price >= Bad_V3 / (1 + dd)        (the Bad case at least as bad as the real worst 2-year fall, strict)
  so a window can exist only if  E[V3] / Bad_V3 >= 1.15^3 / (1 + dd)  ("required asymmetry"). Gate 3 (the 5%
  compounded floor) can cap the window lower still; "Window?" and "Gap to window" come from the engine's own
  buy_window, which applies all three. Asymmetry gap = actual / required - 1 (negative: no price can open a
  window until the scenarios change). Ranked by that gap, best first.

triage: a 0-100 Discrepancy Score for candidates from any of the 8 facets (A-H), one CSV row each, so a
  Discovery Hunt ends with a ranked, tagged list and nothing is dropped silently. Columns (blank = not measured):
    ticker, facet (A-H), model_type (growth | compounder | financial | cyclical | real_assets | biotech |
    special_situation; blank = the facet's default, required for H), market_cap_mn, adv_20d_mn,
    drawdown_5y (worst 2-year fall over 5 years, e.g. -0.35), ev_mn, fcf_after_sbc_ttm_mn,
    fcf_after_sbc_5y_avg_mn, ttm_revenue_growth, ttm_margin, median_margin_5y, roe_6y_avg, roe_ttm, payout_ratio,
    price_to_tbv, affo_yield, affo_growth, nav_discount, net_cash_mn, runway_quarters, catalyst_date,
    liquid_value_pct, stub_discount, sue_score, positive_8k_tags (;-separated, read and judged positive),
    insider_buyers_90d, insider_buy_value_90d_usd, sbc_pct_revenue, share_count_change_1y,
    exclusion_flags (;-separated), deceptive_practice_until (YYYY-MM-DD), source
  Score (JUDGMENT weights and ramps, named below so they can be argued with):
    Expectations gap        35  facet-specific (see expectations())
    Gate-4 asymmetry fit    25  required asymmetry 1.15^3/(1+dd) <= 2.53 (dd -40% or shallower) scores full,
                                falling to 0 at 5.07; or net cash >= 40% of market value (a hard floor) scores full
    Inflection & catalyst   20  SUE (8), a positive AI-tagged 8-K (6), a dated catalyst within 90 days (6)
    Owner alignment         20  cluster open-market buying, >= 2 insiders and >= $250k in 90 days (10; one
                                buyer 4), stock pay <= 2% of revenue (5, to 0 at 10%), shrinking share count (5)
  Tag: CORE_PASS (>= $500M and >= $5M ADV), SMALL_CAP_PASS ($200M-$500M or $1M-$5M ADV: 2% cap), or FLAGGED
  (banned, illiquid, missing metric, peak-cycle distortion), with every reason listed. A pass tag means "worth
  the engine's time", never a rating: only `python3 -m engine` rates a name.
Added 2026-11-28.
"""
import argparse
import csv
import json
import math
import pathlib
import sys
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from engine.common import load_config, trough_floor, uses_floor_gate, window_text  # noqa: E402
from engine.financials import fair_price_to_book  # noqa: E402
from engine.growth import implied_growth  # noqa: E402
import daily_watch  # noqa: E402
import macro_regime  # noqa: E402

FACETS = {"A": "growth", "B": "compounder", "C": "financial", "D": "cyclical", "E": "real_assets",
          "F": "biotech", "G": "special_situation", "H": None}
TYPES = ("growth", "compounder", "financial", "cyclical", "real_assets", "biotech", "special_situation")
POSITIVE_8K = {"guidance_issuance_or_update", "spin_off", "spinoff", "strategic_review", "strategic_alternatives",
               "share_repurchase_program", "special_dividend", "asset_sale", "merger_agreement_target"}
PEAK_MARGIN = 1.35          # cyclical TTM margin above 1.35x its 5-year median: peak trap
PEAK_ROE = 1.5              # financial TTM ROE above 1.5x its 6-year average (rule 7)
FLOOR_NET_CASH = 0.40
HURDLE = 0.15


def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))


def ramp(x, zero, full):
    """0 at `zero`, 1 at `full`, linear between (works for either direction)."""
    if x is None:
        return 0.0
    return clamp((x - zero) / (full - zero))


def required_asymmetry(dd, hurdle=HURDLE, years=3):
    return (1 + hurdle) ** years / (1 + dd) if dd is not None and dd > -1 else None


# ------------------------------------------------------------------------------------------ watchlist

def watchlist(prices_path=None, root=ROOT):
    cfg = load_config()
    hurdle = cfg["targets"]["buy_return_per_year"]
    path = pathlib.Path(prices_path) if prices_path else daily_watch.latest_prices_file()
    prices = daily_watch.load_prices(path)
    day = date.fromisoformat(path.stem)
    rf = macro_regime.latest_10y()[0] / 100
    rows = []
    for folder in sorted(p for p in (root / "coverage").iterdir() if (p / "model.json").exists()):
        c = json.loads((folder / "model.json").read_text())
        t = c["ticker"]
        px = prices.get(t, c["price"])
        r = daily_watch.revalue(c, px, day) if t in prices else daily_watch.revalue(c, c["price"], date.fromisoformat(c["price_date"]))
        dd = c.get("worst_drawdown_2y")
        actual = r["expected_value_at_horizon"] / r["worst_end"] if r["worst_end"] > 0 else math.inf
        need = required_asymmetry(dd, hurdle)
        w = r["decision"]["buy_window"]
        floor = None
        if uses_floor_gate(c):
            # v2.1 model (2026-12-02): Gate 4 is the trough floor, which does not depend on the price, so the
            # "gap" is the floor's headroom (threshold / Bad V3 - 1; >= 0 means the floor passes).
            _, _, fd = trough_floor(c, r, cfg["targets"])
            floor = fd.get("threshold")
            need = None
        if c["type"] == "growth":
            g = r.get("growth_price_assumes_10y", {}).get(0.15)
            lens = f"implied 10y FCF growth {g:.1%} @15%" if g is not None else "implied growth n/a (FCF <= 0)"
        elif c["type"] == "financial":
            e = c["scenarios"].get("Expected", next(iter(c["scenarios"].values())))
            roe, pay = e["roe_y3"], c.get("payout_ratio", 0.3)
            fair = fair_price_to_book(roe, max(0.10, rf + 0.05), min(0.05, roe * (1 - pay) * 0.5)) if roe > 0 else None
            lens = (f"P/TBV {px / c['tangible_book_per_share']:.2f} vs fair {fair:.2f}" if fair else
                    f"P/TBV {px / c['tangible_book_per_share']:.2f} vs fair n/a")
        elif c["type"] == "real_asset":
            lens = f"AFFO yield {c['affo_per_share0'] / px:.1%}"
        else:
            lens = "biotech: see engine catalyst and runway"
        rows.append({"ticker": t, "type": c["type"], "price": px, "priced": day.isoformat() if t in prices else c["price_date"],
                     "dd": dd, "actual": actual, "required": need, "floor": floor,
                     "gap": ((floor / r["worst_end"] - 1) if floor and r["worst_end"] > 0 else math.inf) if floor
                     else ((actual / need - 1) if need else None), "window": w, "rating": r["decision"]["rating"],
                     "lens": lens, "blocker": blocker(r, px, v21=floor is not None)})
    rows.sort(key=lambda x: (-(x["gap"] if x["gap"] is not None else -9), x["ticker"]))
    return day, rf, rows


def blocker(r, price, v21=False):
    d = r["decision"]
    w = d["buy_window"]
    failed = [(n, why) for n, ok, why in d["gates"] if not ok]
    if d["rating"] == "BUY":
        return "none (every gate passes)"
    if not w["exists"] and v21:
        return "no buy window: the Bad case does not reach the v2.1 trough floor (Gate 4)"
    if not w["exists"]:
        return "no buy window: Bad case vs real drawdown (Gate 4) conflicts with the return gates"
    if price > w["high"]:
        return f"price {price / w['high'] - 1:+.1%} above the window (Gates 2/3)"
    if w.get("low") is not None and price < w["low"]:
        return "price below the window floor: rebuild the Bad case (Gate 4)"
    other = [n for n, _ in failed]
    return "in window, blocked by: " + ("; ".join(other) if other else "nothing")


def render_watchlist(day, rf, rows):
    L = [f"# Asymmetry & discrepancy matrix: {day}", "",
         f"*tools/discrepancy.py on coverage/*/model.json at the closes in watchlist/prices/{day}.csv (model price "
         f"where a close is missing). Required asymmetry = 1.15^3 / (1 + dd), the Gate 2 + strict Gate 4 law (v2.1 "
         f"models: the trough floor, gap = floor / Bad V3 - 1); r_f "
         f"{rf:.2%} for the fair P/TBV. Research only, not advice.*", "",
         "| Ticker | Type | Price (date) | dd | E[V3] / Bad V3 | Required | Asymmetry gap | Window? | Gap to window | Valuation lens | Primary blocker |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for x in rows:
        w = x["window"]
        win = window_text(w)
        to = daily_watch.window_distance(x["price"], w) if w["exists"] else (
            f"needs asymmetry {x['required']:.2f}x" if x["required"] else
            f"needs Bad V3 <= {x['floor']:.2f}" if x.get("floor") else "n/a")
        req = f"{x['required']:.2f}x" if x["required"] else (f"v2.1 floor {x['floor']:.2f}" if x.get("floor") else "n/a")
        L.append(f"| {x['ticker']} | {x['type']} | {x['price']:.2f} ({x['priced']}) | "
                 f"{x['dd']:.0%} | {x['actual']:.2f}x | {req} | {x['gap']:+.1%} | {win} | {to} | "
                 f"{x['lens']} | {x['blocker']} |" if x["dd"] is not None else
                 f"| {x['ticker']} | {x['type']} | {x['price']:.2f} | MISSING | | | | {win} | | {x['lens']} | {x['blocker']} |")
    n = sum(1 for x in rows if x["window"]["exists"])
    L += ["", f"{n} of {len(rows)} name(s) have a buy window at today's scenarios. A negative asymmetry gap means no "
          "price opens a window: only new evidence or a rebuilt Bad case changes that (Gate 4 stays strict).", ""]
    return "\n".join(L)


# --------------------------------------------------------------------------------------------- triage

def _num(r, k):
    v = (r.get(k) or "").strip()
    if not v:
        return None
    try:
        x = float(v)
    except ValueError:
        return None
    return x if math.isfinite(x) else None


def expectations(r, mtype, rf, as_of):
    """(points out of 35, explanation, missing metrics, peak flag)."""
    n = lambda k: _num(r, k)
    mc = n("market_cap_mn")
    miss, peak = [], None
    if mtype == "growth":
        ev, fcf, g = n("ev_mn"), n("fcf_after_sbc_ttm_mn"), n("ttm_revenue_growth")
        miss = [k for k, v in (("ev_mn", ev), ("fcf_after_sbc_ttm_mn", fcf), ("ttm_revenue_growth", g)) if v is None]
        if miss:
            return 0.0, "n/a", miss, None
        if fcf <= 0:
            return 0.0, "FCF after stock pay <= 0: no implied growth", [], None
        imp = implied_growth(ev, fcf, HURDLE)
        gap = g - imp
        return 35 * ramp(gap, -0.05, 0.10), f"delivered {g:.1%} vs implied {imp:.1%} @15% (gap {gap:+.1%})", [], None
    if mtype == "compounder":
        fcf, g = n("fcf_after_sbc_ttm_mn"), n("ttm_revenue_growth")
        miss = [k for k, v in (("market_cap_mn", mc), ("fcf_after_sbc_ttm_mn", fcf), ("ttm_revenue_growth", g)) if v is None]
        if miss:
            return 0.0, "n/a", miss, None
        y = fcf / mc
        return 35 * ramp(y + g, 0.05, HURDLE), f"owner FCF yield {y:.1%} + growth {g:.1%} = {y + g:.1%} vs 15%", [], None
    if mtype == "financial":
        roe, pb, pay, roe_t = n("roe_6y_avg"), n("price_to_tbv"), n("payout_ratio"), n("roe_ttm")
        miss = [k for k, v in (("roe_6y_avg", roe), ("price_to_tbv", pb), ("payout_ratio", pay)) if v is None]
        if miss:
            return 0.0, "n/a", miss, None
        if roe_t is not None and roe > 0 and roe_t > PEAK_ROE * roe:
            peak = f"TTM ROE {roe_t:.1%} > {PEAK_ROE}x 6-year average {roe:.1%} (rule 7)"
        fair = fair_price_to_book(roe, max(0.10, rf + 0.05), min(0.05, roe * (1 - pay) * 0.5)) if roe > 0 else None
        disc = 1 - pb / fair if fair else None
        pts = 35 * (ramp(roe / pb, 0.05, HURDLE) + ramp(disc, 0.0, 0.30)) / 2
        return pts, (f"6y ROE / P/TBV {roe / pb:.1%}; P/TBV {pb:.2f} vs Gordon fair {fair:.2f} ({disc:+.0%})" if fair
                     else f"6y ROE / P/TBV {roe / pb:.1%}; no positive fair P/TBV"), [], peak
    if mtype == "cyclical":
        fcf5, tm, med = n("fcf_after_sbc_5y_avg_mn"), n("ttm_margin"), n("median_margin_5y")
        miss = [k for k, v in (("market_cap_mn", mc), ("fcf_after_sbc_5y_avg_mn", fcf5), ("ttm_margin", tm),
                               ("median_margin_5y", med)) if v is None]
        if miss:
            return 0.0, "n/a", miss, None
        y = fcf5 / mc
        pts = 35 * ramp(y, 0.04, 0.12)
        why = f"5y normalized owner FCF yield {y:.1%}"
        if med > 0 and tm > PEAK_MARGIN * med:
            peak = f"TTM margin {tm:.1%} > {PEAK_MARGIN}x its 5-year median {med:.1%} (peak-margin trap)"
            pts *= 0.5
            why += "; halved for the peak-margin trap"
        return pts, why, [], peak
    if mtype == "real_assets":
        y, g, nav = n("affo_yield"), n("affo_growth"), n("nav_discount")
        miss = [k for k, v in (("affo_yield", y), ("affo_growth", g)) if v is None]
        if miss:
            return 0.0, "n/a", miss, None
        pts = 35 * (2 * ramp(y + g, 0.05, HURDLE) + ramp(nav, 0.0, 0.30)) / 3
        return pts, f"AFFO yield {y:.1%} + growth {g:.1%}; NAV discount {'n/a' if nav is None else f'{nav:.0%}'}", [], None
    if mtype == "biotech":
        cash, run_q, cat = n("net_cash_mn"), n("runway_quarters"), (r.get("catalyst_date") or "").strip()
        miss = [k for k, v in (("market_cap_mn", mc), ("net_cash_mn", cash), ("runway_quarters", run_q),
                               ("catalyst_date", cat or None)) if v is None]
        if miss:
            return 0.0, "n/a", miss, None
        try:
            days = (date.fromisoformat(cat[:10]) - as_of).days
        except ValueError:
            return 0.0, "n/a", ["catalyst_date (not YYYY-MM-DD)"], None
        dated = 1.0 if 0 < days <= 365 else 0.0
        need_q = max(days, 0) / 91.3 + 4                     # rule 8: runway past the catalyst plus 12 months
        pts = 35 * (0.4 * ramp(cash / mc, 0.0, 1.0) + 0.3 * dated + 0.3 * ramp(run_q, 0.0, need_q))
        return pts, (f"net cash {cash / mc:.0%} of market value; catalyst in {days} days; runway {run_q:g} of "
                     f"{need_q:.1f} quarters needed"), [], None
    if mtype == "special_situation":
        liq, stub = n("liquid_value_pct"), n("stub_discount")
        if liq is None and stub is None:
            return 0.0, "n/a", ["liquid_value_pct or stub_discount"], None
        parts = [p for p in (ramp(liq, 0.0, 0.8) if liq is not None else None,
                             ramp(stub, 0.0, 0.5) if stub is not None else None) if p is not None]
        return 35 * sum(parts) / len(parts), (f"liquid separable value {'n/a' if liq is None else f'{liq:.0%}'} of "
                                              f"market value; stub discount {'n/a' if stub is None else f'{stub:.0%}'}"), [], None
    raise ValueError(mtype)


def asymmetry_fit(r):
    dd, mc, cash = _num(r, "drawdown_5y"), _num(r, "market_cap_mn"), _num(r, "net_cash_mn")
    floor = cash / mc if cash is not None and mc else None
    pts_floor = 25.0 if floor is not None and floor >= FLOOR_NET_CASH else 0.0
    if dd is None:
        return pts_floor, ("net cash floor " + f"{floor:.0%}" if pts_floor else "n/a"), ["drawdown_5y"] if not pts_floor else []
    need = required_asymmetry(dd)
    pts_dd = 25 * ramp(need, required_asymmetry(-0.70), required_asymmetry(-0.40)) if need else 0.0
    why = f"dd {dd:.0%} needs {need:.2f}x asymmetry" if need else f"dd {dd:.0%}"
    if pts_floor > pts_dd:
        why += f"; net cash floor {floor:.0%} of market value"
    return max(pts_dd, pts_floor), why, []


def inflection(r, as_of):
    sue = _num(r, "sue_score")
    tags = {t.strip().lower() for t in (r.get("positive_8k_tags") or "").split(";") if t.strip()}
    pos = sorted(tags & POSITIVE_8K)
    pts = 8 * ramp(sue, 0.0, 2.0) + (6 if pos else 0)
    cat = (r.get("catalyst_date") or "").strip()
    days = None
    try:
        days = (date.fromisoformat(cat[:10]) - as_of).days if cat else None
    except ValueError:
        days = None
    if days is not None and 0 <= days <= 90:
        pts += 6
    bits = [f"SUE {sue:g}" if sue is not None else "SUE n/a", ("8-K " + ", ".join(pos)) if pos else "no positive 8-K",
            f"catalyst in {days} days" if days is not None else "no dated catalyst"]
    return pts, "; ".join(bits)


def alignment(r):
    buyers, val = _num(r, "insider_buyers_90d"), _num(r, "insider_buy_value_90d_usd")
    sbc, sh = _num(r, "sbc_pct_revenue"), _num(r, "share_count_change_1y")
    pts, bits = 0.0, []
    if buyers is not None and buyers >= 2 and (val or 0) >= 250_000:
        pts += 10
        bits.append(f"cluster buying: {buyers:g} insiders, ${val:,.0f}")
    elif buyers:
        pts += 4
        bits.append(f"{buyers:g} insider buyer(s)")
    elif buyers is None:
        bits.append("insider buying not measured")
    else:
        bits.append("no open-market insider buying")
    if sbc is not None:
        pts += 5 * ramp(sbc, 0.10, 0.02)
        bits.append(f"stock pay {sbc:.1%} of revenue")
    if sh is not None:
        pts += 5 if sh <= -0.01 else 2.5 if sh <= 0 else 0
        bits.append(f"shares {sh:+.1%}/yr")
    return pts, "; ".join(bits)


def tag(r, cfg, as_of, missing, peak):
    lim, uni = cfg["limits"], cfg["universe"]
    t = r.get("ticker", "").strip().upper()
    reasons = []
    never_t = {x.replace("-", ".").upper() for x in uni["never_tickers"]}
    if t.replace("-", ".") in never_t:
        reasons.append(f"banned: {t} is in never_tickers")
    flags = {f.strip().lower() for f in (r.get("exclusion_flags") or "").split(";") if f.strip()}
    for cat in uni["never"]:
        words = [w for w in cat.lower().replace(" or ", " ").split() if len(w) > 3]
        if any(any(w in f for w in words) for f in flags):
            reasons.append(f"banned: {cat}")
    dp = (r.get("deceptive_practice_until") or "").strip()
    if dp:
        try:
            if date.fromisoformat(dp) >= as_of:
                reasons.append(f"banned: regulator finding of deceptive practice, expires {dp}")
        except ValueError:
            reasons.append(f"missing metric: deceptive_practice_until '{dp}' is not a date")
    mc, adv = _num(r, "market_cap_mn"), _num(r, "adv_20d_mn")
    tier = None
    if mc is None or adv is None:
        missing = missing + [k for k, v in (("market_cap_mn", mc), ("adv_20d_mn", adv)) if v is None]
    elif mc >= lim["min_market_value_usd_mn"] and adv >= lim["min_daily_trading_usd_mn"]:
        tier = "CORE_PASS"
    elif mc >= lim["small_cap_min_market_value_usd_mn"] and adv >= lim["small_cap_min_daily_trading_usd_mn"]:
        tier = "SMALL_CAP_PASS"
    else:
        reasons.append(f"illiquid: market value {mc:,.0f}M / 20-day trading {adv:,.1f}M below the small-cap floors "
                       f"({lim['small_cap_min_market_value_usd_mn']}M / {lim['small_cap_min_daily_trading_usd_mn']}M)")
    if missing:
        reasons.append("missing metric: " + ", ".join(dict.fromkeys(missing)))
    if peak:
        reasons.append("peak-cycle distortion: " + peak)
    return ("FLAGGED" if reasons else tier), reasons


def triage(path, as_of=None, rf=None):
    cfg = load_config()
    as_of = as_of or macro_regime.default_as_of(macro_regime.read_ledger())
    rf = rf if rf is not None else macro_regime.latest_10y(as_of)[0] / 100
    with open(path, newline="") as fh:
        rows = list(csv.DictReader(fh))
    out = []
    for r in rows:
        facet = (r.get("facet") or "").strip().upper()
        mtype = (r.get("model_type") or "").strip().lower() or FACETS.get(facet)
        base = {"ticker": (r.get("ticker") or "").strip().upper(), "facet": facet, "type": mtype or "?"}
        if facet not in FACETS or mtype not in TYPES:
            why = (f"facet '{facet}' is not A-H" if facet not in FACETS else
                   "facet H needs model_type" if not mtype else f"model_type '{mtype}' unknown")
            out.append({**base, "score": 0.0, "parts": (0, 0, 0, 0), "tag": "FLAGGED", "reasons": [f"missing metric: {why}"],
                        "why": ""})
            continue
        e, ewhy, miss, peak = expectations(r, mtype, rf, as_of)
        a, awhy, amiss = asymmetry_fit(r)
        i, iwhy = inflection(r, as_of)
        o, owhy = alignment(r)
        tg, reasons = tag(r, cfg, as_of, miss + amiss, peak)
        out.append({**base, "score": e + a + i + o, "parts": (e, a, i, o), "tag": tg, "reasons": reasons,
                    "why": " | ".join((ewhy, awhy, iwhy, owhy)), "source": r.get("source", "")})
    out.sort(key=lambda x: (-x["score"], x["ticker"]))
    return as_of, rf, out


def render_triage(as_of, rf, out, path):
    L = [f"# Discrepancy triage: {pathlib.Path(path).name} as of {as_of}", "",
         f"*tools/discrepancy.py triage; r_f {rf:.2%}. Score = expectations gap (35) + Gate-4 asymmetry fit (25) + "
         "inflection and catalyst (20) + owner alignment (20). A pass tag means worth the engine's time, never a "
         "rating. Research only, not advice.*", "",
         "| Rank | Ticker | Facet | Type | Score | Expect. | Asym. | Infl. | Owner | Tag | Reasons / evidence |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for k, x in enumerate(out, 1):
        e, a, i, o = x["parts"]
        why = "; ".join(x["reasons"]) or x["why"]
        if x["reasons"] and x["why"]:
            why += " || " + x["why"]
        L.append(f"| {k} | {x['ticker']} | {x['facet']} | {x['type']} | {x['score']:.1f} | {e:.1f} | {a:.1f} | "
                 f"{i:.1f} | {o:.1f} | {x['tag']} | {why} |")
    counts = {t: sum(1 for x in out if x["tag"] == t) for t in ("CORE_PASS", "SMALL_CAP_PASS", "FLAGGED")}
    L += ["", f"{len(out)} row(s): {counts['CORE_PASS']} CORE_PASS, {counts['SMALL_CAP_PASS']} SMALL_CAP_PASS, "
          f"{counts['FLAGGED']} FLAGGED. Log every judged name with `python3 tools/discovery.py add`.", ""]
    return "\n".join(L)


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("command", choices=("watchlist", "triage"))
    ap.add_argument("csv", nargs="?")
    ap.add_argument("--prices")
    ap.add_argument("--as-of", type=date.fromisoformat)
    ap.add_argument("--rf", type=float, help="risk-free rate in percent")
    a = ap.parse_args(argv[1:])
    if a.command == "watchlist":
        print(render_watchlist(*watchlist(a.prices)), end="")
        return 0
    if not a.csv:
        print("usage: discrepancy.py triage <candidates.csv>")
        return 2
    as_of, rf, out = triage(a.csv, a.as_of, a.rf / 100 if a.rf is not None else None)
    print(render_triage(as_of, rf, out, a.csv), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
