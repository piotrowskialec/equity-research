"""Portfolio correlation, overlap and historical crisis stress: read-only, no network, deterministic. Research only.

    python3 tools/portfolio_stress.py [--prices watchlist/prices/<date>.csv]

Book: the rows of portfolio/positions.md when it holds any ("Size at cost" as a percent); while it is empty
(no buy yet), a HYPOTHETICAL book of every valued coverage name at its engine size limit (5%, 2% single-event or
small-cap), so the overlap and stress maths can be checked before the first buy. Nothing here sizes a position.

1. Overlap. Names grouped by type and master.csv sector; single-event names summed against
   limits.max_all_single_event_companies (10%); shared catastrophe or macro risk from portfolio/risk_tags.csv
   (ticker, tag, evidence: each tag cites a repo file), flagged when 2+ names share a tag or the tag's weight is
   above the single-event cap; return correlation from monthly averages of local closes (coverage/*/prices.csv,
   watchlist/prices/*.csv), only where two names share at least 24 months (else n/a: most local price files hold
   only the closes behind each drawdown, not a daily series).
2. Crisis templates, anchored in ../data/history/spx_monthly.csv (Shiller monthly averages, so troughs are
   shallower than daily closes): the S&P 500's peak-to-trough fall inside each window, with the 10Y and CPI
   context of the same window. A name's template loss = beta x the template fall (capped at -100%); beta from
   the same monthly averages when a name has 24+ months of local closes, else 1.0, labelled ASSUMED. Shown next
   to the engine's own Bad case at today's close and the real worst 2-year fall. A hypothetical linear stress,
   not a forecast: it ignores factor differences (an insurer's hurricane loss is not a market beta).
Added 2026-11-28.
"""
import argparse
import csv
import json
import math
import pathlib
import re
import sys
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from engine.common import load_config  # noqa: E402
import daily_watch  # noqa: E402
import macro_regime  # noqa: E402

TEMPLATES = (                                    # (name, window start, window end) on Shiller monthly averages
    ("1973-74 Stagflation", "1972-10", "1974-12"),
    ("2000-02 Multiple Compression", "2000-01", "2002-12"),
    ("2008 Credit Freeze", "2007-06", "2009-06"),
    ("2022 Rate Shock", "2021-10", "2022-12"),
)
MIN_MONTHS = 24
CORR_FLAG = 0.60            # JUDGMENT: a pair this correlated counts as one cluster


def template_stats(hist):
    out = []
    for name, a, b in TEMPLATES:
        ka, kb = macro_regime.mkey(a), macro_regime.mkey(b)
        peak_k = trough_k = ka
        peak, worst, run_peak, run_k = hist.spx[ka], 0.0, hist.spx[ka], ka
        for k in range(ka, kb + 1):
            p = hist.spx[k]
            if p > run_peak:
                run_peak, run_k = p, k
            dd = p / run_peak - 1
            if dd < worst:
                worst, peak_k, trough_k, peak = dd, run_k, k, run_peak
        y0, y1 = hist.y10.get(ka), hist.y10.get(kb)
        cpi_peak = max((hist.cpi_yoy[k] for k in range(ka, kb + 1) if k in hist.cpi_yoy), default=None)
        out.append({"name": name, "window": f"{a} to {b}", "fall": worst, "peak": macro_regime.mlabel(peak_k),
                    "trough": macro_regime.mlabel(trough_k), "d10y": (y1 - y0) if y0 and y1 else None,
                    "cpi_peak": cpi_peak})
    return out


def positions(path=ROOT / "portfolio" / "positions.md"):
    """ticker -> weight from the positions table (empty while nothing is owned)."""
    out = {}
    if not path.exists():
        return out
    for line in path.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and re.fullmatch(r"[A-Z][A-Z.\-]{0,6}", cells[0]):
            m = re.search(r"(\d+(?:\.\d+)?)\s*%", cells[2])
            if m:
                out[cells[0]] = float(m.group(1)) / 100
    return out


def closes(ticker, root=ROOT):
    """{date: close} from the name's local price files (coverage prices.csv and daily watchlist files)."""
    out = {}
    p = root / "coverage" / ticker / "prices.csv"
    if p.exists():
        with open(p, newline="") as fh:
            for r in csv.DictReader(fh):
                out[date.fromisoformat(r["date"])] = float(r["close"])
    for f in sorted((root / "watchlist" / "prices").glob("*.csv")):
        with open(f, newline="") as fh:
            for r in csv.DictReader(fh):
                if r["ticker"] == ticker:
                    out[date.fromisoformat(f.stem)] = float(r["close"])
    return out


