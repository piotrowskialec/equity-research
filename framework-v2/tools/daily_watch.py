"""Daily watchlist run: re-price every valued name at the latest close and find the discrepancies.

    python3 tools/daily_watch.py [watchlist/prices/YYYY-MM-DD.csv]

Inputs:
  watchlist/master.csv              every name ever researched, with status and next step
  watchlist/prices/<date>.csv       closes for that day (ticker,close,day_value_mn,source), from
                                    one Massive grouped daily bar; default: the latest file
  watchlist/compounder_scores.csv   business-quality tier and score (tools/compounder.py); once any
                                    valued name is scored, the table adds "To window" and "Quality"
  coverage/<TICKER>/model.json      the engine inputs for valued names
Outputs:
  watchlist/daily/<date>.md         ranked discrepancies, alerts, open items
  watchlist/history.csv             one row per valued name per day (appended; never edited)

The engine re-runs each model with only the price and price date replaced, so levels always come
from the engine, never from typed numbers. Fundamentals don't change here: when an alert says
"refresh", run the valuation-3y skill.
"""
import copy
import csv
import json
import pathlib
import sys
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.__main__ import run  # noqa: E402
from engine.common import window_text  # noqa: E402

sys.path.insert(0, str(ROOT / "tools"))
import compounder  # noqa: E402

WATCH = ROOT / "watchlist"
NEAR = 0.10          # within 10% of buy-below
BIG_MOVE = 0.15      # a move this large since the research price needs a cause
STALE_DAYS = 90      # fundamentals older than this need a refresh
EVENT_DAYS = 30      # an event this close needs the options-implied move
MONTHS = ("january", "february", "march", "april", "may ", "june", "july", "august", "september",
          "october", "november", "december")
HISTORY_FIELDS = ["date", "ticker", "price", "buy_below", "trim_above", "expected", "compounded",
                  "worst", "rating", "gap_to_buy_below", "model_price_date"]


def load_prices_checked(path):
    """(ticker -> close, problems). A row whose close is blank, not a number or not positive is reported as a data
    problem and left out, never a traceback (fixed 2026-12-02: one bad cell stopped the whole daily run)."""
    prices, problems = {}, []
    with open(path, newline="") as fh:
        for i, r in enumerate(csv.DictReader(fh), 2):
            t = (r.get("ticker") or "").strip()
            raw = (r.get("close") or "").strip()
            try:
                close = float(raw)
            except ValueError:
                close = None
            if not t or close is None or not close > 0:
                problems.append(f"{pathlib.Path(path).name} line {i}: bad row (ticker {t!r}, close {raw!r}); skipped")
                continue
            prices[t] = close
    return prices, problems


def load_prices(path):
    return load_prices_checked(path)[0]


def load_master(path=WATCH / "master.csv"):
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def latest_prices_file():
    files = sorted((WATCH / "prices").glob("*.csv"))
    if not files:
        sys.exit("DATA PROBLEM: no price file in watchlist/prices/ (save the day's closes first: DAILY_ROUTINE step 3)")
    return files[-1]


def revalue(model, price, day):
    """Engine result for the model at a new price (fundamentals unchanged)."""
    c = copy.deepcopy(model)
    c["price"], c["price_date"] = price, day.isoformat()
    _, _, r = run(c, today=day)
    return r


