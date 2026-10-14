"""FCF-based target portfolio and dollar-cost-averaging (DCA) plan for the live brokerage
positions as of the 2026-10-13 close (positions page refreshed 2026-10-13 21:07 ET).

Research and education only: not investment advice, and nothing here places orders.

What it does
  1. Weights, gains and concentration of the current holdings.
  2. FCF yield (TTM free cash flow / market cap) and true FCF yield (FCF minus stock comp,
     where stock comp was found), against the 10-year Treasury hurdle.
  3. Reverse DCF: the 10-year FCF growth each market cap implies (10% discount, 3% terminal).
  4. A target allocation from FCF quality (judgment, labelled) and the DCA schedule that moves
     the book toward it with new money only (no forced sales, so no realized tax).
  5. Evidence on DCA vs lump sum from S&P 500 history (data/history/spx_monthly.csv).

Usage: python3 models/portfolio_fcf_dca.py [account_value] [monthly_contribution] [months] [--sec]
(defaults: an illustrative $100,000 account, $1,000 a month, 24 months). --sec replaces the
web FCF and stock-comp figures with TTM values from SEC filings via OpenBB where reachable
(desk/openbb_source.py); market caps are kept.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UST10 = 5.24  # % 10-year Treasury, 2026-10-09 close (Bigdata.com US country tearsheet)

# Current weights (% of the account) and gain since purchase (%), from the brokerage positions
# page at the 2026-10-13 close. Share counts, prices paid and dollar values are deliberately
# left out of this public repo; pass your own account value on the command line.
WEIGHTS = {"AMD": 28.17, "NVDA": 10.65, "GOOGL": 8.25, "AAPL": 8.15, "MSFT": 7.70, "META": 7.11,
           "IBM": 6.78, "MU": 6.65, "TSLA": 6.11, "IONQ": 4.04, "MP": 3.95, "AMZN": 2.41}
CASH_WEIGHT = 0.05
GAIN_PCT = {"AMD": 500.5, "NVDA": 61.5, "GOOGL": 11.6, "AAPL": 160.4, "MSFT": 81.9, "META": 14.8,
            "IBM": 65.6, "MU": -8.4, "TSLA": -16.4, "IONQ": -36.6, "MP": -29.3, "AMZN": 3.0}

# ticker: market cap $B, TTM FCF $B, TTM stock comp $B (None = not found), source note.
# Web figures are search-result summaries of filings and releases, not read from the filings
# themselves; run with --sec once SEC hosts are reachable to replace them (desk/openbb_source.py).
FCF = {
    "NVDA": (5465.0, 127.006, 7.241, "4Q to Jul-2026, SEC XBRL via MetricDuck (models/nvda_model.py)"),
    "AMD": (969.0, 8.4, 1.761, "TTM to Jun-2026 from 10-Q, Stock Titan (web search 2026-10-14); SBC TTM to Mar-2026"),
    "MSFT": (4018.3, 66.987, 12.405, "FY Jun-2026 OCF 182.9 - capex 115.9; SBC 12.4, StockAnalysis (web search 2026-10-14)"),
    "GOOGL": (4268.7, 53.273, None, "TTM to Jun-2026, company Q2 slides; Q2 alone -5.9 (8-K) (web search 2026-10-14)"),
    "META": (1892.7, 40.976, 20.43, "TTM to Jun-2026 OCF - PP&E, GuruFocus/TIKR; Meta's own FCF (less finance-lease principal) is lower; Q2 alone 0.78; SBC = FY2025 (web search 2026-10-14)"),
    "AAPL": (5007.9, 136.7, None, "TTM to Jun-2026 OCF 146.7 - capex 10.0, StockAnalysis/Stock Titan (web search 2026-10-14)"),
    "IBM": (213.9, 14.7, None, "FY2025 14.7 (8-K); H1-2026 flat y/y so TTM ~ FY2025; IBM-defined FCF excludes financing receivables (web search 2026-10-14)"),
    "AMZN": (2766.0, -7.6, None, "TTM to Jun-2026, company release (web); MCAP ESTIMATE ~10.7B shares"),
    "TSLA": (1493.0, 5.74, None, "TTM to Jun-2026 = Q3-25 3.99 + Q4-25 1.4 + Q1-26 1.44 + Q2-26 -1.09, shareholder updates (web search 2026-10-14)"),
    "MU": (1067.0, 62.31, None, "FY Aug-2026 adj. FCF, release via Pulse 2.0 (web); MCAP ESTIMATE ~1.12B shares"),
    "MP": (7.72, -0.60, None, "ESTIMATE: H1-2026 FCF -0.303 x2; 2026 capex guide 0.5-0.6 (Q2 release via web search 2026-10-14)"),
    "IONQ": (13.54, -0.484, None, "TTM to Jun-2026, Stock Titan; Q2 alone -0.114 (web search 2026-10-14)"),
}
# Market caps not otherwise noted: Bigdata.com portfolio tearsheet, 2026-10-13 16:01 UTC.

# Target weights (%): JUDGMENT, built from FCF quality, balance sheet and valuation.
# Tier A: positive, durable FCF at scale. Tier B: cyclical, capex-depressed or richly valued.
# Tier C: negative FCF; held but never added to. Cash: buffer for price-disciplined adds.
TARGET = {"AAPL": 12, "MSFT": 12, "GOOGL": 12, "NVDA": 12, "META": 10, "IBM": 8,
          "AMD": 12, "AMZN": 6, "MU": 5, "TSLA": 4, "IONQ": 2, "MP": 2}
NO_ADD = {"IONQ", "MP"}           # negative FCF: hold or exit, never buy more
CAP = {"AMD": 15.0}               # concentration cap (%): no new money above it


def pv(g, F, r=0.10, tg=0.03, n=10):
    v, f = 0.0, F
    for t in range(1, n + 1):
        f *= 1 + g
        v += f / (1 + r) ** t
    return v + f * (1 + tg) / (r - tg) / (1 + r) ** n


def implied_growth(cap, F, r=0.10):
    if F <= 0:
        return None
    lo, hi = -0.5, 1.5
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if pv(m, F, r) < cap else (lo, m)
    return m


def refresh_from_sec(tickers=None):
    """Overwrite FCF and stock comp with SEC filing values via OpenBB; returns the gaps."""
    sys.path.insert(0, str(ROOT))
    from desk.openbb_source import DataMissing, fcf

    gaps = {}
    for t in tickers or list(FCF):
        try:
            r = fcf(t)
        except DataMissing as exc:
            gaps[t] = str(exc)
            continue
        FCF[t] = (FCF[t][0], r["fcf"] / 1e9, r["sbc"] / 1e9 if r["sbc"] is not None else None, r["source"])
    return gaps


def holdings_table(total=100_000.0):
    """Holdings scaled to an account of `total` dollars (default: an illustrative $100,000)."""
    rows = []
    for t, w in WEIGHTS.items():
        cap, fcf, sbc, src = FCF[t]
        val = total * w / 100
        true = fcf - sbc if sbc is not None else None
        rows.append({"ticker": t, "value": val, "weight": w, "gain_pct": GAIN_PCT[t], "fcf_yield": 100 * fcf / cap,
                     "true_fcf_yield": 100 * true / cap if true is not None else None,
                     "implied_g": implied_growth(cap, true if true is not None else fcf), "source": src})
    return rows, total


def dca_schedule(rows, total, monthly, months):
    """Each month, split the contribution across names below target (and below any cap),
    in proportion to their dollar shortfall; negative-FCF names get nothing. Prices are held
    flat, so this shows where money goes, not what it will be worth."""
    value = {r["ticker"]: r["value"] for r in rows}
    bought = {t: 0.0 for t in value}
    port = total
    for _ in range(months):
        port += monthly
        gaps = {}
        for t, v in value.items():
            if t in NO_ADD:
                continue
            w = 100 * v / port
            if t in CAP and w >= CAP[t]:
                continue
            gap = TARGET[t] / 100 * port - v
            if gap > 0:
                gaps[t] = gap
        s = sum(gaps.values())
        for t, g in gaps.items():
            amt = monthly * g / s
            value[t] += amt
            bought[t] += amt
    return bought, {t: 100 * v / port for t, v in value.items()}, port


def dca_vs_lump(months=12):
    """Lump sum on day one vs equal monthly instalments over `months`, then both held to the
    end of the window, across every start month in the S&P 500 record (price only, cash at
    zero: this flatters DCA less than reality, where waiting cash earns interest)."""
    px = []
    with open(ROOT / "data" / "history" / "spx_monthly.csv") as fh:
        for r in csv.DictReader(fh):
            px.append(float(r["SP500"]))
    wins, diffs = 0, []
    for s in range(len(px) - months):
        end = px[s + months]
        lump = end / px[s]
        dca = sum(end / px[s + k] for k in range(months)) / months
        diffs.append(lump - dca)
        wins += lump > dca
    n = len(diffs)
    return {"windows": n, "lump_wins_pct": 100 * wins / n, "mean_edge_pct": 100 * sum(diffs) / n}


def main():
    argv = [a for a in sys.argv[1:] if a != "--sec"]
    total = float(argv[0]) if len(argv) > 0 else 100_000.0
    monthly = float(argv[1]) if len(argv) > 1 else 1_000.0
    months = int(argv[2]) if len(argv) > 2 else 24
    if "--sec" in sys.argv:
        for t, msg in refresh_from_sec().items():
            print(f"{t}: {msg}; keeping the web figure")
    rows, _ = holdings_table(total)
    print(f"Account ${total:,.0f} (illustrative unless you pass your own); cash {CASH_WEIGHT}%; 10Y hurdle {UST10:.2f}%\n")
    print(f"{'Tkr':5} {'Value':>9} {'Wt%':>6} {'Tgt%':>5} {'Gain%':>7} {'FCFy%':>6} {'TrueFCFy%':>9} {'ImplG10':>8}")
    for r in sorted(rows, key=lambda r: -r["value"]):
        tf = f"{r['true_fcf_yield']:.2f}" if r["true_fcf_yield"] is not None else "n/a"
        ig = f"{r['implied_g']:.1%}" if r["implied_g"] is not None else "neg FCF"
        print(f"{r['ticker']:5} {r['value']:9,.0f} {r['weight']:6.1f} {TARGET[r['ticker']]:5.0f} {r['gain_pct']:7.1f} "
              f"{r['fcf_yield']:6.2f} {tf:>9} {ig:>8}")
    wy = sum(r["weight"] * r["fcf_yield"] for r in rows) / sum(r["weight"] for r in rows)
    ty = sum(TARGET[r["ticker"]] * r["fcf_yield"] for r in rows) / sum(TARGET.values())
    semis = sum(r["weight"] for r in rows if r["ticker"] in ("AMD", "NVDA", "MU"))
    print(f"\nWeighted FCF yield: current {wy:.2f}%, target {ty:.2f}% (10Y {UST10}%). Semiconductors {semis:.1f}% of the book.")
    bought, w_after, port = dca_schedule(rows, total, monthly, months)
    print(f"\nDCA ${monthly:,.0f}/month for {months} months (prices held flat): portfolio ${port:,.0f}")
    for t in sorted(bought, key=lambda t: -bought[t]):
        if bought[t] > 0.5:
            print(f"  {t:5} buy ${bought[t]:8,.0f}  ({bought[t] / (monthly * months):5.1%} of new money) -> weight {w_after[t]:5.1f}%")
    print("  weights after:", ", ".join(f"{t} {w:.1f}%" for t, w in sorted(w_after.items(), key=lambda x: -x[1])))
    for m in (6, 12):
        e = dca_vs_lump(m)
        print(f"\nS&P 500 1871-2026, {m}-month DCA vs lump sum: lump sum ahead in {e['lump_wins_pct']:.0f}% of "
              f"{e['windows']} windows; mean edge {e['mean_edge_pct']:+.2f}% of capital")


if __name__ == "__main__":
    main()
