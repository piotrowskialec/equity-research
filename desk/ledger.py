"""Experiment ledger: every backtest configuration and every validation decision, including
the failures, appended to backtests/ledger.jsonl with provenance.

Recording failures is what makes the multiple-testing correction honest: the deflated
Sharpe ratio needs the true number of trials, and the research funnel shows how many ideas
died at each gate.
"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "backtests" / "ledger.jsonl"
STAGES = ["preliminary", "cost_2x", "walk_forward", "multiple_testing", "robustness", "benchmark"]


def provenance():
    """Code version, data version and time for a ledger entry."""
    def git(*args):
        try:
            return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, timeout=10).stdout.strip()
        except Exception:
            return ""
    manifest = ROOT / "data" / "history" / "manifest.json"
    return {
        "recorded_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "git_commit": git("rev-parse", "--short", "HEAD"),
        "git_dirty": bool(git("status", "--porcelain", "--", "desk", "backtests/suite.py")),
        "data_manifest_sha256": hashlib.sha256(manifest.read_bytes()).hexdigest()[:16] if manifest.exists() else "",
        "python": sys.version.split()[0],
    }


def _clean(value):
    """Make metrics JSON-safe (NaN and numpy scalars)."""
    if isinstance(value, dict):
        return {k: _clean(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_clean(v) for v in value]
    if hasattr(value, "item"):
        value = value.item()
    if isinstance(value, float) and value != value:
        return None
    return value


def record(entry, path=LEDGER):
    """Append one entry (a dict with at least 'kind' and 'family') plus provenance."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    row = {**provenance(), **_clean(entry)}
    with path.open("a") as fh:
        fh.write(json.dumps(row, sort_keys=True) + "\n")
    return row


def read(path=LEDGER):
    path = Path(path)
    if not path.exists():
        return pd.DataFrame()
    return pd.DataFrame([json.loads(line) for line in path.read_text().splitlines() if line.strip()])


def count_trials(family, path=LEDGER):
    """Distinct configurations ever tested for a strategy family (all runs, all dates)."""
    df = read(path)
    if df.empty or "kind" not in df:
        return 0
    cfg = df[(df["kind"] == "config") & (df["family"] == family)]
    return int(cfg["params"].map(lambda p: json.dumps(p, sort_keys=True)).nunique()) if len(cfg) else 0


def funnel(path=LEDGER, run_id=None):
    """Research funnel: how many configurations were tested, and how many strategy families
    survived each successive gate (a family must pass every earlier gate to count)."""
    df = read(path)
    if df.empty:
        return pd.DataFrame(columns=["stage", "count"])
    if run_id is not None:
        df = df[df["run_id"] == run_id]
    decisions = df[df["kind"] == "decision"]
    rows = [("configurations tested", int((df["kind"] == "config").sum())),
            ("strategy families evaluated", len(decisions))]
    alive = pd.Series(True, index=decisions.index)
    for stage in STAGES:
        alive &= decisions["gates"].map(lambda g, s=stage: bool((g or {}).get(s, {}).get("pass", False)))
        rows.append((f"passed {stage.replace('_', ' ')}", int(alive.sum())))
    rows.append(("approved for paper trading", int((decisions["decision"] == "approved").sum())))
    return pd.DataFrame(rows, columns=["stage", "count"])
