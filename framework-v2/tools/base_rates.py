"""Corporate base-rate and exit-ERP reality auditor: read-only, no network, deterministic. Research only.

    python3 tools/base_rates.py [TICKER ...] [--as-of YYYY-MM-DD] [--rf PCT]

Tests every coverage/*/model.json (or the tickers given) against generations of corporate base rates and today's
risk-free rate. It never changes a model, a rating or a gate: it prints findings an analyst must answer in the
report or in coverage/<T>/sources.md. Exit code 0 always (advisory).

r_f is the latest 10-year Treasury yield from macro/snapshots.csv (Massive /fed/v1/treasury-yields), else the
last monthly average in ../data/history/ust10y_monthly.csv (tools/macro_regime.latest_10y). `--rf` overrides it
for tests and what-ifs.

1. Exit-multiple equity risk premium (ERP).
   - Growth / compounder models: each scenario's year-3 FCF yield is 1 / multiple_y3 (EV / FCF after stock pay).
     WARNING when Expected or Strong prices the year-3 business at an FCF yield below r_f - 1% and that
     scenario's year-3 growth is not above 15%: the exit then needs rates to fall, or an aggressive terminal value.
   - Financial models: price_to_book_y3 vs the Gordon fair P/B, engine.financials.fair_price_to_book(roe_y3,
     r = max(10%, r_f + 5%), g = min(5%, roe_y3 x (1 - payout) x 0.5)). An exit more than 25% above fair is a
     WARNING in Expected / Strong (it inflates buy-below) and a NOTE in Bad / Weak (a generous downside exit:
     the Bad case may not be as bad as it looks, even when Gate 4 passes).
   - Real-asset models: the year-3 AFFO yield (1 / price_to_affo_y3) below r_f in Expected / Strong is a WARNING.
2. Size-bucketed growth and margin base rates (growth-type models only; the book model has no revenue line).
   Source: Mauboussin, Callahan and Majd, "The Base Rate Book", Credit Suisse, 2016-09-26, Exhibit 4
   ("Base Rates by Decile, 1950-2015", pp. 24-25; Credit Suisse HOLT data, top 1,000 global companies by market
   capitalization since 1950, dead companies included, sales CAGR adjusted for inflation to 2015 dollars). The
   3-year column of each size class is stored below exactly as printed (bins of 5 percentage points). The
   $325-700M column sums to 92.7% as printed; every column is normalized by its own printed sum.
   - Revenue is moved to 2015 dollars with CPI (data/history/cpi_us_monthly.csv: latest month vs the 2015
     average) to pick the size class; the size label shown uses today's dollars (<$1B, $1B-$10B, $10B-$50B,
     >$50B). A company above $50B (2015 dollars) uses the book's ">$50,000 Mn" class.
   - The Expected scenario's 3-year revenue CAGR comes from the engine's own revenue path, made real with the
     latest 5-year inflation expectation in the ledger (Massive inflation-expectations model_5_year; if none,
     it is compared nominal and says so, which flatters the check).
   - "Share at or above" = the share of the size class that grew at least that fast (uniform within a bin).
     10% or less is top-decile persistence: a FLAG that sources.md must answer with a line starting
     "Base rate:" saying why this company beats it.
   - Margin: FCF margin expansion of +500bp or more in Expected is flagged the same way. JUDGMENT threshold from
     the user's brief: the book gives margin persistence (Operating Profit Margin section, Exhibit 1, p. 59:
     r = 0.91 one year out, 0.79 three years, 0.72 five years; Exhibit 2, p. 60: "only slight regression toward
     the mean"), not a distribution of 3-year margin changes. These are operating margins, not FCF margins.
3. Skew and tail concentration. The share of expected_value_at_horizon that comes from Strong alone vs Expected +
   Weak + Bad, and whether the 15% hurdle still holds with Strong removed (chances re-weighted over the rest).
   FLAG when Strong supplies 35% or more of the expected value (JUDGMENT) or the hurdle depends on it. Motivation:
   Bessembinder (2018, "Do stocks outperform Treasury bills?", Journal of Financial Economics) on the positive
   skew of single-stock returns; no figure from that paper is used here.
Added 2026-11-28.
"""
import argparse
import bisect
import csv
import json
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from engine.__main__ import MODELS, run  # noqa: E402
from engine.common import HORIZON, load_config  # noqa: E402
from engine.financials import fair_price_to_book  # noqa: E402
import macro_regime  # noqa: E402

