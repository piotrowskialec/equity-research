"""Internal controls over the research desk, tested the way a SOX 404 programme would:
a control matrix, a reproducible sample, test procedures and a deficiency classification.

These controls protect the integrity of the research (not financial reporting): the
ethics gate, risk limits, no look-ahead, a complete experiment ledger, data provenance,
balanced paper books and the research-only boundary. Run:
    python3 -m desk.controls 2026-10-13
"""
import json
import random
import re
import subprocess
import sys
from pathlib import Path

import pandas as pd
import yaml

from desk import accounting, ledger, paper

ROOT = Path(__file__).resolve().parent.parent

MATRIX = [
    # id, description, type, frequency, key, risk, assertion
    ("DC-01", "Ethics gate and exclusions: no excluded ticker or ethics-failed idea reaches an active plan", "Automated", "Per cycle", True, "High", "Occurrence"),
    ("DC-02", "Risk limits: each active plan within risk per idea, notional cap and reward/risk; book within heat and position limits", "Automated", "Per cycle", True, "High", "Valuation"),
    ("DC-03", "No look-ahead: engine and every indicator pass the causality tests", "Automated", "Per change", True, "High", "Accuracy"),
    ("DC-04", "Experiment ledger complete: every decision has its configurations, with commit and data checksum", "Automated", "Per run", True, "Medium", "Completeness"),
    ("DC-05", "Provenance: every candidate evidence item cites a source; history files match the manifest", "IT-dependent manual", "Per cycle", True, "Medium", "Existence"),
    ("DC-06", "Paper books balance: debits equal credits; assets equal capital plus net income", "Automated", "Per update", True, "Medium", "Accuracy"),
    ("DC-07", "Reconciliation: paper book agrees with the journal and the trade plans, with no unexplained items", "IT-dependent manual", "Per cycle", True, "Medium", "Completeness"),
    ("DC-08", "Research-only boundary: no broker, order-routing or live-trading code in the repository", "Automated", "Per change", True, "High", "Occurrence"),
]
BROKER_PATTERNS = [r"alpaca", r"ib_insync", r"ibapi", r"interactive\s*brokers", r"place_order", r"submit_order",
                   r"robinhood", r"ccxt", r"binance\.client", r"tradier", r"\boanda\b"]


def _latest(date):
    return ROOT / "research" / date


def test_ethics(date, cfg):
    plans = json.loads((_latest(date) / "trade_plans.json").read_text())
    excl = {t.upper() for t in cfg["exclusions"]["tickers"]}
    cands = json.loads((_latest(date) / "candidates.json").read_text())
    failed_ids = {c["id"] for c in cands.get("dropped", []) if any("ethics" in i for i in c.get("prescreen_issues", []))}
    sample = [p for p in plans if str(p.get("status")) == "active"]
    ex = [f"{p['asset']} excluded" for p in sample if p["asset"].upper() in excl]
    ex += [f"{p['id']} failed ethics but is active" for p in sample if p["id"] in failed_ids]
    return sample, ex


def test_risk(date, cfg):
    r = cfg["risk"]
    plans = [p for p in json.loads((_latest(date) / "trade_plans.json").read_text()) if str(p.get("status")) == "active"]
    ex = []
    for p in plans:
        if p.get("risk_pct", 0) > r["risk_limit_per_idea"] * 100 + 1e-9:
            ex.append(f"{p['id']} risk {p['risk_pct']}% above limit")
        if p.get("notional_pct", 0) > r["max_notional_per_idea"] * 100 + 1e-9:
            ex.append(f"{p['id']} notional {p['notional_pct']}% above cap")
        rr = abs(p["t1"] - (p["entry_low"] + p["entry_high"]) / 2) / abs((p["entry_low"] + p["entry_high"]) / 2 - p["stop"])
        if rr < r["min_reward_risk"] - 0.05:
            ex.append(f"{p['id']} reward/risk {rr:.2f} at mid-zone below {r['min_reward_risk']}")
    heat = sum(p.get("risk_pct", 0) for p in plans)
    if heat > r["max_portfolio_heat"] * 100:
        ex.append(f"book heat {heat:.2f}% above limit")
    if len(plans) > r["max_positions"]:
        ex.append(f"{len(plans)} active plans above {r['max_positions']}")
    return plans, ex


def test_lookahead():
    out = subprocess.run([sys.executable, "-m", "unittest", "tests.test_desk.IndicatorsAreCausal",
                          "tests.test_desk.Engine.test_no_look_ahead"], cwd=ROOT, capture_output=True, text=True)
    return ["causality and engine tests"], ([] if out.returncode == 0 else [out.stderr.strip().splitlines()[-1]])