def alerts_for(t, model, r, price, day, prev_price=None):
    """Plain-language alerts for one valued name. Order: most actionable first."""
    out = []
    d = r["decision"]
    failed = [n for n, ok, _ in d["gates"] if not ok]
    gap = price / r["buy_below"] - 1
    w = d["buy_window"]
    if d["rating"] == "BUY":
        out.append("BUY: every gate passes at today's price. Re-check the report and size before acting")
    elif w["exists"] and (w["low"] or 0) <= price <= w["high"]:
        out.append("IN BUY WINDOW, blocked by: " + "; ".join(failed))
    elif w["exists"] and price > w["high"] and price / w["high"] - 1 <= NEAR:
        out.append(f"NEAR BUY WINDOW: {price / w['high'] - 1:.1%} above its top ({window_text(w, ' to ')})")
    elif w["exists"] and w["low"] is not None and price < w["low"]:
        out.append(f"BELOW BUY WINDOW ({w['low']:.2f}): the Bad case is no longer as bad as the real drawdown; rebuild it")
    elif not w["exists"] and gap <= NEAR:
        out.append(f"NO BUY PRICE although {gap:.1%} from buy-below: {w['why']}")
    if price >= r["trim_above"]:
        out.append(f"ABOVE TRIM LEVEL: price {price:.2f} >= {r['trim_above']:.2f}, so expected return is under "
                   "5%/yr; trim if held, otherwise nothing to do")
    move = price / model["price"] - 1
    if abs(move) >= BIG_MOVE:
        out.append(f"BIG MOVE: {move:+.1%} since research price {model['price']} ({model.get('price_date')}); "
                   "find the cause before trusting the levels")
    if prev_price and abs(price / prev_price - 1) >= 0.08:
        out.append(f"DAY MOVE: {price / prev_price - 1:+.1%} since the last run; find the cause")
    try:
        ev = date.fromisoformat(model.get("next_event_date", ""))
        days = (ev - day).days
        if days < 0:
            out.append(f"EVENT PASSED ({ev}): record the outcome in events/scorecard.csv and refresh the model")
        elif days <= EVENT_DAYS and model.get("implied_move") is None:
            out.append(f"EVENT IN {days} DAYS ({ev}): measure the options-implied move")
    except ValueError:
        out.append("NO EVENT DATE in the model")
    try:
        age = (day - date.fromisoformat(model["price_date"])).days
        if age > STALE_DAYS:
            out.append(f"STALE RESEARCH: model priced {age} days ago; refresh fundamentals")
    except (KeyError, ValueError):
        pass
    return out


def unvalued_alerts(row, day, price=None, prev=None):
    """Day moves and dated events on names we track but haven't valued (out-of-universe names skipped)."""
    if row["status"] in ("OUT_OF_UNIVERSE", "EXCLUDED"):
        return []
    out = []
    if price and prev and abs(price / prev - 1) >= 0.08:
        out.append(f"DAY MOVE: {price / prev - 1:+.1%} since the last price file; find the cause")
    if not row.get("next_event_date"):
        text = row.get("next_event", "").lower()
        if any(m in text for m in MONTHS):
            # Added 2026-11-27: KURA's "ASH 2026 ... early December" had no date, so no alert ever fired.
            out.append(f"UNDATED EVENT ({row['next_event']}): it names a month but master.csv has no "
                       "next_event_date, so the 30-day alert can't fire; date it (labelled est.)")
        return out
    try:
        days = (date.fromisoformat(row["next_event_date"]) - day).days
    except ValueError:
        return [f"BAD EVENT DATE in master.csv: {row['next_event_date']}"]
    if days < 0:
        out.append(f"EVENT PASSED ({row['next_event_date']}, {row['next_event']}): update master.csv")
    elif days <= EVENT_DAYS:
        out.append(f"EVENT IN {days} DAYS ({row['next_event_date']}, {row['next_event']}): not valued, "
                   "so no view; value before it or note why not")
    return out


def previous_file_prices(day):
    """Closes from the latest price file before `day` (covers every tracked name, valued or not)."""
    files = [f for f in sorted((WATCH / "prices").glob("*.csv")) if f.stem < day.isoformat()]
    return load_prices(files[-1]) if files else {}


def previous_prices(day):
    """Each ticker's price from the last history row before `day`."""
    hist = WATCH / "history.csv"
    prev = {}
    if hist.exists():
        with open(hist, newline="") as fh:
            for r in csv.DictReader(fh):
                if r["date"] < day.isoformat():
                    prev[r["ticker"]] = float(r["price"])
    return prev


def consistency(t, model, price, day):
    """A model priced on the same day as the price file must agree with it (catches typing errors)."""
    if model.get("price_date") == day.isoformat() and abs(model["price"] - price) > 0.005:
        return f"{t}: model price {model['price']} on {day} disagrees with the price file ({price})"
    return None