ERP_CUSHION = 0.01            # FCF yield may sit up to 1pp below r_f before a warning
GROWTH_EXEMPT = 0.15          # year-3 growth above this backs a low exit yield
PB_PREMIUM = 0.25             # exit P/B more than 25% above Gordon fair
TOP_DECILE = 0.10
MARGIN_FLAG_BP = 500
SKEW_SHARE = 0.35             # JUDGMENT

# Exhibit 4, 3-Yr column, as printed. Bins: <(25), (25)-(20), (20)-(15), (15)-(10), (10)-(5), (5)-0, 0-5, 5-10,
# 10-15, 15-20, 20-25, 25-30, 30-35, 35-40, 40-45, >45 (percent of companies). Upper size bounds in $M of 2015.
BIN_EDGES = (-25, -20, -15, -10, -5, 0, 5, 10, 15, 20, 25, 30, 35, 40, 45)   # percent per year
BRB_3Y = (
    (325, "$0-325 Mn", (0.4, 0.2, 0.4, 1, 1.8, 5.9, 15.3, 19.1, 15.2, 10.4, 6.4, 4.5, 3.3, 2.8, 2, 11.3), 11.7),
    (700, "$325-700 Mn", (0.2, 0.3, 0.6, 1, 2.4, 7.6, 22.2, 21.8, 15.1, 7.4, 4.5, 2.5, 1.9, 1.3, 1, 2.9), 7.5),
    (1250, "$700-1,250 Mn", (0.4, 0.3, 0.8, 1.8, 3.5, 9.5, 23.6, 23.6, 14.5, 8.2, 4.3, 2.9, 1.9, 1.5, 0.9, 2.2), 6.8),
    (2000, "$1,250-2,000 Mn", (0.3, 0.4, 0.7, 1.8, 3.9, 10.7, 25.7, 23.8, 13.1, 7, 4, 2.9, 1.7, 1, 0.5, 2.3), 6.2),
    (3000, "$2,000-3,000 Mn", (0.4, 0.3, 0.9, 1.6, 4.8, 12.4, 27.2, 22.6, 12.5, 6.5, 4.2, 2.4, 1.3, 0.9, 0.6, 1.3), 5.4),
    (4500, "$3,000-4,500 Mn", (0.4, 0.4, 0.9, 2, 5, 14.3, 26.8, 22.8, 11.7, 7, 3.3, 2, 1.3, 0.7, 0.4, 0.8), 5.0),
    (7000, "$4,500-7,000 Mn", (0.5, 0.7, 1, 2.7, 5.6, 14.8, 28.4, 20.8, 11, 6.2, 3.6, 1.9, 1.1, 0.5, 0.4, 1), 4.4),
    (12000, "$7,000-12,000 Mn", (0.5, 0.5, 1.2, 3, 7.2, 16.8, 27.7, 20.4, 10.4, 5.4, 3.1, 1.5, 1, 0.4, 0.3, 0.7), 3.7),
    (25000, "$12,000-25,000 Mn", (0.9, 0.6, 1.9, 2.9, 7.7, 19.4, 27.9, 19.6, 8.9, 4.4, 2.6, 1.2, 0.9, 0.4, 0.3, 0.5), 3.0),
    (50000, ">$25,000 Mn", (1.6, 0.8, 2, 3.8, 9, 19.8, 26.9, 18.2, 9.1, 4.3, 2.2, 1.1, 0.4, 0.4, 0.2, 0.3), 2.2),
    (math.inf, ">$50,000 Mn", (2, 0.8, 2.3, 4.2, 10.7, 21.4, 26.5, 16.9, 9.2, 3.2, 1.6, 0.7, 0.1, 0.3, 0.1, 0), 1.5),
)
BRB_CITE = "Base Rate Book (Credit Suisse, 2016) Exhibit 4, 3-yr"


def size_label(rev_mn):
    return "<$1B" if rev_mn < 1000 else "$1B-$10B" if rev_mn < 10000 else "$10B-$50B" if rev_mn < 50000 else ">$50B"


def size_class(rev_2015_mn):
    for upper, name, dist, median in BRB_3Y:
        if rev_2015_mn < upper:
            return name, dist, median
    raise AssertionError("unreachable")


