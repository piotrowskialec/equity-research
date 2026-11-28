"""Sum-of-parts and asset-floor analyzer: read-only, no network, deterministic. Research only.

    python3 tools/sotp_check.py [coverage/<TICKER> | path/to/sotp.json ...]   (no argument: every coverage/*/sotp.json)

For holding companies with a listed stake (HCI and its 83.6% of Exzeo), spin-offs, conglomerates and net-cash
stubs, where book value or one multiple misprices the parts (rule 15). Reads coverage/<TICKER>/sotp.json:

  ticker, price, price_date, shares_mn                      today's market value = price x shares_mn
  assets: [ {name, kind (listed_stake | net_cash | private | real_estate | other), liquid (true/false),
             value_mn: {bear, base, bull}  (gross value of OUR share, $M, each case sourced in sources.md),
             tax_rate (0-1, tax on the gain if sold; 0 for cash), tax_basis_mn (optional; omitted = 0, so the
             whole value is taxed as gain: the conservative reading), source} ]
  holdco_discount: {bear, base, bull}   (0-1, applied to the after-tax separable value)
  holdco_costs_mn_per_year, holdco_cost_multiple   (optional: corporate costs capitalized and subtracted)
  stub: {name, metric (e.g. "EBIT", "FCF after stock pay"), value_mn}   (optional: for the implied stub multiple)

For each case:
  after-tax value of an asset = value - max(0, value - tax_basis) x tax_rate
  separable value             = sum of after-tax values x (1 - holdco discount) - holdco costs x multiple
  implied stub value          = market value - separable value  (what the price pays for everything else)
  implied stub multiple       = implied stub value / stub metric (when the metric is positive)
  liquid backing              = liquid after-tax value x (1 - discount) / market value
A negative implied stub means the separable assets alone are worth more than the whole company at today's price.
The Markdown it prints is what a report quotes, and tools/check_report.py traces report numbers against it.
Gate 6 still decides: a model's hold_reason ("sum-of-parts check still to do") is cleared by hand only after a
report quotes this output. Added 2026-11-28.
"""
import json
import pathlib
import sys
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
CASES = ("bear", "base", "bull")
KINDS = ("listed_stake", "net_cash", "private", "real_estate", "other")


def validate(s):
    out = []
    for k in ("ticker", "price", "price_date", "shares_mn", "assets", "holdco_discount"):
        if k not in s:
            out.append(f"MISSING {k}")
    if out:
        return out
    try:
        date.fromisoformat(s["price_date"])
    except (TypeError, ValueError):
        out.append(f"bad price_date '{s['price_date']}'")
    if not s["price"] > 0 or not s["shares_mn"] > 0:
        out.append("price and shares_mn must be positive")
    if not s["assets"]:
        out.append("assets is empty")
    for c in CASES:
        d = s["holdco_discount"].get(c)
        if d is None or not 0 <= d < 1:
            out.append(f"holdco_discount.{c} must be in [0, 1)")
    for i, a in enumerate(s["assets"]):
        where = a.get("name", f"asset {i + 1}")
        if a.get("kind") not in KINDS:
            out.append(f"{where}: kind '{a.get('kind')}' not one of {', '.join(KINDS)}")
        if not isinstance(a.get("liquid"), bool):
            out.append(f"{where}: liquid must be true or false")
        if not 0 <= a.get("tax_rate", -1) <= 1:
            out.append(f"{where}: tax_rate must be in [0, 1]")
        if not str(a.get("source", "")).strip():
            out.append(f"{where}: no source")
        for c in CASES:
            v = (a.get("value_mn") or {}).get(c)
            if not isinstance(v, (int, float)) or v < 0:
                out.append(f"{where}: value_mn.{c} must be a number >= 0")
        if a.get("kind") == "net_cash" and a.get("tax_rate", 0) != 0:
            out.append(f"{where}: net cash is not taxed (tax_rate 0)")
    st = s.get("stub")
    if st is not None and not isinstance(st.get("value_mn"), (int, float)):
        out.append("stub.value_mn must be a number")
    return out


def after_tax(a, case):
    v = a["value_mn"][case]
    gain = max(0.0, v - a.get("tax_basis_mn", 0.0))
    return v - gain * a["tax_rate"]