def build(prices_path):
    day = date.fromisoformat(pathlib.Path(prices_path).stem)
    prices, problems = load_prices_checked(prices_path)
    master = load_master()
    prev = previous_prices(day)
    prev_all = previous_file_prices(day)
    valued, unvalued = [], []
    for row in master:
        t = row["ticker"]
        mp = ROOT / "coverage" / t / "model.json"
        if t not in prices:
            if row["status"] in ("OUT_OF_UNIVERSE", "EXCLUDED"):
                unvalued.append({"row": row, "price": None})  # not tracked daily: no price needed
            else:
                problems.append(f"{t}: no price in {pathlib.Path(prices_path).name}")
            continue
        price = prices[t]
        if mp.exists() and row["status"] in ("RATED", "FIRST_PASS"):
            try:
                model = json.loads(mp.read_text())
            except json.JSONDecodeError as e:
                problems.append(f"{t}: coverage/{t}/model.json is not valid JSON ({e}); not re-priced")
                continue
            msg = consistency(t, model, price, day)
            if msg:
                problems.append(msg)
            try:
                r = revalue(model, price, day)
            except (KeyError, TypeError, ValueError, ZeroDivisionError) as e:
                # One broken model is a data problem for that name, not the end of the run (2026-12-02).
                problems.append(f"{t}: engine error on coverage/{t}/model.json: {type(e).__name__}: {e}")
                continue
            valued.append({"row": row, "model": model, "r": r, "price": price,
                           "gap": price / r["buy_below"] - 1,
                           "alerts": alerts_for(t, model, r, price, day, prev.get(t))})
        else:
            unvalued.append({"row": row, "price": price, "prev": prev_all.get(t)})
    valued.sort(key=lambda v: v["gap"])
    for row in master:
        mp = ROOT / "coverage" / row["ticker"] / "model.json"
        if row["status"] in ("RATED", "FIRST_PASS") and not mp.exists():
            problems.append(f"{row['ticker']}: status {row['status']} but no coverage model")
    return day, valued, unvalued, problems


def history_rows(day, valued):
    return [{"date": day.isoformat(), "ticker": v["row"]["ticker"], "price": v["price"],
             "buy_below": round(v["r"]["buy_below"], 2), "trim_above": round(v["r"]["trim_above"], 2),
             "expected": round(v["r"]["expected_return_per_year"], 4),
             "compounded": round(v["r"]["compounded_return_per_year"], 4),
             "worst": round(v["r"]["worst_total_return"], 4), "rating": v["r"]["decision"]["rating"],
             "gap_to_buy_below": round(v["gap"], 4), "model_price_date": v["model"].get("price_date")}
            for v in valued]


def append_history(rows):
    """Append today's rows; a day already in the file is not written twice."""
    hist = WATCH / "history.csv"
    have = set()
    if hist.exists():
        with open(hist, newline="") as fh:
            have = {(r["date"], r["ticker"]) for r in csv.DictReader(fh)}
    new = [r for r in rows if (r["date"], r["ticker"]) not in have]
    write_header = not hist.exists()
    with open(hist, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=HISTORY_FIELDS)
        if write_header:
            w.writeheader()
        w.writerows(new)
    return len(new)


def window_distance(price, w):
    """How far the price is from the engine's buy window, in plain words."""
    if not w["exists"]:
        return "none"
    if price > w["high"]:
        return f"{price / w['high'] - 1:+.1%} above top"
    if w.get("low") is not None and price < w["low"]:
        return f"{price / w['low'] - 1:+.1%} below floor"
    return "in window"


def load_scores(path=WATCH / "compounder_scores.csv"):
    """ticker -> current compounder row (empty if the ledger doesn't exist)."""
    return compounder.latest(compounder.read_rows(path))