def share_at_or_above(dist, cagr_pct):
    """Share of the class (normalized by its printed sum) growing at least cagr_pct a year, uniform within a bin.
    The open tails are taken as 5 points wide below -25 and as an upper bound above 45."""
    total = sum(dist)
    i = bisect.bisect_right(BIN_EDGES, cagr_pct)          # bin index holding cagr_pct
    above = sum(dist[i + 1:])
    if i == len(dist) - 1:                                  # > 45: can't interpolate the open tail
        part = dist[i]
    else:
        lo = BIN_EDGES[i - 1] if i > 0 else BIN_EDGES[0] - 5
        hi = BIN_EDGES[i]
        part = dist[i] * (hi - cagr_pct) / (hi - lo)
    return (above + part) / total


def cpi_to_2015(data_dir=macro_regime.DATA):
    """CPI(latest) / CPI(2015 average) from data/history/cpi_us_monthly.csv, and the latest month."""
    with open(pathlib.Path(data_dir) / "cpi_us_monthly.csv", newline="") as fh:
        rows = [(r["Date"][:7], float(r["Index"])) for r in csv.DictReader(fh) if r["Index"]]
    base = [v for d, v in rows if d.startswith("2015-")]
    return rows[-1][1] / (sum(base) / len(base)), rows[-1][0]


def expected_inflation(ledger, as_of):
    """(rate, label) of the latest 5-year inflation expectation in the ledger, or (None, reason)."""
    x = macro_regime.Live(ledger, as_of).last("inflation-expectations", "model_5_year")
    if x:
        return x[1] / 100, f"{x[1]:.2f}% (Massive inflation-expectations model_5_year, {x[0].isoformat()[:7]})"
    return None, "no inflation expectation in macro/snapshots.csv: compared nominal (flatters the check)"


def revenue_cagr(c, scen):
    """Engine revenue path for one scenario -> 3-year CAGR (nominal)."""
    d = {**c, "scenarios": {scen: {**c["scenarios"][scen], "prob": 1.0}}}
    rows = MODELS["growth"].project(d)[1]
    r3 = [r for r in rows if r["year"] == HORIZON][0]["revenue_mn"]
    return (r3 / c["revenue0_mn"]) ** (1 / HORIZON) - 1


def has_base_rate_note(folder):
    p = folder / "sources.md"
    return p.exists() and any(ln.strip().lower().lstrip("-* ").startswith("base rate:")
                              for ln in p.read_text().splitlines())


def erp_findings(c, rf):
    out, rows = [], []
    t = c["type"]
    for name, s in c["scenarios"].items():
        key = name if name in ("Bad", "Weak", "Expected", "Strong") else name
        upside = key in ("Expected", "Strong")
        if t == "growth":
            m = s["multiple_y3"]
            y = 1 / m if m > 0 else None
            rows.append((name, f"{m:g}x EV/FCF", y, s.get("growth_y3")))
            if y is not None and upside and y < rf - ERP_CUSHION and s.get("growth_y3", 0) <= GROWTH_EXEMPT:
                out.append(f"WARNING {name}: year-3 FCF yield {y:.2%} at {m:g}x is below r_f - 1% "
                           f"({rf - ERP_CUSHION:.2%}) with year-3 growth {s.get('growth_y3', 0):.0%} (not above "
                           f"{GROWTH_EXEMPT:.0%}): the exit leans on lower rates or a rich terminal multiple")
        elif t == "financial":
            payout = c.get("payout_ratio", 0.3)
            roe = s["roe_y3"]
            req = max(0.10, rf + 0.05)
            g = min(0.05, roe * (1 - payout) * 0.5)
            fair = fair_price_to_book(roe, req, g) if roe > 0 else None
            pb = s["price_to_book_y3"]
            rows.append((name, f"{pb:g}x P/TBV", fair, roe))
            if fair is None or fair <= 0:
                out.append(f"{'WARNING' if upside else 'NOTE'} {name}: ROE {roe:.0%} gives no positive Gordon fair P/B; "
                           f"exit {pb:g}x has no earnings support")
            elif pb > fair * (1 + PB_PREMIUM):
                lvl = "WARNING" if upside else "NOTE"
                why = "inflates buy-below" if upside else "a generous downside exit: the Bad case may not be as bad as it looks"
                out.append(f"{lvl} {name}: exit {pb:g}x P/TBV is {pb / fair - 1:+.0%} vs Gordon fair {fair:.2f}x "
                           f"(ROE {roe:.0%}, r {req:.1%}, g {g:.1%}); {why}")
        elif t == "real_asset":
            m = s["price_to_affo_y3"]
            y = 1 / m if m > 0 else None
            rows.append((name, f"{m:g}x P/AFFO", y, s.get("affo_growth_y3")))
            if y is not None and upside and y < rf:
                out.append(f"WARNING {name}: year-3 AFFO yield {y:.2%} at {m:g}x is below r_f ({rf:.2%}): the exit "
                           "leans on lower rates")
    return rows, out


