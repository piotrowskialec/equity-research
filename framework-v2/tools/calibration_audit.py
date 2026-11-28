"""Weekly calibration (DAILY_ROUTINE.md step 7) as hard numbers: read-only, no network, deterministic.

    python3 tools/calibration_audit.py [--as-of YYYY-MM-DD] [--root framework-v2]

Reads events/scorecard.csv, events/calendar.csv (implied moves), watchlist/history.csv,
watchlist/master.csv, watchlist/compounder_scores.csv and watchlist/discovery_log.csv, and prints a
Markdown report to paste into the handoff's "Today":
  1. Event and thesis hit rate: scored events (non-superseded scorecard rows with `hit` filled in;
     hit = yes / no / partial, partial counts half), the realized 1-day move against the
     options-implied move from the calendar, and events past their date but not yet scored.
  2. Buy-window movers and aging: the biggest shifts in gap to buy-below over the last 5 history
     dates (history.csv keeps the gap, not the window), and research age ranked by closeness to a buy.
  3. Discovery lens ROI: staged / promoted / rejected / pruned per lens A-E.
  4. Quality vs price: the 3 T1/T2 compounders closest to a buy, Prune-tier names, and chronically
     stale names (research older than 90 days, or WATCH on every history date for 60+ days).
Every number comes from those files; an empty file prints "none yet", never an estimate. The as-of
date defaults to the latest history.csv date, so the same files always give the same report.
Writes nothing. Added 2026-11-28.
"""
import argparse
import csv
import math
import pathlib
import re
import sys
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import compounder  # noqa: E402
import discovery  # noqa: E402

STALE_DAYS = 90           # matches daily_watch.STALE_DAYS
PRUNE_WATCH_DAYS = 60     # DAILY_ROUTINE.md Tier 3: WATCH with no buy for 60+ days
MOVER_DATES = 5           # "5-trading-day" look-back, in history dates
HIT = {"yes": 1.0, "y": 1.0, "hit": 1.0, "true": 1.0, "partial": 0.5,
       "no": 0.0, "n": 0.0, "miss": 0.0, "false": 0.0}
IMPLIED = re.compile(r"implied[^%]*?move\D{0,20}?(\d+(?:\.\d+)?)%", re.I)


def rows(path):
    path = pathlib.Path(path)
    if not path.exists():
        return []
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def iso(s):
    """The YYYY-MM-DD at the start of s (e.g. '2027-02-17 (est.)'), or None."""
    try:
        return date.fromisoformat((s or "").strip()[:10])
    except ValueError:
        return None


def num(s):
    try:
        v = float(s)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def pct(x, signed=False):
    return "n/a" if x is None else (f"{x:+.1%}" if signed else f"{x:.1%}")


# 1. Events ---------------------------------------------------------------------------------------

def event_metrics(scorecard, calendar, as_of):
    live = [r for r in scorecard if "SUPERSEDED" not in r.get("notes", "").upper()]
    scored, unparsed, overdue, upcoming = [], [], [], 0
    for r in live:
        h = r.get("hit", "").strip().lower()
        d = iso(r.get("event_date"))
        if h:
            (scored if h in HIT else unparsed).append(r)
        elif d and d < as_of:
            overdue.append(r)
        else:
            upcoming += 1
    implied = {}
    for c in calendar:
        m = IMPLIED.search(c.get("market_expects", ""))
        if m and iso(c.get("date")):
            implied[(c["ticker"], iso(c["date"]))] = float(m.group(1)) / 100
    moves = []
    for r in scored:
        before, after = num(r.get("price_before")), num(r.get("price_after_1d"))
        realized = abs(after / before - 1) if before and after else None
        imp = implied.get((r["ticker"], iso(r.get("event_date"))))
        moves.append((r, realized, imp))
    hit_rate = sum(HIT[r["hit"].strip().lower()] for r in scored) / len(scored) if scored else None
    paired = [(re_, im) for _, re_, im in moves if re_ is not None and im]
    ratio = sum(re_ / im for re_, im in paired) / len(paired) if paired else None
    return {"live": len(live), "superseded": len(scorecard) - len(live), "scored": scored, "hit_rate": hit_rate,
            "unparsed": unparsed, "overdue": overdue, "upcoming": upcoming, "moves": moves,
            "paired": len(paired), "move_ratio": ratio,
            "within": sum(1 for re_, im in paired if re_ <= im)}