def analyze(s):
    mcap = s["price"] * s["shares_mn"]
    costs = s.get("holdco_costs_mn_per_year", 0.0) * s.get("holdco_cost_multiple", 0.0)
    out = {"market_value_mn": mcap, "capitalized_costs_mn": costs, "cases": {}}
    for c in CASES:
        disc = s["holdco_discount"][c]
        gross = sum(a["value_mn"][c] for a in s["assets"])
        at = sum(after_tax(a, c) for a in s["assets"])
        liquid = sum(after_tax(a, c) for a in s["assets"] if a["liquid"]) * (1 - disc)
        sep = at * (1 - disc) - costs
        stub = mcap - sep
        st = s.get("stub")
        mult = stub / st["value_mn"] if st and st["value_mn"] > 0 and stub > 0 else None
        out["cases"][c] = {"gross_mn": gross, "tax_mn": gross - at, "after_tax_mn": at, "discount": disc,
                           "discount_mn": at * disc, "separable_mn": sep, "separable_ps": sep / s["shares_mn"],
                           "stub_mn": stub, "stub_ps": stub / s["shares_mn"], "stub_multiple": mult,
                           "liquid_backing": liquid / mcap, "separable_backing": sep / mcap}
    return out


def render(s, r):
    st = s.get("stub")
    L = [f"# Sum of parts: {s['ticker']} at ${s['price']:.2f} on {s['price_date']}", "",
         f"*tools/sotp_check.py on sotp.json. Market value {r['market_value_mn']:,.1f}M "
         f"({s['shares_mn']:,.3f}M shares). Research only, not advice; Gate 6 still needs the hold cleared by hand.*", "",
         "| Part | Kind | Liquid | Bear $M | Base $M | Bull $M | Tax rate | Source |", "|---|---|---|---|---|---|---|---|"]
    for a in s["assets"]:
        v = a["value_mn"]
        L.append(f"| {a['name']} | {a['kind']} | {'yes' if a['liquid'] else 'no'} | {v['bear']:,.1f} | "
                 f"{v['base']:,.1f} | {v['bull']:,.1f} | {a['tax_rate']:.0%} | {a['source']} |")
    c = r["cases"]
    row = lambda label, f: f"| {label} | " + " | ".join(f(c[k]) for k in CASES) + " |"
    L += ["", "| Per case | Bear | Base | Bull |", "|---|---|---|---|",
          row("Gross separable value $M", lambda x: f"{x['gross_mn']:,.1f}"),
          row("Tax on gains if sold $M", lambda x: f"{x['tax_mn']:,.1f}"),
          row("After-tax value $M", lambda x: f"{x['after_tax_mn']:,.1f}"),
          row("Holding-company discount", lambda x: f"{x['discount']:.0%} ({x['discount_mn']:,.1f}M)"),
          row("Capitalized holdco costs $M", lambda x: f"{r['capitalized_costs_mn']:,.1f}"),
          row("Separable value $M", lambda x: f"{x['separable_mn']:,.1f}"),
          row("Separable value per share", lambda x: f"${x['separable_ps']:.2f}"),
          row("Implied stub value $M", lambda x: f"{x['stub_mn']:,.1f}"),
          row("Implied stub per share", lambda x: f"${x['stub_ps']:.2f}"),
          row(f"Implied stub multiple ({st['metric']} {st['value_mn']:,.1f}M)" if st else "Implied stub multiple",
              lambda x: f"{x['stub_multiple']:.1f}x" if x["stub_multiple"] is not None else
              ("negative stub" if x["stub_mn"] <= 0 else "n/a")),
          row("Market value backed by liquid parts", lambda x: f"{x['liquid_backing']:.1%}"),
          row("Market value backed by all separable parts", lambda x: f"{x['separable_backing']:.1%}"), ""]
    if c["bear"]["stub_mn"] <= 0:
        L.append("- Bear case: the separable parts alone exceed today's market value (negative stub).")
    return "\n".join(L) + "\n"


def load(path):
    p = pathlib.Path(path)
    if p.is_dir():
        p = p / "sotp.json"
    return p, json.loads(p.read_text())


def report_for(path):
    """(text, problems) for one sotp.json or coverage folder."""
    p, s = load(path)
    problems = validate(s)
    if problems:
        return None, problems
    return render(s, analyze(s)), []


def main(argv):
    targets = argv[1:] or sorted(str(p) for p in (ROOT / "coverage").glob("*/sotp.json"))
    if not targets:
        print("no coverage/*/sotp.json yet: nothing to analyze")
        return 0
    bad = 0
    for t in targets:
        text, problems = report_for(t)
        if problems:
            bad += 1
            print(f"{t}: " + "; ".join(problems))
        else:
            print(text)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