def monthly_returns(cl):
    """{month index: log return of the monthly average close} for months with closes in consecutive months."""
    acc = {}
    for d, v in cl.items():
        acc.setdefault(macro_regime.mkey(d), []).append(v)
    avg = {k: sum(v) / len(v) for k, v in acc.items()}
    return {k: math.log(avg[k] / avg[k - 1]) for k in avg if k - 1 in avg}


def corr(a, b):
    ks = sorted(set(a) & set(b))
    if len(ks) < MIN_MONTHS:
        return None, len(ks)
    x, y = [a[k] for k in ks], [b[k] for k in ks]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    sxy = sum((i - mx) * (j - my) for i, j in zip(x, y))
    sx, sy = math.sqrt(sum((i - mx) ** 2 for i in x)), math.sqrt(sum((j - my) ** 2 for j in y))
    return (sxy / (sx * sy) if sx and sy else None), len(ks)


def beta(stock, market):
    ks = sorted(set(stock) & set(market))
    if len(ks) < MIN_MONTHS:
        return None, len(ks)
    x, y = [market[k] for k in ks], [stock[k] for k in ks]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    var = sum((i - mx) ** 2 for i in x)
    return (sum((i - mx) * (j - my) for i, j in zip(x, y)) / var if var else None), len(ks)


def risk_tags(path=ROOT / "portfolio" / "risk_tags.csv"):
    if not pathlib.Path(path).exists():
        return []
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def build(prices_path=None, root=ROOT, data_dir=macro_regime.DATA):
    cfg = load_config()
    lim = cfg["limits"]
    hist = macro_regime.History(data_dir)
    path = pathlib.Path(prices_path) if prices_path else daily_watch.latest_prices_file()
    prices, day = daily_watch.load_prices(path), date.fromisoformat(pathlib.Path(path).stem)
    with open(root / "watchlist" / "master.csv", newline="") as fh:
        master = {r["ticker"]: r for r in csv.DictReader(fh)}
    held = positions(root / "portfolio" / "positions.md")
    names = []
    for folder in sorted(p for p in (root / "coverage").iterdir() if (p / "model.json").exists()):
        c = json.loads((folder / "model.json").read_text())
        t = c["ticker"]
        if held and t not in held:
            continue
        px = prices.get(t, c["price"])
        r = daily_watch.revalue(c, px, day if t in prices else date.fromisoformat(c["price_date"]))
        d = r["decision"]
        names.append({"ticker": t, "type": c["type"], "sector": master.get(t, {}).get("sector", ""),
                      "single": d["single_event"], "weight": held.get(t, d["max_size"]), "bad": r["worst_total_return"],
                      "dd": c.get("worst_drawdown_2y"), "rets": monthly_returns(closes(t, root))})
    mret = {k: math.log(hist.spx[k] / hist.spx[k - 1]) for k in hist.spx if k - 1 in hist.spx}
    for n in names:
        b, months = beta(n["rets"], mret)
        n["beta"], n["beta_months"], n["beta_assumed"] = (b if b is not None else 1.0), months, b is None
    return {"day": day, "hypothetical": not held, "names": names, "templates": template_stats(hist),
            "tags": risk_tags(root / "portfolio" / "risk_tags.csv"), "lim": lim}