def section_events(m):
    L = ["## 1. Event and thesis hit rate", "",
         f"Scorecard: {m['live']} live prediction(s), {m['superseded']} superseded; "
         f"{len(m['scored'])} scored, {len(m['overdue'])} past their date and not scored, {m['upcoming']} upcoming.", ""]
    if not m["scored"]:
        L.append("- Hit rate: none yet (no scored event).")
    else:
        L.append(f"- Hit rate: {pct(m['hit_rate'])} of {len(m['scored'])} scored event(s) (partial = half).")
        if m["paired"]:
            L.append(f"- Realized vs implied 1-day move: average ratio {m['move_ratio']:.2f}x over {m['paired']} event(s); "
                     f"{m['within']} of {m['paired']} moved no more than implied.")
        else:
            L.append("- Realized vs implied move: no scored event has both a 1-day price and an implied move.")
        L += ["", "| Event date | Ticker | Event | Hit | Realized 1-day move | Implied move |", "|---|---|---|---|---|---|"]
        for r, re_, im in m["moves"]:
            L.append(f"| {r['event_date']} | {r['ticker']} | {r['event']} | {r['hit']} | {pct(re_)} | {pct(im)} |")
    for r in m["unparsed"]:
        L.append(f"- UNREADABLE hit value '{r['hit']}' for {r['ticker']} {r['event_date']} (use yes, no or partial).")
    for r in m["overdue"]:
        L.append(f"- OVERDUE: {r['ticker']} {r['event']} ({r['event_date']}) has passed; score it with tools/csvrow.py.")
    return L + [""]


# 2. Movers and aging -----------------------------------------------------------------------------

def mover_metrics(history, master, as_of):
    hist = [h for h in history if iso(h.get("date")) and iso(h["date"]) <= as_of and num(h.get("gap_to_buy_below")) is not None]
    dates = sorted({h["date"] for h in hist})[-MOVER_DATES:]
    by = {}
    for h in hist:
        if h["date"] in dates:
            by.setdefault(h["ticker"], {})[h["date"]] = h
    movers = []
    for t, d in by.items():
        ds = sorted(d)
        if len(ds) >= 2:
            a, b = num(d[ds[0]]["gap_to_buy_below"]), num(d[ds[-1]]["gap_to_buy_below"])
            # A changed buy-below means the model changed (e.g. a rebuilt Bad case keeps its price_date).
            b0, b1 = num(d[ds[0]].get("buy_below")), num(d[ds[-1]].get("buy_below"))
            remodel = f"{b0:.2f} → {b1:.2f}" if b0 is not None and b1 is not None and abs(b1 - b0) > 0.005 else "no"
            if remodel == "no" and d[ds[0]].get("model_price_date") != d[ds[-1]].get("model_price_date"):
                remodel = "re-dated"
            movers.append((t, ds[0], ds[-1], a, b, b - a, remodel))
    movers.sort(key=lambda m: (-abs(m[5]), m[0]))
    latest_gap = {t: num(d[max(d)]["gap_to_buy_below"]) for t, d in by.items()}
    aging = []
    for r in master:
        t = r["ticker"]
        if t in latest_gap and iso(r.get("last_researched")):
            aging.append((t, latest_gap[t], (as_of - iso(r["last_researched"])).days))
    aging.sort(key=lambda a: (a[1], a[0]))
    return {"dates": dates, "movers": movers, "aging": aging}


def section_movers(m):
    L = ["## 2. Buy-window movers and research aging", ""]
    if len(m["dates"]) < 2:
        L.append("- Movers: none yet (fewer than 2 history dates).")
    else:
        L += [f"Gap to buy-below (price ÷ buy-below − 1; history.csv keeps the gap, not the window), "
              f"{m['dates'][0]} to {m['dates'][-1]} ({len(m['dates'])} history dates). Negative change = closer to a buy.", "",
              "*Model changed = buy-below moved between the two dates (old → new) or the model was re-dated, "
              "so part of the change is the model, not the price.*", "",
              "| Ticker | From | To | Gap then | Gap now | Change | Direction | Model changed |", "|---|---|---|---|---|---|---|---|"]
        for t, a_d, b_d, a, b, ch, remodel in m["movers"][:5]:
            way = "toward a buy" if ch < 0 else "away from a buy" if ch > 0 else "no change"
            L.append(f"| {t} | {a_d} | {b_d} | {pct(a, True)} | {pct(b, True)} | {ch * 100:+.1f} pts | {way} | "
                     f"{remodel} |")
    L += ["", "Research age, closest to a buy first (stale = older than "
          f"{STALE_DAYS} days):", ""]
    if not m["aging"]:
        L.append("- none yet (no valued name in history.csv).")
    else:
        L += ["| Ticker | Gap now | Research age (days) | Stale |", "|---|---|---|---|"]
        for t, g, age in m["aging"]:
            L.append(f"| {t} | {pct(g, True)} | {age} | {'STALE' if age > STALE_DAYS else 'no'} |")
    return L + [""]


# 3. Discovery ------------------------------------------------------------------------------------