def size_findings(c, folder, cpi_ratio, infl):
    if c["type"] != "growth" or "Expected" not in c["scenarios"]:
        return None, []
    rev = c["revenue0_mn"]
    cls, dist, median = size_class(rev / cpi_ratio)
    nominal = revenue_cagr(c, "Expected")
    real = (1 + nominal) / (1 + infl) - 1 if infl is not None else nominal
    share = share_at_or_above(dist, real * 100)
    m0 = c["fcf0_mn"] / rev
    dm = (c["scenarios"]["Expected"]["margin_y3"] - m0) * 1e4
    row = {"size": size_label(rev), "class": cls, "median": median, "nominal": nominal, "real": real,
           "share": share, "margin0": m0, "dm_bp": dm}
    out = []
    noted = has_base_rate_note(folder)
    tail = " (sources.md has a 'Base rate:' note: check it answers this)" if noted else \
        " -> add a 'Base rate:' line to sources.md saying why this company beats it"
    if share <= TOP_DECILE:
        out.append(f"FLAG Expected: {real:.1%}/yr real 3-year revenue CAGR ({nominal:.1%} nominal) is top-decile "
                   f"persistence for {cls} sales (2015 $): only {share:.1%} of that class grew this fast "
                   f"(class median {median:g}%; {BRB_CITE}){tail}")
    if dm >= MARGIN_FLAG_BP:
        out.append(f"FLAG Expected: FCF margin {m0:.1%} -> {c['scenarios']['Expected']['margin_y3']:.1%} is "
                   f"{dm:+.0f}bp in 3 years (>= +{MARGIN_FLAG_BP}bp, JUDGMENT; operating margins persist: r = 0.79 "
                   f"three years out, Base Rate Book margin Exhibit 1){tail}")
    return row, out


def skew_findings(c, r, hurdle):
    scen = c["scenarios"]
    if "Strong" not in scen:
        return None, []
    sc, _ = MODELS[c["type"]].project(c)
    end = {k: max(v["price"], 0) + v.get("divs", 0) for k, v in sc.items()}
    ev = r["expected_value_at_horizon"]
    strong = scen["Strong"]["prob"] * end["Strong"] / ev
    rest_p = 1 - scen["Strong"]["prob"]
    ev_ex = sum(scen[k]["prob"] * end[k] for k in end if k != "Strong") / rest_p if rest_p > 0 else 0
    ret_ex = (ev_ex / c["price"]) ** (1 / HORIZON) - 1 if ev_ex > 0 else -1
    row = {"strong_share": strong, "rest_share": 1 - strong, "ret": r["expected_return_per_year"],
           "ret_ex": ret_ex, "comp": r["compounded_return_per_year"]}
    out = []
    if strong >= SKEW_SHARE:
        out.append(f"FLAG skew: Strong ({scen['Strong']['prob']:.0%} chance) supplies {strong:.0%} of the expected "
                   f"value (>= {SKEW_SHARE:.0%}, JUDGMENT)")
    if r["expected_return_per_year"] >= hurdle > ret_ex:
        out.append(f"FLAG skew: the {hurdle:.0%} hurdle depends on Strong: {r['expected_return_per_year']:.1%}/yr with it, "
                   f"{ret_ex:.1%}/yr without (chances re-weighted); compounded {r['compounded_return_per_year']:.1%}/yr")
    return row, out


