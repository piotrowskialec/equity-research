#!/usr/bin/env python3
"""Strategy library — one API every research strategy plugs into.

Born Dec 19, 2026, under Alec's commission to build the documents
folder, strategy library, walk-forward research, champion selection,
and paper forward testing as one self-running project.

A strategy is: a name, a plain-English thesis, a status
(shadow / paper / champion / retired), and a picks function that
takes one screen snapshot (list of row dicts) and returns tickers.
Everything downstream — walk-forward, paper marking, dashboard —
speaks only this API, so strategies stay comparable.

Evidence rules (quant theory map, Nov 4, 2026):
  R1  every performance claim carries a Sharpe t-stat; |t| >= 2
  R2  best-of-N carries the deflated-Sharpe threshold (2.27)
  R5  log returns for aggregation
Champion rule: >= 12 walk-forward windows AND Sharpe t >= 2.27
(deflated, since we compare several strategies) AND >= 8 weeks of
paper-forward confirmation. Until then: no champion. Paper only —
no real money ever moves through this code.

Subcommands: registry | walkforward | paper-seed | paper-mark | dashboard
"""
import csv
import glob
import json
import math
import os
import statistics
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

CT = ZoneInfo("America/Chicago")
DOCS = os.path.expanduser("~/workspace/documents")
GRADING = os.path.expanduser("~/workspace/grading")
SNAP_BASE = os.path.join(GRADING, "screener_daily")
REGISTRY = os.path.join(DOCS, "strategy_library", "registry.json")
WF_OUT = os.path.join(DOCS, "research", "walkforward_latest.json")
PAPER = os.path.join(DOCS, "paper", "paper_ledger.json")
DASH = os.path.join(DOCS, "dashboard", "dashboard_data.json")

EXCLUDED = set()  # mandate exclusions loaded locally; never published


def fnum(v):
    try:
        x = float(v)
        return x if math.isfinite(x) else None
    except (TypeError, ValueError):
        return None


def top_by(rows, key, n=20):
    cand = [r for r in rows
            if r.get("status") == "SCREENING"
            and r["ticker"] not in EXCLUDED
            and fnum(r.get(key)) is not None
            and (fnum(r.get("price")) or 0) > 0]
    cand.sort(key=lambda r: fnum(r[key]), reverse=True)
    return [r["ticker"] for r in cand[:n]]


def graded_accumulate_picks(rows):
    """ACCUMULATE names from GRADES_REPORT.md (static list).
    Caveat: current grades applied to earlier snapshots carry
    look-ahead; walk-forward windows for this strategy are
    indicative only until paper-forward marks accumulate."""
    report = os.path.join(GRADING, "grades_run2", "GRADES_REPORT.md")
    names = []
    try:
        with open(report) as fh:
            for line in fh:
                parts = [p.strip() for p in line.split("|")]
                if (len(parts) > 11 and "ACCUMULATE" in parts
                        and parts[1] and parts[1].isalpha()
                        and parts[1] not in EXCLUDED):
                    names.append(parts[1])
    except Exception:
        return []
    present = {r["ticker"] for r in rows}
    return [t for t in names if t in present]


def universe_picks(rows):
    return [r["ticker"] for r in rows
            if r.get("status") == "SCREENING"
            and r["ticker"] not in EXCLUDED
            and (fnum(r.get("price")) or 0) > 0]


def top_by_product(rows, key_a, key_b, n=20, filt=None):
    cand = []
    for r in rows:
        if r.get("status") != "SCREENING" or r["ticker"] in EXCLUDED:
            continue
        a, b = fnum(r.get(key_a)), fnum(r.get(key_b))
        if a is None or b is None or (fnum(r.get("price")) or 0) <= 0:
            continue
        if filt and not filt(r):
            continue
        cand.append((a * b, r["ticker"]))
    cand.sort(reverse=True)
    return [t for _, t in cand[:n]]