def lens_metrics(log):
    table = {lens: {s: 0 for s in discovery.STATUSES} for lens in discovery.LENSES}
    other = 0
    for r in log:
        if r.get("lens") in table and r.get("status") in discovery.STATUSES:
            table[r["lens"]][r["status"]] += 1
        else:
            other += 1
    return table, other


def section_lenses(log):
    table, other = lens_metrics(log)
    L = ["## 3. Discovery lens ROI", ""]
    if not log:
        L += ["- none yet: no lens has run (watchlist/discovery_log.csv has no rows).", ""]
    L += ["| Lens | Staged | Promoted | Rejected | Pruned | Rows | Promoted share |", "|---|---|---|---|---|---|---|"]
    for lens, c in table.items():
        n = sum(c.values())
        L.append(f"| {lens} | {c['staged']} | {c['promoted']} | {c['rejected']} | {c['pruned']} | {n} | "
                 f"{pct(c['promoted'] / n) if n else 'n/a'} |")
    if other:
        L.append(f"- {other} row(s) with an unknown lens or status (tools/check_coverage.py reports them).")
    return L + [""]


# 4. Quality vs price -----------------------------------------------------------------------------

def quality_metrics(scores, history, master, as_of, aging):
    cur = compounder.latest(scores)
    gap = {t: g for t, g, _ in aging}
    tot = {t: num(r["total_score"]) for t, r in cur.items()}
    top = [(t, cur[t]["tier"], tot[t], gap[t]) for t in cur
           if cur[t]["tier"] in ("T1-Generational", "T2-Compounder") and t in gap and tot[t] is not None]
    top.sort(key=lambda x: (x[3], -x[2], x[0]))
    prune = sorted((t, tot[t]) for t in cur if cur[t]["tier"] == "Prune")
    watch_dates = {}
    for h in history:
        d = iso(h.get("date"))
        if d and d <= as_of:
            watch_dates.setdefault(h["ticker"], []).append((d, h.get("rating")))
    chronic = []
    for t, seq in sorted(watch_dates.items()):
        span = (max(d for d, _ in seq) - min(d for d, _ in seq)).days
        if span >= PRUNE_WATCH_DAYS and all(rt == "WATCH" for _, rt in seq):
            chronic.append((t, f"WATCH on every history date for {span} days"))
    for t, _, age in aging:
        if age > STALE_DAYS:
            chronic.append((t, f"research {age} days old"))
    n_scored = sum(1 for r in cur.values() if r["tier"] != compounder.UNSCORED)
    return {"top": top[:3], "prune": prune, "chronic": sorted(chronic), "scored": n_scored, "rows": len(cur),
            "master": len(master)}


def section_quality(m):
    L = ["## 4. Quality vs price", "",
         f"Compounder scores: {m['scored']} of {m['rows']} ledger names scored ({m['master']} in master.csv).", ""]
    if m["top"]:
        L += ["Top T1/T2 compounders closest to a buy:", "", "| Ticker | Tier | Score | Gap to buy-below |", "|---|---|---|---|"]
        L += [f"| {t} | {tier} | {s:g} | {pct(g, True)} |" for t, tier, s, g in m["top"]]
    else:
        L.append("- Top T1/T2 near a buy: none yet (no valued name is scored T1 or T2).")
    L.append("- Prune tier: " + (", ".join(f"{t} ({s:g})" for t, s in m["prune"]) if m["prune"] else "none."))
    L.append("- Chronically stale: " + ("; ".join(f"{t}: {why}" for t, why in m["chronic"]) if m["chronic"] else "none."))
    return L + [""]


def audit(root=ROOT, as_of=None):
    root = pathlib.Path(root)
    history = rows(root / "watchlist" / "history.csv")
    if as_of is None:
        ds = [iso(h.get("date")) for h in history if iso(h.get("date"))]
        as_of = max(ds) if ds else None
    if as_of is None:
        return "# Calibration audit\n\nnone yet: watchlist/history.csv has no dated rows.\n"
    master = rows(root / "watchlist" / "master.csv")
    ev = event_metrics(rows(root / "events" / "scorecard.csv"), rows(root / "events" / "calendar.csv"), as_of)
    mv = mover_metrics(history, master, as_of)
    q = quality_metrics(rows(root / "watchlist" / "compounder_scores.csv"), history, master, as_of, mv["aging"])
    L = [f"# Calibration audit as of {as_of}", "",
         "*From the repo's CSVs only (tools/calibration_audit.py); no estimates. Research only, not advice.*", ""]
    L += section_events(ev) + section_movers(mv) + section_lenses(rows(root / "watchlist" / "discovery_log.csv"))
    L += section_quality(q)
    return "\n".join(L)


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--as-of", type=date.fromisoformat)
    ap.add_argument("--root", default=str(ROOT))
    a = ap.parse_args(argv[1:])
    print(audit(a.root, a.as_of), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
