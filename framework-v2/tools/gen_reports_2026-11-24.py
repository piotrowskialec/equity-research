"""Historical one-off (2026-11-24): generated the first six reports and their sources.md files.

Kept as the record of how those reports were made. Running it again would OVERWRITE six sources.md files and write
report-2026-11-24.md files from today's models, so it refuses unless asked explicitly (hardened 2026-12-02: it used
paths relative to the working directory and wrote without a guard).
"""
import json, os, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
if __name__ == "__main__" and "--i-know-this-overwrites-sources" not in sys.argv:
    sys.exit("gen_reports_2026-11-24.py is a historical record; it would overwrite coverage/*/sources.md. "
             "Pass --i-know-this-overwrites-sources to run it anyway.")
os.chdir(ROOT)                       # its paths are relative to framework-v2/
sys.path.insert(0, str(ROOT))
from engine.__main__ import run
D="2026-11-24"
CORRECTION = ("\n> **Corrected 2026-11-25.** The growth model now counts the cash the company keeps and charges "
              "buybacks at the modelled price (before, kept cash was ignored and buybacks were free). Same inputs and "
              "prices as 2026-11-24; only the engine changed. See `docs/lessons-learned.md`.\n")
INFO={
"AII":dict(name="American Integrity Insurance",kind="Florida homeowners insurer",event="~2027-02-24 (est.)",evbasis="IR calendar: last year 2026-02-25",hist="9.0%",adv=6.8,dd="-37.5%",
 filing="https://www.sec.gov/Archives/edgar/data/2007587/000200758726000136/aii-20260930.htm",
 why="Cheapest insurer on book (1.49x) with a 26% return on equity, but a Florida hurricane can wipe out a year of earnings; at $29.79 the expected return is {exp} a year, under our 15% bar.",
 sources=[("Equity","$391.16M","10-Q 2026-09-30"),("Shares (basic, weighted)","19.58M","MetricDuck"),("Book per share","$19.98 (no goodwill found)","computed"),("TTM net income","$103.28M","MetricDuck, 4 quarters"),("Payout","0.19 (dividends)","MetricDuck"),("ROE on book","26.4%","computed")],
 bad="A major Florida hurricane in the 2027 or 2028 season plus price competition: ROE 3% → 8%, 0.75x book (below its worst 2-year drawdown)",
 wrong=["Combined ratio above 100% for a full year","Reinsurance cost up more than 20% at the June 1 renewal","Book value per share below $18 at any quarter"],
 ethics="No regulator finding found (web, not exhaustive). Florida insurance claim-handling complaints are an industry-wide issue: check the Florida Office of Insurance Regulation consent orders before buying.",
 extra="Daily trading averages $6.8M (20 days), just above the $5M floor. Hurricane exposure makes each year close to a single event: size at the 2% single-event limit.",
 gaps=["Net retention per hurricane event (MISSING)","Reinsurance program cost and limits (MISSING)","Period-end share count (weighted average used)"]),
"SLDE":dict(name="Slide Insurance",kind="Florida homeowners insurer",event="~2027-02-23 (est.)",evbasis="8-K last year 2026-02-24",hist="7.5%",adv=35.1,dd="-45.3%",
 filing="https://www.sec.gov/Archives/edgar/data/1886428/000119312526437802/slde-20260930.htm",
 why="Very high recent profit (45% return on book) after a light storm year, but it already trades at 2.3x book; expected return {exp} a year.",
 sources=[("Equity","$1.30B","10-Q 2026-09-30"),("Shares (basic, weighted)","119.82M","MetricDuck"),("Book per share","$10.85","computed"),("TTM net income","$582.99M","MetricDuck"),("Buyback yield","7.0%","MetricDuck at 2026-11-23"),("ROE on book","44.8%","computed")],
 bad="Major Florida hurricane and rate cuts: ROE 5% → 10%, 1.0x book",
 wrong=["Combined ratio above 100% for a full year","Policy count growth below 10%","Book value per share below $10"],
 ethics="No regulator finding found (web, not exhaustive). Grew partly by taking policies from Citizens (Florida's state insurer of last resort).",
 extra="Storm-driven: size at the 2% single-event limit.",gaps=["Net retention per event (MISSING)","Reserve development history (MISSING)"]),
"HCI":dict(name="HCI Group",kind="Florida insurer that owns 83.6% of Exzeo",event="~2027-02-24 (est.)",evbasis="8-K last year 2026-02-25",hist="6.1%",adv=33.0,dd="-27.8%",
 filing="https://www.sec.gov/Archives/edgar/data/1400810/000119312526449880/hci-20260930.htm",
 why="Book model gives {exp} a year, but it misprices HCI: its 75M Exzeo shares are worth ~$1.10bn at market against ~$249M of book. A sum-of-parts model is needed before a rating.",
 sources=[("Equity attributable to HCI","$1,121.28M","10-Q 2026-09-30"),("Shares outstanding","12,437,958","10-Q"),("Book per share","$90.15","computed"),("Exzeo shares owned","75,000,000 of 89,715,825 (83.6%)","10-Q XBRL"),("Exzeo stake at $14.64","~$1.10bn","computed"),("TTM net income","$328.36M","MetricDuck")],
 bad="Major Florida hurricane: ROE 5% → 10%, 1.1x book",
 wrong=["Combined ratio above 100% for a full year","Exzeo stock below $10 (stake value down a third)","Book per share below $85"],
 ethics="No regulator finding found (web, not exhaustive).",
 extra="Rating held at WATCH (model limit, not a verdict). Storm-driven: 2% single-event limit.",gaps=["Sum-of-parts model (engine has none): MISSING","Net retention per event (MISSING)"]),
"MIAX":dict(name="Miami International Holdings",kind="options and futures exchange operator",event="~2027-02-24 (est.)",evbasis="8-K last year 2026-02-25",hist="4.3%",adv=43.6,dd="-48.0%",
 filing="https://www.sec.gov/Archives/edgar/data/1438472/000162828026068667/miax-20260930.htm",
 why="Reported profit is inflated by investment, derivative and business-sale gains; on cash flow after stock pay (~$165M) the expected return is {exp} a year at $37.75, under our 15% bar.",
 sources=[("Operating cash flow TTM","$253.70M","MetricDuck"),("Capex TTM","$33.55M","MetricDuck"),("Stock pay TTM","$33.06M","MetricDuck stock_comp"),("Interest on $699M cash, after tax","~$22M (est.)","computed"),("FCF after stock pay","~$165M","computed"),("Revenue TTM","$1.50bn (gross, includes rebates)","MetricDuck"),("Shares","99,945,378","10-Q"),("Net cash","$697.3M","MetricDuck")],
 bad="Options volumes fall back and fee competition: no growth, 9% margin, 10x",
 wrong=["Options market share falling 2 quarters in a row","FCF after stock pay below $120M","Share count up more than 3% in a year"],
 ethics="No regulator finding found (web, not exhaustive).",extra="",gaps=["Exact split of one-off gains (read MD&A)","Clearing-related cash in operating cash flow (MISSING)"]),
"SEIC":dict(name="SEI Investments",kind="asset manager and investment-platform provider",event="~2027-01-27 (est.)",evbasis="8-K last year 2026-01-28",hist="3.8%",adv=65.2,dd="-23.3%",
 filing="https://www.sec.gov/Archives/edgar/data/350894/000035089426000058/seic-20260930.htm",
 why="High-quality, buyback-heavy platform business, but at 20x FCF after stock pay the expected return is {exp} a year.",
 sources=[("Operating cash flow TTM","$691.73M","MetricDuck"),("Capex TTM","$26.27M","MetricDuck"),("Stock pay TTM","$58.38M","MetricDuck"),("Interest on cash, after tax","~$12.6M (est.)","computed"),("FCF after stock pay","~$594.5M","computed"),("Revenue TTM","$2.53bn (+12.8%)","MetricDuck"),("Shares","118,942,181","10-Q"),("Goodwill","$392.2M","10-Q XBRL")],
 bad="Market fall and fee pressure: flat revenue, 20% margin, 13x",
 wrong=["Revenue growth below 5% for 2 quarters","Operating margin below 25%","Net new sales turning negative"],
 ethics="No regulator finding found (web, not exhaustive).",extra="",gaps=["Earnings from the LSV stake included in operating cash flow (not separated)"]),
"TROW":dict(name="T. Rowe Price",kind="asset manager",event="~2027-02-03 (est.)",evbasis="8-K last year 2026-02-04",hist="3.8%",adv=236.7,dd="-35.6%",
 filing="https://www.sec.gov/Archives/edgar/data/1113169/000111316926000005/trow-20260930.htm",
 why="Pays out most of its cash and trades at 14x FCF after stock pay, but long-running outflows from active funds cap growth; {exp} a year including dividends.",
 sources=[("Operating cash flow TTM","$1.87bn","MetricDuck"),("Capex TTM","$267.8M","MetricDuck"),("Stock pay TTM","$218.2M","MetricDuck"),("Interest on $3.77bn cash, after tax","~$119M (est.)","computed"),("FCF after stock pay","~$1,265M","computed"),("Revenue TTM","$7.70bn (+6.9%)","MetricDuck"),("Shares","213,325,929 (2026-10-27)","10-Q cover"),("Dividend payout","~90% of FCF (est. from 0.52 of net income)","computed")],
 bad="Bear market (-12% revenue) and continued outflows: margin 12%, 10x",
 wrong=["Net outflows above 5% of assets in a year","Operating margin below 25%","Dividend cut"],
 ethics="No regulator finding found (web, not exhaustive).",extra="",implied="6.1% (quality C: thin legs; screen 2026-11-24, corrected 2026-11-25)",gaps=["Operating cash flow includes consolidated-fund flows (not separated)"]),
}
def table_row(c, r, k):
    s = c["scenarios"][k]
    return r["per_scenario_return_per_year"][k]
