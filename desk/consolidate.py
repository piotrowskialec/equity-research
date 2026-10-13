"""Merge each agent's candidate ideas, apply the config's exclusions and instrument rules,
remove duplicates and write the list the Risk Analyst reviews.

Usage: python3 -m desk.consolidate 2026-10-13
Reads research/<date>/candidates/*.json; writes research/<date>/candidates.json and .md.
"""
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ["id", "asset", "asset_class", "direction", "thesis", "evidence", "horizon", "confidence", "proposed_by"]
ASSET_CLASSES = {"equity", "equity_etf", "option", "future", "fx", "crypto", "rates"}
DIRECTIONS = {"long", "short", "neutral"}
ALLOWED_CRYPTO = {"BTC", "ETH", "BTCUSD", "ETHUSD", "BTC-USD", "ETH-USD"}
DEFINED_RISK_WORDS = ("spread", "collar", "covered", "long put", "long call", "protective put", "put spread", "call spread")


def screen(idea, cfg):
    """Return a list of rule violations (empty means the idea passes the pre-screen)."""
    issues = [f"missing field '{f}'" for f in REQUIRED if f not in idea or idea[f] in (None, "", [])]
    asset = str(idea.get("asset", "")).upper()
    excluded = {t.upper() for t in cfg["exclusions"]["tickers"]}
    if asset in excluded or asset.replace(".", "-") in excluded:
        issues.append(f"{asset} is on the exclusion list")
    if idea.get("asset_class") not in ASSET_CLASSES:
        issues.append(f"unknown asset_class '{idea.get('asset_class')}'")
    if idea.get("direction") not in DIRECTIONS:
        issues.append(f"unknown direction '{idea.get('direction')}'")
    if idea.get("asset_class") == "crypto" and asset not in ALLOWED_CRYPTO:
        issues.append("crypto limited to BTC and ETH")
    text = json.dumps(idea).lower()
    if idea.get("asset_class") == "option" and not any(w in text for w in DEFINED_RISK_WORDS):
        issues.append("option idea does not state a defined-risk structure")
    if any(w in text for w in ("0dte", "naked short", "short straddle", "short strangle")):
        issues.append("structure not allowed by the investor profile")
    if idea.get("direction") == "short" and not any(w in text for w in ("hedge", "pair", "put")):
        issues.append("outright short: profile allows shorts only as hedges, pair legs or defined-risk puts")
    if str(idea.get("ethics", {}).get("status", "pass")).lower() == "fail":
        issues.append("failed the ethics check: " + idea["ethics"].get("notes", ""))
    for ev in idea.get("evidence", []):
        if not ev.get("source"):
            issues.append(f"evidence without a source: {ev.get('fact', '')[:60]}")
    return issues


def merge(ideas):
    """Combine ideas on the same asset and direction; keep every proposer's evidence."""
    merged = {}
    for idea in ideas:
        key = (str(idea.get("asset", "")).upper(), idea.get("direction"))
        if key not in merged:
            merged[key] = {**idea, "proposed_by": [idea.get("proposed_by")], "source_ids": [idea.get("id")]}
            continue
        m = merged[key]
        m["proposed_by"].append(idea.get("proposed_by"))
        m["source_ids"].append(idea.get("id"))
        m["evidence"] = m.get("evidence", []) + idea.get("evidence", [])
        m["catalysts"] = m.get("catalysts", []) + idea.get("catalysts", [])
        m["thesis"] = m["thesis"] + " | " + idea.get("thesis", "")
        for field in ("signal", "backtest_ref"):
            if not m.get(field) and idea.get(field):
                m[field] = idea[field]
    return list(merged.values())


def main(date):
    cfg = yaml.safe_load((ROOT / "config" / "desk.yaml").read_text())
    folder = ROOT / "research" / date
    ideas = []
    for path in sorted((folder / "candidates").glob("*.json")):
        data = json.loads(path.read_text())
        ideas.extend(data if isinstance(data, list) else data.get("ideas", []))
    kept, dropped = [], []
    for idea in merge(ideas):
        issues = screen(idea, cfg)
        (dropped if issues else kept).append({**idea, "prescreen_issues": issues})
    (folder / "candidates.json").write_text(json.dumps({"date": date, "candidates": kept, "dropped": dropped}, indent=2) + "\n")

    lines = [f"# Candidate ideas: {date}", "",
             f"Merged from {len(ideas)} proposals in `research/{date}/candidates/`; {len(kept)} passed the pre-screen and {len(dropped)} were dropped. "
             "Research and education only.", "",
             "| # | Asset | Class | Direction | Horizon | Confidence | Proposed by | Signal / backtest |",
             "|---|---|---|---|---|---|---|---|"]
    for i, c in enumerate(kept, 1):
        sig = c.get("signal") or ""
        ref = f" ([backtest]({Path('..').joinpath('..', c['backtest_ref']).as_posix()}))" if c.get("backtest_ref") else ""
        lines.append(f"| {i} | {c['asset']} | {c['asset_class']} | {c['direction']} | {c.get('horizon', '')} | "
                     f"{c.get('confidence', '')} | {', '.join(p for p in c['proposed_by'] if p)} | {sig}{ref} |")
    lines += ["", "## Theses"]
    for i, c in enumerate(kept, 1):
        lines += ["", f"**{i}. {c['asset']} ({c['direction']})**: {c['thesis']}"]
        for ev in c.get("evidence", []):
            lines.append(f"- {ev.get('fact', '')}: {ev.get('value', '')} {ev.get('unit', '')} ({ev.get('source', '')}, {ev.get('as_of', '')})")
    if dropped:
        lines += ["", "## Dropped at pre-screen", "", "| Asset | Direction | Reason |", "|---|---|---|"]
        for c in dropped:
            lines.append(f"| {c.get('asset')} | {c.get('direction')} | {'; '.join(c['prescreen_issues'])} |")
    (folder / "candidates.md").write_text("\n".join(lines) + "\n")
    print(f"{len(kept)} kept, {len(dropped)} dropped -> {folder / 'candidates.md'}")


if __name__ == "__main__":
    main(sys.argv[1])