STRATEGIES = {
    "universe_equal_weight": {
        "thesis": "Benchmark: equal-weight every SCREENING name. "
                  "Strategies must beat this, not just rise.",
        "status": "benchmark",
        "picks": universe_picks,
    },
    "screen_top20": {
        "thesis": "The screen's composite score (cash yield, growth, "
                  "risk deductions) identifies durable cash "
                  "compounders before the crowd prices them.",
        "status": "paper",
        "picks": lambda rows: top_by(rows, "screen_score"),
    },
    "screen_er_top20": {
        "thesis": "Ranking by modeled expected return (yield + "
                  "growth, capped) beats the composite score.",
        "status": "paper",
        "picks": lambda rows: top_by(rows, "er"),
    },
    "fcf_yield_top20": {
        "thesis": "Pure owner-FCF yield, no growth credit, is the "
                  "most reliable leg — cash today over promises.",
        "status": "paper",
        "picks": lambda rows: top_by(rows, "fcf_yield"),
    },
    "graded_accumulate": {
        "thesis": "v2-graded ACCUMULATE names (moat + durability + "
                  "cash checks) outperform screen-only names.",
        "status": "paper",
        "picks": graded_accumulate_picks,
    },
    "quality_tilt": {
        "thesis": "FCF yield weighted by owner-FCF margin: cheap "
                  "cash flow that is also durable cash flow.",
        "status": "paper",
        "picks": lambda rows: top_by_product(
            rows, "fcf_yield", "owner_fcf_margin"),
    },
    "low_leverage_fcf": {
        "thesis": "Top FCF yield among low-leverage balance sheets "
                  "(leverage < 1): yield without permanent-loss risk.",
        "status": "paper",
        "picks": lambda rows: top_by(
            [r for r in rows
             if (fnum(r.get("leverage")) is not None
                 and fnum(r.get("leverage")) < 1)],
            "fcf_yield"),
    },
    "margin_top20": {
        "thesis": "Pure owner-FCF margin ranking: the most "
                  "cash-generative business models win.",
        "status": "paper",
        "picks": lambda rows: top_by(rows, "owner_fcf_margin"),
    },
    "feroldi_phase": {
        "thesis": "Phase-first valuation (multiple by lifecycle "
                  "phase, P/S band fallback) finds mispriced "
                  "compounders the FCF lens rejects.",
        "status": "shadow",
        "picks": None,
    },
    "catalyst_event": {
        "thesis": "Dated catalysts that decide future profit, "
                  "verified from company releases, mark the entries "
                  "that matter (tracked in the catalyst ledger).",
        "status": "shadow",
        "picks": None,
    },
}


def snapshots():
    """Valid screen snapshots, oldest first: (date, rows_by_ticker)."""
    out, skipped = [], []
    for day in sorted(os.listdir(SNAP_BASE)):
        dpath = os.path.join(SNAP_BASE, day)
        if not os.path.isdir(dpath) or len(day) != 10:
            continue
        best = None
        for csv_path in sorted(glob.glob(os.path.join(
                dpath, "*", "screener_results.csv"))):
            rows = {}
            try:
                with open(csv_path, newline="") as fh:
                    for row in csv.DictReader(fh):
                        rows[row["ticker"]] = row
            except Exception:
                continue
            ranked = sum(1 for r in rows.values()
                         if r.get("status") == "SCREENING")
            if best is None or ranked > best[0]:
                best = (ranked, rows, csv_path)
        if best and best[0] >= 200:
            out.append((day, best[1]))
        else:
            skipped.append(day)
    return out, skipped


def spearman(xs, ys):
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r
    if len(xs) < 10:
        return None
    rx, ry = ranks(xs), ranks(ys)
    mx, my = statistics.mean(rx), statistics.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx)
                    * sum((b - my) ** 2 for b in ry))
    return num / den if den else None