for tk,i in INFO.items():
    c=json.load(open(f"coverage/{tk}/model.json"))
    sc,_,r=run(c)
    exp=r["expected_return_per_year"]; buy=r["buy_below"]; price=c["price"]
    dec=r["decision"]; rating=dec["rating"]
    failed=[f"{n} ({why})" for n,ok,why in dec["gates"] if not ok]
    order=["Bad","Weak","Expected","Strong"]
    rows=[]
    for k in order:
        s=c["scenarios"][k]
        if c["type"]=="financial":
            what=f"ROE {s['roe_y1']:.0%} → {s['roe_y3']:.0%}, {s['price_to_book_y3']}x book, shares {s['share_change']:+.0%}/yr"
        else:
            what=f"growth {s['growth_y1']:.0%} → {s['growth_y3']:.0%}, FCF margin {s['margin_y3']:.1%}, {s['multiple_y3']}x FCF, shares {s['share_change']:+.0%}/yr"
        if k=="Bad": what=i["bad"]
        end=sc[k]["price"]+sc[k]["divs"]
        rows.append(f"| {k} | {c['scenarios'][k]['prob']:.0%} | {what} | ${sc[k]['price']:.2f}" + (f" + ${sc[k]['divs']:.2f} div" if sc[k]['divs']>0.005 else "") + f" | {r['per_scenario_return_per_year'][k]:+.1%} |")
    d=json.loads(json.dumps(c))
    key="price_to_book_y3" if c["type"]=="financial" else "multiple_y3"
    for s in d["scenarios"].values(): s[key]*=0.8
    _,_,r2=run(d)
    model_note = "book value and return on equity (financial model)" if c["type"]=="financial" else "FCF after stock pay (growth model; capital-light financial, see lessons-learned)"
    rep=f"""# {i['name']} ({tk}): {rating}, buy below ${buy:.2f}
*Price ${price} on {D} (Massive). Data through the [latest 10-Q]({i['filing']}). Type: {c['type']} — {i['kind']}; valued on {model_note}.*
{CORRECTION if c['type']=='growth' else ''}
**In one sentence:** {i['why'].format(exp=f'{exp:.1%}')}

| Expected return / yr | Compounded / yr | Chance of loss | Worst case | Buy below | Trim above |
|---|---|---|---|---|---|
| {exp:.1%} | {r['compounded_return_per_year']:.1%} | {r['chance_of_loss']:.0%} | {r['worst_total_return']:.0%} ({r['worst_scenario']}) | **${buy:.2f}** | ${r['trim_above']:.2f} |

## 1. Next event
| Date | Event | Market expects (implied move) | Our view | If good | If bad |
|---|---|---|---|---|---|
| {i['event']} | Q4 FY26 results | {(i['implied'] if i.get('implied') else 'MISSING: options too thin or no expiry spans the date')} (see `screens/2026-11-24-finviz-implied-move`). Past reports averaged {i['hist']} | Not enough evidence for a directional view | Expected path | Weak path |

Is our view already in the price? {'No: price is below our buy level.' if rating=='BUY' else f'Yes: at ${price} the market prices more than our 15%-a-year bar allows (buy below ${buy:.2f}).'}

## 2. Scenarios (bad case first)
| Scenario | Chance | What has to happen | Price in 3 years | Return / yr |
|---|---|---|---|---|
""" + "\n".join(rows) + f"""

Chances, returns on equity / margins and year-3 multiples are judgment. With year-3 multiples 20% lower the expected return is {r2['expected_return_per_year']:.1%} a year (buy below ${r2['buy_below']:.2f}). Worst 2-year drawdown of the stock: {c['worst_drawdown_2y']:.1%} (Massive closes); our bad case is {r['worst_total_return']:.0%}. {('**Bad case too soft:** it is milder than the real drawdown, which breaks the rule in `docs/lessons-learned.md`. Rebuild it before any buy.' if r['worst_total_return'] > c['worst_drawdown_2y'] else 'Bad case is at least as bad as the real drawdown.')}

## 3. The numbers
| Figure | Value | Source |
|---|---|---|
""" + "\n".join(f"| {a} | {b} | {s} |" for a,b,s in i['sources']) + f"""

Average daily trading (20 days): ${i['adv']}M.

## 4. What would prove us wrong
""" + "\n".join(f"{n+1}. {w}" for n,w in enumerate(i['wrong'])) + f"""

## 5. Position
{('No buy at $'+str(price)+'. Engine gates not passed: '+'; '.join(failed)+'.') if rating=='WATCH' else 'Buy: every engine gate passes.'} Buy up to {dec['max_size']:.0%} at ≤ ${buy:.2f} once every gate passes; add to the limit only after the next report confirms the Expected path. {i['extra']} Worst case at that size: {dec['portfolio_loss_at_worst']:.1%} of the portfolio.

## 6. Ethics check
{i['ethics']}

## 7. Estimates and gaps
""" + "\n".join(f"- {g}" for g in i['gaps'] + [f"Engine warning: {w}" for w in r['warnings']]) + """
- Next report date is an estimate from last year's filing date.
- All scenario chances, returns and multiples are judgment.

*Research, not personal financial advice.*
"""
    open(f"coverage/{tk}/report-{D}.md","w").write(rep)
    src="# "+tk+": sources (as of "+D+")\n\n| Figure | Value | Source |\n|---|---|---|\n"+ "\n".join(f"| {a} | {b} | {s} |" for a,b,s in i['sources']) + f"\n| Price | ${price} | Massive close {D} |\n| 20-day average trading | ${i['adv']}M | Massive daily bars |\n| Worst 2-year drawdown | {i['dd']} | Massive daily bars |\n| Next report | {i['event']} | {i['evbasis']} |\n| Filing | [latest 10-Q]({i['filing']}) | SEC |\n"
    open(f"coverage/{tk}/sources.md","w").write(src)
    print(tk, rating, f"{exp:.1%}", f"{buy:.2f}", price)