def test_ledger():
    df = ledger.read()
    if df.empty:
        return [], ["ledger is empty"]
    dec = df[df["kind"] == "decision"]
    ex = []
    for r in dec.itertuples():
        n = ((df["kind"] == "config") & (df["run_id"] == r.run_id) & (df["family"] == r.family)).sum()
        if n == 0:
            ex.append(f"decision {r.family} in {r.run_id} has no configurations")
    missing = df[(df["git_commit"] == "") | (df["data_manifest_sha256"] == "")]
    if len(missing):
        ex.append(f"{len(missing)} ledger rows without commit or data checksum")
    return list(dec["run_id"] + ":" + dec["family"]), ex


def test_provenance(date, seed=13, n=10):
    cands = json.loads((_latest(date) / "candidates.json").read_text())
    evidence = [(c["id"], e) for c in cands["candidates"] + cands.get("dropped", []) for e in c.get("evidence", [])]
    sample = random.Random(seed).sample(evidence, min(n, len(evidence)))
    ex = [f"{cid}: '{e.get('fact', '')[:50]}' has no source or as-of" for cid, e in sample if not e.get("source") or not e.get("as_of")]
    man = json.loads((ROOT / "data" / "history" / "manifest.json").read_text())["datasets"]
    for name, m in man.items():
        f = ROOT / m.get("file", "")
        if not f.exists():
            ex.append(f"history file for {name} missing")
        elif len(pd.read_csv(f)) != m["rows"]:
            ex.append(f"{name} row count differs from manifest")
    return [f"{cid}: {e.get('fact', '')[:40]}" for cid, e in sample], ex


def test_books(equity):
    book = paper.load()
    je = accounting.journal(book, equity)
    st = accounting.statements(je)
    return list(je["ref"].unique()), ([] if st["balanced"] else ["journal or balance sheet does not balance"])


def test_reconciliation(date, equity):
    book = paper.load()
    plans = json.loads((_latest(date) / "trade_plans.json").read_text())
    rec = accounting.reconcile(book, accounting.journal(book, equity), plans)
    ex = [f"{r.item} ({r.amount:+.2f})" for r in rec.itertuples() if r.category != "timing"]
    return list(rec["item"]), ex


def test_research_only():
    hits = []
    for f in list((ROOT / "desk").glob("*.py")) + list((ROOT / "backtests").glob("*.py")):
        if f.name == "controls.py":
            continue
        text = f.read_text().lower()
        hits += [f"{f.relative_to(ROOT)}: '{p}'" for p in BROKER_PATTERNS if re.search(p, text)]
    return ["desk/*.py", "backtests/*.py"], hits


def classify(control_risk, exceptions):
    if not exceptions:
        return "Effective"
    if control_risk == "High":
        return "Significant deficiency" if len(exceptions) == 1 else "Material weakness"
    return "Deficiency"


def run(date):
    cfg = yaml.safe_load((ROOT / "config" / "desk.yaml").read_text())
    equity = cfg["risk"]["reference_equity"]
    tests = {"DC-01": lambda: test_ethics(date, cfg), "DC-02": lambda: test_risk(date, cfg), "DC-03": test_lookahead,
             "DC-04": test_ledger, "DC-05": lambda: test_provenance(date), "DC-06": lambda: test_books(equity),
             "DC-07": lambda: test_reconciliation(date, equity), "DC-08": test_research_only}
    rows = []
    for cid, desc, ctype, freq, key, risk, assertion in MATRIX:
        try:
            sample, ex = tests[cid]()
        except Exception as exc:  # a control that cannot be tested is itself an exception
            sample, ex = [], [f"test could not run: {exc}"]
        rows.append({"control": cid, "description": desc, "type": ctype, "frequency": freq, "key": key, "risk": risk,
                     "assertion": assertion, "sample_size": len(sample), "exceptions": ex,
                     "conclusion": classify(risk, ex)})
    return rows


def workpaper(date, rows):
    lines = [f"# Desk controls test: {date}", "",
             "Research-integrity controls tested in the style of a SOX 404 workpaper (`python3 -m desk.controls "
             f"{date}`). These are not controls over financial reporting and this is not audit advice.", "",
             "| Control | Description | Type | Frequency | Risk | Assertion | Sample | Exceptions | Conclusion |",
             "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['control']} | {r['description']} | {r['type']} | {r['frequency']} | {r['risk']} | "
                     f"{r['assertion']} | {r['sample_size']} | {len(r['exceptions'])} | **{r['conclusion']}** |")
    lines += ["", "Sampling: DC-05 draws a seeded random sample of 10 evidence items (seed 13, reproducible); the other "
              "controls test the full population because it is small.", "", "## Exceptions"]
    exc = [(r["control"], e) for r in rows for e in r["exceptions"]]
    lines += [f"- {c}: {e}" for c, e in exc] if exc else ["- None."]
    lines += ["", "Deficiency scale: Effective; Deficiency; Significant deficiency (one exception on a high-risk "
              "control); Material weakness (more than one exception on a high-risk control)."]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    d = sys.argv[1]
    res = run(d)
    out = ROOT / "research" / d / "controls.md"
    out.write_text(workpaper(d, res))
    for r in res:
        print(r["control"], r["conclusion"], r["exceptions"])