def information_coefficient(snaps, key="screen_score"):
    """Per-window rank correlation of the ranking signal vs forward
    return — the direct test of whether the ranking carries signal."""
    ics = []
    for (d0, rows0), (d1, rows1) in zip(snaps, snaps[1:]):
        xs, ys = [], []
        for tk, r in rows0.items():
            if r.get("status") != "SCREENING" or tk in EXCLUDED:
                continue
            sig = fnum(r.get(key))
            p0, p1 = fnum(r.get("price")), fnum(rows1.get(tk, {}).get("price"))
            if sig is None or not p0 or not p1 or p0 <= 0 or p1 <= 0:
                continue
            xs.append(sig)
            ys.append(math.log(p1 / p0))
        ic = spearman(xs, ys)
        if ic is not None:
            ics.append({"from": d0, "to": d1, "n": len(xs),
                        "ic": round(ic, 4)})
    vals = [w["ic"] for w in ics]
    out = {"signal": key, "windows": len(vals), "per_window": ics}
    if len(vals) >= 3 and statistics.pstdev(vals) > 0:
        out["mean_ic"] = round(statistics.mean(vals), 4)
        out["ic_t"] = round(statistics.mean(vals)
                            / statistics.pstdev(vals)
                            * math.sqrt(len(vals)), 4)
    return out


def walkforward():
    snaps, skipped = snapshots()
    results = {}
    for name, strat in STRATEGIES.items():
        if strat["picks"] is None:
            results[name] = {"status": strat["status"],
                             "windows": 0,
                             "note": "no snapshot signal yet"}
            continue
        window_rets = []
        for (d0, rows0), (d1, rows1) in zip(snaps, snaps[1:]):
            picks = strat["picks"](list(rows0.values()))
            rets = []
            for tk in picks:
                p0 = fnum(rows0.get(tk, {}).get("price"))
                p1 = fnum(rows1.get(tk, {}).get("price"))
                if p0 and p1 and p0 > 0 and p1 > 0:
                    rets.append(math.log(p1 / p0))
            if len(rets) >= 10:
                window_rets.append({
                    "from": d0, "to": d1, "n": len(rets),
                    "log_return": round(statistics.mean(rets), 6)})
        vals = [w["log_return"] for w in window_rets]
        entry = {"status": strat["status"], "windows": len(vals),
                 "window_returns": window_rets}
        if len(vals) >= 3 and statistics.pstdev(vals) > 0:
            mean = statistics.mean(vals)
            sd = statistics.pstdev(vals)
            sharpe = mean / sd
            # Probabilistic Sharpe ratio vs 0 (Bailey & Lopez de
            # Prado), normal approximation.
            psr_z = sharpe * math.sqrt(len(vals))
            psr = 0.5 * (1 + math.erf(psr_z / math.sqrt(2)))
            # Max drawdown on cumulative log-return path.
            cum, peak, maxdd = 0.0, 0.0, 0.0
            for v in vals:
                cum += v
                peak = max(peak, cum)
                maxdd = min(maxdd, cum - peak)
            entry.update({
                "mean_window_log_return": round(mean, 6),
                "window_sd": round(sd, 6),
                "sharpe_per_window": round(sharpe, 4),
                "sharpe_t": round(sharpe * math.sqrt(len(vals)), 4),
                "psr_vs_zero": round(psr, 4),
                "cumulative_log_return": round(sum(vals), 6),
                "max_drawdown_log": round(maxdd, 6),
            })
        results[name] = entry
    # Excess vs benchmark + hit rate, window-aligned.
    bench = {w["from"]: w["log_return"] for w in
             results.get("universe_equal_weight", {}).get(
                 "window_returns", [])}
    for name, r in results.items():
        if name == "universe_equal_weight" or not r.get("window_returns"):
            continue
        excess = [w["log_return"] - bench[w["from"]]
                  for w in r["window_returns"] if w["from"] in bench]
        if len(excess) >= 3 and statistics.pstdev(excess) > 0:
            r["excess_mean"] = round(statistics.mean(excess), 6)
            r["excess_t"] = round(statistics.mean(excess)
                                  / statistics.pstdev(excess)
                                  * math.sqrt(len(excess)), 4)
            r["hit_rate_vs_benchmark"] = round(
                sum(1 for e in excess if e > 0) / len(excess), 4)
    champion = select_champion(results)
    payload = {
        "generated": datetime.now(CT).isoformat(timespec="seconds"),
        "snapshots_used": [d for d, _ in snaps],
        "snapshots_skipped_invalid": skipped,
        "caveats": [
            "Equal-weight, no costs, no dividends; snapshot prices "
            "are single-source (yfinance) settled closes.",
            "Universe changed Nov 24, 2026 (2,002 tickers); windows "
            "spanning the change mix universes.",
            "Short, irregular windows: this is process evidence, "
            "not proof. R1/R2 gates apply before any claim.",
        ],
        "strategies": results,
        "information_coefficient": {
            k: information_coefficient(snaps, k)
            for k in ("screen_score", "er", "fcf_yield",
                      "owner_fcf_margin")},
        "champion": champion,
    }
    os.makedirs(os.path.dirname(WF_OUT), exist_ok=True)
    with open(WF_OUT, "w") as fh:
        json.dump(payload, fh, indent=1)
    return payload


