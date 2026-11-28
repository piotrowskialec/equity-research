"""Forward catalyst, price-velocity and expiry radar: read-only, no network, deterministic. Research only.

    python3 tools/catalyst_radar.py [--as-of YYYY-MM-DD] [--days 45]

Reads watchlist/master.csv, events/calendar.csv, watchlist/history.csv, watchlist/prices/*.csv and
coverage/*/model.json. The as-of date defaults to the latest watchlist/prices/ file, so the same files always give
the same report.
  1. The next N days (default 45), soonest first: every dated company event (master.csv next_event_date, each
     model's next_event_date, events/calendar.csv dates, "(est.)" kept), every dated deadline written in a
     master.csv next step ("... by YYYY-MM-DD"), and passed events still waiting for their outcome. Then every
     ethics-exclusion expiry written in master.csv ("until YYYY-MM-DD"), counted down whatever its distance.
  2. Buy-window velocity: each valued name's change in gap to buy-below over the last 5 history dates (or all there
     are), split into the price-only part (today's buy-below held fixed) and "model changed" when buy-below moved
     by 1% or more (a rebuilt model; cent-level drift from buybacks priced at market is not a rebuild), and today's
     distance to the engine's buy window at the latest close.
  3. Research freshness and the unvalued queue: each model's research date against the 30-day data rule
     (config targets.out_of_date_days) and the 90-day refresh alert (daily_watch.STALE_DAYS), and unvalued names
     (CANDIDATE, NOT_ENOUGH_EVIDENCE, LEGACY_REVALUE) whose event falls inside the window.
Writes nothing. Added 2026-11-28.
"""
import argparse
import csv
import json
import pathlib
import re
import sys
from datetime import date, timedelta

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import daily_watch  # noqa: E402
from engine.common import load_config  # noqa: E402

WINDOW_DAYS = 45
VELOCITY_DATES = 6          # 6 history dates = a 5-trading-day change
MODEL_MOVE = 0.01           # a buy-below move this large between two dates means the model was rebuilt
UNVALUED = ("CANDIDATE", "NOT_ENOUGH_EVIDENCE", "LEGACY_REVALUE")
VALUED = ("RATED", "FIRST_PASS")
DEADLINE = re.compile(r"\bby (\d{4}-\d{2}-\d{2})")
EXPIRY = re.compile(r"\buntil (\d{4}-\d{2}-\d{2})")


def _rows(path):
    path = pathlib.Path(path)
    if not path.exists():
        return []
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def _d(s):
    try:
        return date.fromisoformat((s or "").strip()[:10])
    except ValueError:
        return None


def _num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def default_as_of(root=ROOT):
    files = sorted((root / "watchlist" / "prices").glob("*.csv"))
    return date.fromisoformat(files[-1].stem) if files else None


def models(root=ROOT):
    out = {}
    for p in sorted((root / "coverage").glob("*/model.json")):
        c = json.loads(p.read_text())
        out[c["ticker"]] = c
    return out


def upcoming(master, calendar, mods, as_of, days=WINDOW_DAYS):
    """(items in the window, passed events, ethics expiries)."""
    end = as_of + timedelta(days=days)
    seen, items, passed = set(), [], []

    def add(d, t, kind, what, src):
        key = (d, t, kind)
        if key in seen:
            return
        seen.add(key)
        if d < as_of:
            if kind == "event":
                passed.append({"date": d, "days": (d - as_of).days, "ticker": t, "kind": kind, "what": what, "source": src})
            return
        if d <= end:
            items.append({"date": d, "days": (d - as_of).days, "ticker": t, "kind": kind, "what": what, "source": src})
    for r in master:
        if r["status"] in ("OUT_OF_UNIVERSE", "EXCLUDED"):
            continue
        d = _d(r.get("next_event_date"))
        if d:
            add(d, r["ticker"], "event", r.get("next_event") or "event", "master.csv")
        for m in DEADLINE.finditer(r.get("next_step", "")):
            dd = _d(m.group(1))
            if dd:
                add(dd, r["ticker"], "deadline", r["next_step"][:140], "master.csv next_step")
    for t, c in mods.items():
        d = _d(c.get("next_event_date"))
        if d:
            add(d, t, "event", c.get("next_event_basis", "next event"), f"coverage/{t}/model.json")
    for r in calendar:
        d = _d(r.get("date"))
        if d:
            est = " (est.)" if "est" in r.get("date", "") else ""
            add(d, r["ticker"], "event", f"{r.get('event', '')}{est}; {r.get('market_expects', '')}"[:160], "events/calendar.csv")
    expiries = []
    for r in master:
        for m in EXPIRY.finditer(r.get("next_step", "")):
            d = _d(m.group(1))
            if d:
                expiries.append({"date": d, "days": (d - as_of).days, "ticker": r["ticker"], "status": r["status"],
                                 "what": r["next_step"][:160]})
    key = lambda x: (x["date"], x["ticker"], x.get("kind", ""))
    return sorted(items, key=key), sorted(passed, key=key), sorted(expiries, key=key)