def render(b):
    names, lim = b["names"], b["lim"]
    total = sum(n["weight"] for n in names)
    L = [f"# Portfolio overlap and crisis stress: {b['day']}", "",
         ("*HYPOTHETICAL book: portfolio/positions.md is empty (no buy yet), so every valued coverage name is shown at "
          "its engine size limit. Nothing here sizes a position.*" if b["hypothetical"] else
          "*Book from portfolio/positions.md (size at cost).*"),
         "*tools/portfolio_stress.py; read-only. Research only, not advice.*", "",
         f"Names: {len(names)}; total weight {total:.0%}.", "", "## 1. Overlap", "",
         "| Group | Names | Weight | Limit / flag |", "|---|---|---|---|"]
    groups = {}
    for n in names:
        groups.setdefault(f"type: {n['type']}", []).append(n)
        if n["sector"]:
            groups.setdefault(f"sector: {n['sector']}", []).append(n)
    seen = set()
    for g, ns in sorted(groups.items(), key=lambda kv: (not kv[0].startswith("type"), kv[0])):
        key = tuple(n["ticker"] for n in ns)
        if key in seen:                                    # a sector group identical to a type group: shown once
            continue
        seen.add(key)
        w = sum(n["weight"] for n in ns)
        L.append(f"| {g} | {', '.join(n['ticker'] for n in ns)} | {w:.0%} | — |")
    single = [n for n in names if n["single"]]
    sw = sum(n["weight"] for n in single)
    cap = lim["max_all_single_event_companies"]
    L.append(f"| single-event names | {', '.join(n['ticker'] for n in single) or 'none'} | {sw:.0%} | "
             f"{'OVER' if sw > cap + 1e-9 else 'within'} the {cap:.0%} cap |")
    by_tag = {}
    for r in b["tags"]:
        by_tag.setdefault(r["tag"], []).append(r)
    inbook = {n["ticker"]: n for n in names}
    for tag_, rows in sorted(by_tag.items()):
        ns = [inbook[r["ticker"]] for r in rows if r["ticker"] in inbook]
        if not ns:
            continue
        w = sum(n["weight"] for n in ns)
        flag = []
        if len(ns) >= 2:
            flag.append(f"SHARED RISK: {len(ns)} names, one event can hit all")
        if w > cap + 1e-9:
            flag.append(f"OVER the {cap:.0%} single-event cap")
        L.append(f"| risk tag: {tag_} | {', '.join(n['ticker'] for n in ns)} | {w:.0%} | "
                 f"{'; '.join(flag) or 'within limits'} (evidence: portfolio/risk_tags.csv) |")
    have = [n for n in names if len(n["rets"]) >= MIN_MONTHS]
    L += ["", f"Return correlation (monthly averages, {MIN_MONTHS}+ shared months): {len(have)} of {len(names)} names "
          "have enough local closes."]
    pairs = []
    for i, a in enumerate(have):
        for bb in have[i + 1:]:
            c, m = corr(a["rets"], bb["rets"])
            if c is not None:
                pairs.append((a["ticker"], bb["ticker"], c, m))
    if pairs:
        L += ["", "| Pair | Correlation | Months | Flag |", "|---|---|---|---|"]
        for a, bb, c, m in sorted(pairs, key=lambda p: -p[2]):
            L.append(f"| {a} / {bb} | {c:.2f} | {m} | {'CLUSTER' if c >= CORR_FLAG else ''} |")
    else:
        L.append("- n/a: no pair shares enough history (MISSING: daily closes for the rest; most coverage/*/prices.csv "
                 "files hold only the closes behind each drawdown).")
    L += ["", "## 2. Crisis templates (S&P 500 on Shiller monthly averages)", "",
          "| Template | Window | S&P 500 fall | Peak -> trough | 10Y change | CPI YoY peak |", "|---|---|---|---|---|---|"]
    for t in b["templates"]:
        L.append(f"| {t['name']} | {t['window']} | {t['fall']:.1%} | {t['peak']} -> {t['trough']} | "
                 f"{t['d10y']:+.2f} pp | {macro_regime.fmt_pct(t['cpi_peak'])} |")
    hdr = " | ".join(t["name"] for t in b["templates"])
    L += ["", f"| Ticker | Weight | Beta (months) | {hdr} | Engine Bad case | Real worst 2-yr fall |",
          "|---|---|---|" + "---|" * len(b["templates"]) + "---|---|"]
    port = [0.0] * len(b["templates"])
    port_bad = port_dd = 0.0
    for n in names:
        cells = []
        for i, t in enumerate(b["templates"]):
            loss = max(-1.0, n["beta"] * t["fall"])
            port[i] += n["weight"] * loss
            cells.append(f"{loss:.0%}")
        port_bad += n["weight"] * n["bad"]
        port_dd += n["weight"] * (n["dd"] or 0)
        bt = f"1.00 ASSUMED ({n['beta_months']} mo)" if n["beta_assumed"] else f"{n['beta']:.2f} ({n['beta_months']} mo)"
        L.append(f"| {n['ticker']} | {n['weight']:.0%} | {bt} | {' | '.join(cells)} | {n['bad']:.0%} | "
                 f"{n['dd']:.0%} |" if n["dd"] is not None else
                 f"| {n['ticker']} | {n['weight']:.0%} | {bt} | {' | '.join(cells)} | {n['bad']:.0%} | n/a |")
    L.append(f"| **Book** | {total:.0%} | | {' | '.join(f'{p:.1%}' for p in port)} | {port_bad:.1%} | {port_dd:.1%} |")
    L += ["", "*Book rows are the loss to the whole portfolio (weight x loss; cash, the rest, assumed flat). Template "
          "losses are beta x the index fall on monthly averages; the engine Bad case is each model's own 3-year worst "
          "scenario at today's close. They answer different questions: read them side by side.*", ""]
    return "\n".join(L)


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--prices")
    a = ap.parse_args(argv[1:])
    print(render(build(a.prices)), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