def select_champion(results):
    """Codified champion rule. Returns name or None with reasons."""
    eligible = []
    for name, r in results.items():
        if r.get("status") == "benchmark":
            continue
        if (r.get("windows", 0) >= 12
                and (r.get("sharpe_t") or 0) >= 2.27):
            eligible.append((r["sharpe_t"], name))
    if not eligible:
        return {"name": None,
                "reason": "no strategy clears >=12 windows and "
                          "deflated Sharpe t >= 2.27; paper-forward "
                          "confirmation (>=8 weeks) also required"}
    eligible.sort(reverse=True)
    return {"name": None,
            "reason": f"{eligible[0][1]} clears walk-forward gates "
                      f"(t={eligible[0][0]}); awaiting >=8 weeks "
                      f"paper-forward confirmation"}


def latest_snapshot():
    snaps, _ = snapshots()
    return snaps[-1] if snaps else (None, {})


def paper_seed():
    day, rows = latest_snapshot()
    ledger = {"seeded": day, "note": "PAPER ONLY — hypothetical "
              "equal-weight portfolios, marked to Friday closes. "
              "No real money, no trades.",
              "portfolios": {}}
    for name, strat in STRATEGIES.items():
        if strat["picks"] is None or strat["status"] not in (
                "paper", "benchmark"):
            continue
        picks = strat["picks"](list(rows.values()))
        ledger["portfolios"][name] = {
            "inception": day,
            "holdings": {tk: fnum(rows[tk]["price"]) for tk in picks},
            "marks": [{"date": day, "value": 1.0}],
        }
    os.makedirs(os.path.dirname(PAPER), exist_ok=True)
    with open(PAPER, "w") as fh:
        json.dump(ledger, fh, indent=1)
    return ledger


def paper_mark():
    if not os.path.exists(PAPER):
        return paper_seed()
    with open(PAPER) as fh:
        ledger = json.load(fh)
    day, rows = latest_snapshot()
    # Seed any newly registered paper/benchmark strategies.
    for name, strat in STRATEGIES.items():
        if (strat["picks"] is not None
                and strat["status"] in ("paper", "benchmark")
                and name not in ledger["portfolios"]):
            picks = strat["picks"](list(rows.values()))
            ledger["portfolios"][name] = {
                "inception": day,
                "holdings": {tk: fnum(rows[tk]["price"])
                             for tk in picks},
                "marks": [{"date": day, "value": 1.0}],
            }
    for name, pf in ledger["portfolios"].items():
        if pf["marks"] and pf["marks"][-1]["date"] == day:
            continue
        rets = []
        for tk, p0 in pf["holdings"].items():
            p1 = fnum(rows.get(tk, {}).get("price"))
            if p0 and p1:
                rets.append(p1 / p0)
        if rets:
            pf["marks"].append({
                "date": day,
                "value": round(statistics.mean(rets), 6),
                "n_priced": len(rets)})
    with open(PAPER, "w") as fh:
        json.dump(ledger, fh, indent=1)
    return ledger