def report(day, valued, unvalued, problems, scores=None):
    L = [f"# Watchlist: {day}", "",
         f"*Closes from `watchlist/prices/{day}.csv`. Levels from a fresh engine run at that price "
         "(fundamentals as of each model's research date). Research only, not advice.*", ""]
    buys = [v for v in valued if v["r"]["decision"]["rating"] == "BUY"]
    L += ["## Bottom line", "",
          (f"**{len(buys)} BUY:** " + ", ".join(v["row"]["ticker"] for v in buys)) if buys
          else "**No BUY today.** Every valued name fails at least one gate.", ""]
    alerts = [(v["row"]["ticker"], a) for v in valued for a in v["alerts"]]
    alerts += [(u["row"]["ticker"], a) for u in unvalued
               for a in unvalued_alerts(u["row"], day, u.get("price"), u.get("prev"))]
    L += ["## Alerts (most actionable first)", ""]
    L += [f"- **{t}**: {a}" for t, a in alerts] or ["- none"]
    scores = scores or {}
    # The quality columns appear only once a valued name is scored, so an all-Unscored ledger leaves
    # the report exactly as it was (added 2026-11-28; keeps same-day re-runs byte-identical).
    quality = any(compounder.label(scores.get(v["row"]["ticker"])) for v in valued)
    L += ["", "## Discrepancies: price vs value, closest to a buy first", ""]
    if quality:
        L += ["| Ticker | Status | Price | Buy below | Gap | Buy window | To window | Quality | Trim above | "
              "Expected / compounded per yr | Worst | Failed gates |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    else:
        L += ["| Ticker | Status | Price | Buy below | Gap | Buy window | Trim above | Expected / compounded per yr | Worst | Failed gates |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for v in valued:
        r = v["r"]
        failed = ", ".join(n for n, ok, _ in r["decision"]["gates"] if not ok) or "none"
        w = r["decision"]["buy_window"]
        win = window_text(w)
        if quality:
            q = compounder.label(scores.get(v["row"]["ticker"])) or compounder.UNSCORED
            win += f" | {window_distance(v['price'], w)} | {q}"
        L.append(f"| {v['row']['ticker']} | {v['row']['status']} | {v['price']:.2f} | {r['buy_below']:.2f} | "
                 f"{v['gap']:+.1%} | {win} | {r['trim_above']:.2f} | {r['expected_return_per_year']:.1%} / "
                 f"{r['compounded_return_per_year']:.1%} | {r['worst_total_return']:.0%} | {failed} |")
    L += ["", "*Gap = price ÷ buy-below − 1. Buy window = the prices at which buy-below, the compounded-return floor "
          "and the drawdown gate all pass at once; \"none\" means no price can make it a BUY with today's Bad case.*", "",
          "## Not valued yet", "", "| Ticker | Status | Price | Worst 2-yr fall (since) | Next event | Next step |", "|---|---|---|---|---|---|"]
    order = {"NOT_ENOUGH_EVIDENCE": 0, "CANDIDATE": 1, "LEGACY_REVALUE": 2, "OUT_OF_UNIVERSE": 3, "EXCLUDED": 4}
    for u in sorted(unvalued, key=lambda u: (order.get(u["row"]["status"], 9), u["row"]["ticker"])):
        row = u["row"]
        ev = " ".join(x for x in (row["next_event_date"], row["next_event"]) if x) or "—"
        px = f"{u['price']:.2f}" if u["price"] is not None else "—"
        ddv = row.get("worst_drawdown_2y")
        ddc = f"{float(ddv):.0%} ({row.get('drawdown_since')})" if ddv not in (None, "") else "—"
        L.append(f"| {row['ticker']} | {row['status']} | {px} | {ddc} | {ev} | {row['next_step']} |")
    L += ["", "## Open items on valued names", ""]
    L += [f"- **{v['row']['ticker']}**: {v['row']['next_step']}" for v in valued if v["row"]["next_step"]]
    L += ["", "## Data problems", ""]
    L += [f"- {p}" for p in problems] or ["- none"]
    L += [""]
    return "\n".join(L) + HAND_TEMPLATE


# Sections below this line are written by hand during the run (not by this tool). A re-run on the
# same day regenerates everything above them and keeps them as they are, so nothing learned is lost.
PLACEHOLDER = "(fill in"
HAND_SECTIONS = {
    "## Step taken forward today":
        "- (fill in: the one open item done today, what it found, and which files changed; "
        "update its `next_step` in `master.csv`)",
    "## Mistakes found and fixed today":
        "- (fill in: what went wrong, the rule or code fix, and the commit; then add it to "
        "`../docs/lessons-learned.md`. Write \"none found\" if none)",
}
HAND_TEMPLATE = "".join(f"{h}\n\n{body}\n\n" for h, body in HAND_SECTIONS.items())


def merge_report(generated, old_text):
    """Today's generated report, keeping the hand-written sections of an earlier version of it.

    Everything from the first hand heading on is kept as written; a hand heading the old version
    lacks gets its template placed before it."""
    starts = [old_text.find(h) for h in HAND_SECTIONS if old_text and h in old_text]
    if not starts:
        return generated
    tail = old_text[min(starts):]
    head = generated[:generated.index(next(iter(HAND_SECTIONS)))]
    missing = "".join(f"{h}\n\n{body}\n\n" for h, body in HAND_SECTIONS.items() if h not in tail)
    return head + missing + tail


def main(argv):
    path = pathlib.Path(argv[1]) if len(argv) > 1 else latest_prices_file()
    day, valued, unvalued, problems = build(path)
    out = WATCH / "daily" / f"{day}.md"
    old = out.read_text() if out.exists() else None
    out.write_text(merge_report(report(day, valued, unvalued, problems, load_scores()), old))
    n = append_history(history_rows(day, valued))
    print(f"Wrote {out.relative_to(ROOT)} ({len(valued)} valued, {len(unvalued)} not valued, "
          f"{len(problems)} data problem(s)); {n} history row(s) added")
    for p in problems:
        print("DATA PROBLEM:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