def velocity(history, master, mods, as_of, prices, root=ROOT):
    valued = {r["ticker"] for r in master if r["status"] in VALUED and r["ticker"] in mods}
    by = {}
    for h in history:
        d = _d(h.get("date"))
        if d and d <= as_of and h["ticker"] in valued and _num(h.get("gap_to_buy_below")) is not None:
            by.setdefault(h["ticker"], {})[h["date"]] = h
    out = []
    for t in sorted(valued):
        d = by.get(t, {})
        ds = sorted(d)[-VELOCITY_DATES:]
        if len(ds) >= 2:
            a, b = d[ds[0]], d[ds[-1]]
            g0, g1 = _num(a["gap_to_buy_below"]), _num(b["gap_to_buy_below"])
            b0, b1 = _num(a.get("buy_below")), _num(b.get("buy_below"))
            # buy-below drifts by cents with the price when buybacks are priced at market; >= 1% is a rebuilt model
            changed = bool(b0) and b1 is not None and abs(b1 / b0 - 1) >= MODEL_MOVE
            p0, p1 = _num(a.get("price")), _num(b.get("price"))
            price_only = (p1 - p0) / b1 if None not in (p0, p1, b1) and b1 else None
            row = {"ticker": t, "from": ds[0], "to": ds[-1], "gap0": g0, "gap1": g1, "change": g1 - g0,
                   "price_only": price_only, "model_changed": changed}
        else:
            row = {"ticker": t, "from": None, "to": None, "gap0": None, "gap1": None, "change": None,
                   "price_only": None, "model_changed": False}
        c = mods[t]
        px = prices.get(t)
        if px is not None:
            r = daily_watch.revalue(c, px, as_of)
            row["window"] = daily_watch.window_distance(px, r["decision"]["buy_window"])
        else:
            row["window"] = "no close"
        out.append(row)
    out.sort(key=lambda x: (x["change"] if x["change"] is not None else 9, x["ticker"]))
    return out


def freshness(master, mods, as_of, cfg):
    limit = cfg["targets"]["out_of_date_days"]
    rows = []
    for t, c in sorted(mods.items()):
        d = _d(c.get("price_date"))
        if not d:
            rows.append({"ticker": t, "date": None, "age": None, "to30": None, "to90": None, "flag": "MISSING price_date"})
            continue
        age = (as_of - d).days
        to30, to90 = limit - age, daily_watch.STALE_DAYS - age
        flag = ("past 90 days: refresh" if to90 < 0 else "past 30 days: data out of date" if to30 < 0 else
                "30-day mark within 7 days" if to30 <= 7 else "ok")
        rows.append({"ticker": t, "date": d, "age": age, "to30": to30, "to90": to90, "flag": flag})
    return rows


def unvalued_queue(master, as_of, days=WINDOW_DAYS):
    out, undated = [], 0
    for r in master:
        if r["status"] not in UNVALUED:
            continue
        d = _d(r.get("next_event_date"))
        if d is None:
            undated += 1
            continue
        if as_of <= d <= as_of + timedelta(days=days):
            out.append({"ticker": r["ticker"], "status": r["status"], "date": d, "days": (d - as_of).days,
                        "event": r.get("next_event", ""), "next_step": r.get("next_step", "")[:120]})
    return sorted(out, key=lambda x: (x["date"], x["ticker"])), undated


def radar(root=ROOT, as_of=None, days=WINDOW_DAYS):
    root = pathlib.Path(root)
    as_of = as_of or default_as_of(root)
    if as_of is None:
        return {"as_of": None}
    master = _rows(root / "watchlist" / "master.csv")
    calendar = _rows(root / "events" / "calendar.csv")
    history = _rows(root / "watchlist" / "history.csv")
    mods = models(root)
    pf = root / "watchlist" / "prices" / f"{as_of}.csv"
    prices = daily_watch.load_prices(pf) if pf.exists() else {}
    items, passed, expiries = upcoming(master, calendar, mods, as_of, days)
    queue, undated = unvalued_queue(master, as_of, days)
    return {"as_of": as_of, "days": days, "items": items, "passed": passed, "expiries": expiries,
            "velocity": velocity(history, master, mods, as_of, prices, root),
            "freshness": freshness(master, mods, as_of, load_config()), "queue": queue, "undated": undated}