def dashboard():
    health = []
    hpath = os.path.join(GRADING, "weekly_desk", "health_ledger.jsonl")
    if os.path.exists(hpath):
        with open(hpath) as fh:
            health = [json.loads(ln) for ln in fh if ln.strip()][-8:]
    wf = None
    if os.path.exists(WF_OUT):
        with open(WF_OUT) as fh:
            wf = json.load(fh)
    paper = None
    if os.path.exists(PAPER):
        with open(PAPER) as fh:
            paper = json.load(fh)
    payload = {
        "generated": datetime.now(CT).isoformat(timespec="seconds"),
        "health": health,
        "walkforward": wf,
        "paper": paper,
        "strategies": {k: {"thesis": v["thesis"],
                           "status": v["status"]}
                       for k, v in STRATEGIES.items()},
    }
    os.makedirs(os.path.dirname(DASH), exist_ok=True)
    with open(DASH, "w") as fh:
        json.dump(payload, fh, indent=1)
    return payload


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "registry"
    if cmd in ("--help", "-h", "help"):
        print("usage: strategy_library.py "
              "[registry|walkforward|paper-seed|paper-mark|dashboard]")
        return 0
    if cmd == "registry":
        reg = {k: {"thesis": v["thesis"], "status": v["status"],
                   "has_snapshot_signal": v["picks"] is not None}
               for k, v in STRATEGIES.items()}
        os.makedirs(os.path.dirname(REGISTRY), exist_ok=True)
        with open(REGISTRY, "w") as fh:
            json.dump(reg, fh, indent=1)
        for k, v in reg.items():
            print(f"{k}: {v['status']}"
                  f"{'' if v['has_snapshot_signal'] else ' (no signal yet)'}")
    elif cmd == "walkforward":
        p = walkforward()
        print(f"snapshots used: {len(p['snapshots_used'])} "
              f"({p['snapshots_used'][0]}..{p['snapshots_used'][-1]}), "
              f"skipped invalid: {p['snapshots_skipped_invalid']}")
        for name, r in p["strategies"].items():
            print(f"{name}: windows={r['windows']} "
                  f"mean={r.get('mean_window_log_return')} "
                  f"sharpe_t={r.get('sharpe_t')} "
                  f"excess={r.get('excess_mean')} "
                  f"excess_t={r.get('excess_t')} "
                  f"hit={r.get('hit_rate_vs_benchmark')} "
                  f"psr={r.get('psr_vs_zero')} "
                  f"maxdd={r.get('max_drawdown_log')}")
        for sig, ic in p["information_coefficient"].items():
            print(f"IC[{sig}]: mean={ic.get('mean_ic')} "
                  f"t={ic.get('ic_t')} windows={ic['windows']}")
        print(f"champion: {p['champion']['name']} — "
              f"{p['champion']['reason']}")
    elif cmd == "paper-seed":
        led = paper_seed()
        for name, pf in led["portfolios"].items():
            print(f"{name}: {len(pf['holdings'])} holdings "
                  f"from {pf['inception']}")
    elif cmd == "paper-mark":
        led = paper_mark()
        for name, pf in led["portfolios"].items():
            last = pf["marks"][-1]
            print(f"{name}: value={last['value']} at {last['date']} "
                  f"({len(pf['marks'])} marks)")
    elif cmd == "dashboard":
        d = dashboard()
        print(f"dashboard data written: {DASH} "
              f"(health records={len(d['health'])})")
    else:
        print(f"unknown command {cmd}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