def audit(tickers=None, rf=None, as_of=None, root=ROOT, data_dir=macro_regime.DATA, ledger_path=None):
    root = pathlib.Path(root)
    ledger_path = ledger_path or root / "macro" / "snapshots.csv"
    ledger = macro_regime.read_ledger(ledger_path)
    as_of = as_of or macro_regime.default_as_of(ledger, data_dir)
    ledger = macro_regime.read_ledger(ledger_path, recorded_by=as_of)   # point-in-time (2026-12-02)
    if rf is None:
        y, when, src = macro_regime.latest_10y(as_of, ledger_path, data_dir)
        rf, rf_note = y / 100, f"{y:.2f}% on {when} ({src})"
    else:
        rf_note = f"{rf:.2%} (given with --rf)"
    cpi_ratio, cpi_m = cpi_to_2015(data_dir)
    infl, infl_note = expected_inflation(ledger, as_of)
    cfg = load_config()
    hurdle = cfg["targets"]["buy_return_per_year"]
    folders = sorted(p for p in (root / "coverage").iterdir() if (p / "model.json").exists())
    if tickers:
        want = {t.upper() for t in tickers}
        folders = [p for p in folders if p.name in want]
    L = [f"# Base-rate and exit-ERP audit as of {as_of}", "",
         "*Read-only (tools/base_rates.py); advisory, never changes a gate or a rating. Research only, not advice.*", "",
         f"- r_f (10-year Treasury): {rf_note}.",
         f"- Revenue to 2015 dollars: divide by {cpi_ratio:.3f} (CPI {cpi_m} vs the 2015 average, cpi_us_monthly).",
         f"- Real growth: nominal deflated by {infl_note}.", ""]
    findings = {}
    erp_rows, size_rows, skew_rows = [], [], []
    for folder in folders:
        c = json.loads((folder / "model.json").read_text())
        t = c["ticker"]
        _, _, r = run(c, cfg, stress=False)
        rows, f1 = erp_findings(c, rf)
        srow, f2 = size_findings(c, folder, cpi_ratio, infl)
        krow, f3 = skew_findings(c, r, hurdle)
        findings[t] = f1 + f2 + f3
        for name, exit_, y, g in rows:
            erp_rows.append((t, c["type"], name, exit_, y, g))
        if srow:
            size_rows.append((t, srow))
        if krow:
            skew_rows.append((t, krow))
    L += ["## 1. Exit multiple vs the risk-free rate", "",
          "| Ticker | Type | Scenario | Year-3 exit | Exit yield (growth / real asset) or Gordon fair P/TBV (financial) | Yield - r_f | Year-3 growth or ROE |",
          "|---|---|---|---|---|---|---|"]
    for t, typ, name, exit_, y, g in erp_rows:
        if typ == "financial":
            ycell, spread = (f"fair {y:.2f}x" if y else "n/a"), "—"
        else:
            ycell, spread = (f"{y:.2%}" if y else "n/a"), (f"{(y - rf) * 100:+.2f} pp" if y else "n/a")
        L.append(f"| {t} | {typ} | {name} | {exit_} | {ycell} | {spread} | {g:.0%} |" if g is not None else
                 f"| {t} | {typ} | {name} | {exit_} | {ycell} | {spread} | n/a |")
    L += ["", "## 2. Size-bucketed revenue growth and margin base rates (Expected scenario)", "",
          "| Ticker | Revenue size | Base Rate Book class (2015 $) | Class median 3-yr | Expected 3-yr CAGR (nominal / real) | Share of class at or above | FCF margin now -> yr 3 |",
          "|---|---|---|---|---|---|---|"]
    for t, s in size_rows:
        L.append(f"| {t} | {s['size']} | {s['class']} | {s['median']:g}% | {s['nominal']:.1%} / {s['real']:.1%} | "
                 f"{s['share']:.1%} | {s['margin0']:.1%} ({s['dm_bp']:+.0f}bp) |")
    if not size_rows:
        L.append("| — | none (no growth-type model) | | | | | |")
    L += ["", "*Financial and biotech models have no revenue line in the engine: n/a. Shares interpolate inside the "
          "book's 5-point bins.*", "", "## 3. Skew: how much of the expected value is the Strong case", "",
          "| Ticker | Strong share of E[V] | Bad + Weak + Expected share | Expected return / yr | Without Strong | Compounded / yr |",
          "|---|---|---|---|---|---|"]
    for t, k in skew_rows:
        L.append(f"| {t} | {k['strong_share']:.0%} | {k['rest_share']:.0%} | {k['ret']:.1%} | {k['ret_ex']:.1%} | "
                 f"{k['comp']:.1%} |")
    L += ["", "## Findings", ""]
    n = 0
    for t in sorted(findings):
        for f in findings[t]:
            L.append(f"- **{t}**: {f}")
            n += 1
    if not n:
        L.append("- none")
    L += ["", f"{n} finding(s) in {len(folders)} model(s). A WARNING or FLAG is a question for the report, not a "
          "rating change: the engine's gates decide (7, or 8 on a v2.1 model with the loss budget).", ""]
    return "\n".join(L), findings


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("tickers", nargs="*")
    ap.add_argument("--rf", type=float, help="risk-free rate in percent, e.g. 4.85")
    ap.add_argument("--as-of", type=macro_regime.date.fromisoformat)
    a = ap.parse_args(argv[1:])
    text, _ = audit(a.tickers, a.rf / 100 if a.rf is not None else None, a.as_of)
    print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