def render(r):
    if r["as_of"] is None:
        return "# Catalyst radar\n\nnone yet: no watchlist/prices/ file.\n"
    L = [f"# Catalyst, velocity and expiry radar as of {r['as_of']}", "",
         "*tools/catalyst_radar.py: from the repo's CSVs and models only; dates labelled est. stay estimates. Research "
         "only, not advice.*", "", f"## 1. Next {r['days']} days", ""]
    if r["items"]:
        L += ["| Date | Days | Ticker | Kind | What | Source |", "|---|---|---|---|---|---|"]
        L += [f"| {x['date']} | {x['days']} | {x['ticker']} | {x['kind']} | {x['what']} | {x['source']} |" for x in r["items"]]
    else:
        L.append("- nothing dated inside the window.")
    for x in r["passed"]:
        L.append(f"- PASSED {x['date']} ({-x['days']} days ago): {x['ticker']} {x['what']} ({x['source']}): record the "
                 "outcome and date the next event.")
    L += ["", "Ethics-exclusion expiries (all, counted down):", ""]
    if r["expiries"]:
        L += ["| Expires | Days left | Ticker | Status | Finding |", "|---|---|---|---|---|"]
        L += [f"| {x['date']} | {x['days']} | {x['ticker']} | {x['status']} | {x['what']} |" for x in r["expiries"]]
    else:
        L.append("- none written in master.csv.")
    L += ["", "## 2. Buy-window velocity (gap to buy-below; negative change = closer to a buy)", "",
          "| Ticker | From | To | Gap then | Gap now | Change | Price-only change | Model changed | Distance to window now |",
          "|---|---|---|---|---|---|---|---|---|"]
    for x in r["velocity"]:
        if x["change"] is None:
            L.append(f"| {x['ticker']} | — | — | — | — | n/a (fewer than 2 history dates) | — | — | {x['window']} |")
        else:
            po = f"{x['price_only'] * 100:+.1f} pts" if x["price_only"] is not None else "n/a"
            L.append(f"| {x['ticker']} | {x['from']} | {x['to']} | {x['gap0']:+.1%} | {x['gap1']:+.1%} | "
                     f"{x['change'] * 100:+.1f} pts | {po} | {'yes' if x['model_changed'] else 'no'} | {x['window']} |")
    L += ["", "*Price-only change holds today's buy-below fixed: (close now - close then) / buy-below now. The rest of the "
          "change is the model: Model changed = buy-below moved 1% or more between the two dates.*"]
    L += ["", "## 3. Research freshness and the unvalued queue", "",
          "| Ticker | Research price date | Age (days) | Days to the 30-day mark | Days to the 90-day refresh | Flag |",
          "|---|---|---|---|---|---|"]
    for x in r["freshness"]:
        L.append(f"| {x['ticker']} | {x['date'] or 'MISSING'} | {x['age'] if x['age'] is not None else 'n/a'} | "
                 f"{x['to30'] if x['to30'] is not None else 'n/a'} | {x['to90'] if x['to90'] is not None else 'n/a'} | {x['flag']} |")
    L += ["", "*The daily run re-prices every model at the day's close, so gate 1 passes while the price file is fresh; "
          "the 30-day mark is when the research behind the model counts as out of date (config targets.out_of_date_days).*", ""]
    if r["queue"]:
        L += ["Unvalued names with an event inside the window:", "", "| Date | Days | Ticker | Status | Event | Next step |",
              "|---|---|---|---|---|---|"]
        L += [f"| {x['date']} | {x['days']} | {x['ticker']} | {x['status']} | {x['event']} | {x['next_step']} |" for x in r["queue"]]
    else:
        L.append("- No unvalued name has an event inside the window.")
    L += ["", f"- Unvalued names with no event date: {r['undated']}.", ""]
    return "\n".join(L)


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--as-of", type=date.fromisoformat)
    ap.add_argument("--days", type=int, default=WINDOW_DAYS)
    a = ap.parse_args(argv[1:])
    print(render(radar(ROOT, a.as_of, a.days)), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
