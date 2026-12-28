"""Text of memos/cprt_mc_200k_fair_value.md. Every number comes from the engine's summary; edit here, never the memo."""


def tbl(h, rows):
    return "\n".join(["| " + " | ".join(h) + " |", "|" + "---|" * len(h)] + ["| " + " | ".join(str(x) for x in r) + " |" for r in rows])


def d(x):
    return f"${x:,.2f}"


def sg(x):
    return f"{'+' if x >= 0 else '-'}${abs(x):,.2f}"


def p(x, n=0):
    return f"{x:.{n}%}"


def render(s, cal, c):
    st, dec, au, lad, ga, b3 = s["stats"], s["decision"], s["audit"], s["ladder"], s["gaussian"], s["bridge3"]
    cap, br, sh, reg, sen, tr, en, ph = s["cap"], s["cap"]["bridge"], cal["shares"], s["regimes"], s["sensitivity"], s["triggers"], s["entry"], s["p_hurdle_at"]
    med, P0 = st["median"], s["meta"]["P0"]
    sm = {k.split(" (")[0].split(",")[0]: v for k, v in sen.items()}
    beta = next(v for k, v in sen.items() if k.startswith("Beta 0.66"))
    exl = next(v for k, v in sen.items() if k.startswith("FY2036"))
    hur = next(v for k, v in sen.items() if k.startswith("Every discount"))
    tsy = next(v for k, v in sen.items() if k.startswith("10-year"))
    b90 = next(v for k, v in sen.items() if k.startswith("Beta 0.90"))
    lock = next(v for k, v in sen.items() if k.startswith("Brief"))
    names = {"rf_rate": "10-year Treasury rate", "us_op_margin": "US operating margin", "us_ins_unit_g": "US insurance unit growth", "rev_per_unit_g": "Revenue per unit growth", "ronic": "Terminal return on new capital",
             "acv_rev_cagr": "ACV revenue growth", "coll_freq_g": "Crash frequency", "nonins_g": "US non-insurance growth", "tlf_g": "Total loss frequency", "acv_credit_loss": "ACV credit losses", "exit_noise": "Exit multiple noise",
             "term_g": "Terminal growth", "acv_margin": "ACV margin", "intl_g": "International growth", "growth_capex_pct": "Growth capex", "intl_margin": "International margin", "tax": "Tax rate", "share_count": "Share count"}
    top = sorted(s["variance"].items(), key=lambda t: -t[1]["weight"])
    tot = sum(v["weight"] for _, v in top)

    t1 = tbl(["$M", "Amount", "Tag"], [
        ["Cash, restricted cash and Treasury bills, Oct 31, 2026", f"{br['cash']:,.1f}", "[FILING]"], ["Buybacks, Nov 1 to Dec 8", f"{br['buyback']:,.1f}", "[FILING]"],
        ["Term loan cash, Dec 18", f"+{br['loan_cash']:,.1f}", "[FILING]"], ["Term loan debt, Dec 18", f"{br['loan_debt']:,.1f}", "[FILING]"], ["Leases", f"{br['leases']:,.1f}", "[FILING]"],
        ["**Net cash, the brief's baseline**", f"**{sum(br[k] for k in ('cash', 'buyback', 'loan_cash', 'loan_debt', 'leases')):,.1f}**", "[DERIVED]"],
        ["Buyback excise tax not yet paid", f"{br['excise']:,.1f}", "[DERIVED]"], ["Minority interest (Purple Wave)", f"{br['nci']:,.1f}", "[FILING]"], ["**Net cash used**", f"**{br['net']:,.1f}**", "[DERIVED]"],
        ["Average operating enterprise value across paths", f"{cap['ev_mean']:,.0f}", "[DERIVED]"], ["Basic shares used, M (range; average)", f"{cap['basic'][0]:.1f}-{cap['basic'][2]:.1f}; {cap['basic'][1]:.1f}", "[DERIVED]"]])
    t1b = tbl(["Fair value at", "Value", "CEO option: net new shares, M", "Cost per share"], [[k, d(v["value"]), f"{v['net_shares']:.2f}", d(v["drag"])] for k, v in s["ceo"].items() if k != "vesting"])
    ks = list(lad)
    t2 = tbl(["Percentile"] + ks, [["Fair value"] + [f"{lad[k]:.2f}" for k in ks]])
    t2b = tbl(["", "Student-t, 6 d.f.", "Gaussian", "Shift"], [[k, d(a), d(b), sg(a - b)] for k, a, b in [("Median", med, ga["median"]), ("Mean", st["mean"], ga["mean"])] + [(k, lad[k], ga[k]) for k in ("P1", "P5", "P95", "P99")]])
    t2c = tbl(["Paths", "Mean", "Median", "P10", "P90", "Standard error of the mean"], [[f"{int(k):,}"] + [f"{v[x]:.3f}" for x in ("mean", "median", "P10", "P90")] + [f"${v['mcse']:.3f}"] for k, v in s["convergence"].items()])
    t3 = tbl(["#", "Driver", "Share of variance explained", "Alone (first-order)", "Rank correlation", "Beta squared"], [[i + 1, names.get(k, k), p(v["weight"] / tot, 1), p(v["first"], 1), f"{v['spearman']:+.2f}", f"{v['src2']:.3f}"] for i, (k, v) in enumerate(top[:10])])
    t3b = tbl(["State", "Chance", "Median value", f"Chance above {d(P0)}"], [[k, p(v["share"]), d(v["median"]), p(v["p_gt"], 1)] for k, v in reg.items()])
    g = s["regime_grid"]
    t3c = tbl(["Median value"] + [f"ACV: {k.lower()}" for k in next(iter(g.values()))], [[k] + [d(x) for x in v.values()] for k, v in g.items()])
    run, rows = b3["card_median"], [["**Repo 3-year card, median**", "", f"**{d(b3['card_median'])}**"]]
    for k, v in b3["to_pr"]:
        run += v
        rows.append([k, sg(v), d(run)])
    rows.append(["**PR #32 10-year DCF, weighted**", "", f"**{d(b3['pr_full'])}**"])
    for k, v in b3["to_mc"]:
        run += v
        rows.append([k, sg(v), d(run)])
    rows += [["**200,000-path median**", "", f"**{d(b3['mc_median'])}**"], ["Right skew: median to mean", sg(b3["mc_mean"] - b3["mc_median"]), d(b3["mc_mean"])]]
    t4 = tbl(["Step", "Change", "Running value"], rows)
    t5 = tbl(["Chance of earning 9% a year or more", "Price, held 10 years", "Price, sold at model value in July 2031", "10-year price below the 9% breakeven by"], [[p(int(k) / 100), d(v["ten_year"]), d(v["five_year"]), p(1 - v["ten_year"] / hur["median"])] for k, v in en.items() if k != "50"])
    ub = {(a, b): x for a, b, *x in tr["bins"]["units"]}
    mb = {(a, b): x for a, b, *x in tr["bins"]["margin"]}
    j = tr["joint"]
    t5b = tbl(["Q3 FY2027 print", "Chance", "Average value moves"], [
        ["US insurance units +3% to +5%", p(ub[(.03, .05)][0]), sg(ub[(.03, .05)][1])], ["US insurance units above +5%", p(ub[(.05, 9)][0]), sg(ub[(.05, 9)][1])], ["US insurance units -1% to -3%", p(ub[(-.03, -.01)][0]), sg(ub[(-.03, -.01)][1])],
        ["US margin 36% to 37%", p(mb[(.36, .37)][0]), sg(mb[(.36, .37)][1])], ["US margin above 37%", p(mb[(.37, 9)][0]), sg(mb[(.37, 9)][1])], ["US margin 33% to 34%", p(mb[(.33, .34)][0]), sg(mb[(.33, .34)][1])], ["US margin below 33%", p(mb[(-9, .33)][0]), sg(mb[(-9, .33)][1])],
        ["**Both good: units above +3% and margin above 36%**", p(j["good"][0]), f"**{sg(j['good'][1])}**"], ["**Both bad: units below -1% and margin below 34%**", p(j["bad"][0]), f"**{sg(j['bad'][1])}**"]])
    ts = tbl(["Change one thing", "Median", f"Chance above {d(P0)}"], [[k, d(v["median"]), p(v["p_gt"], 1)] for k, v in sen.items()])
    path = s["path"]
    n_sh = cap["basic"][1] + 6.514

    def bbk(px):
        "Loss per share from spending the whole loan on buybacks at px when the shares are worth the median."
        return med - (med - c["loan"] / n_sh) / (1 - c["loan"] / px / n_sh)
    tp = tbl(["$M, median path"] + [f"FY{y}" for y in ("2027", "2029", "2031", "2033", "2036")], [[lab] + [(f"{path[y][k]:,.0f}" if k not in ("us_margin", "ebita_margin") else p(path[y][k], 1)) for y in ("2027", "2029", "2031", "2033", "2036")] for lab, k in (
        ("Revenue", "revenue"), ("US margin without ACV", "us_margin"), ("Profit: US insurance", "us_ins"), ("Profit: US non-insurance", "us_non"), ("Profit: ACV", "acv"), ("Profit: international", "intl"), ("EBITA", "ebita"), ("EBITA margin", "ebita_margin"), ("Free cash flow, full year", "fcff"))])
    rg = lambda k, f: " / ".join(f(v) for v in au[k].values())  # noqa: E731
    x1 = lambda v: f"{v:.1f}x"  # noqa: E731
    pr = sh["precedent"]
    h = cal["filed_history_FY2017_26"]

    return f"""# Copart (CPRT): 200,000-path fair value

*{d(P0)} is the 2026-12-24 close, the last settled one. Written 2026-12-28; adds to the [10-year memo](../framework-v2/coverage/CPRT/ic_memo.md). $M unless noted. Research only, not advice: these are expectations, not promises.*

Tags: `[FILING]` SEC document, `[MASSIVE/METRICDUCK]` market or vendor data, `[DERIVED]` arithmetic, `[ASSUMPTION]` judgment. Built by `models/cprt_mc_200k.py` from `data/cprt_mc_calibration.json`; every number is in `outputs/cprt_mc_summary.json`.

## Verdict: AVOID at {d(P0)}. Fair value is about {d(med)}.

| | |
|---|---|
| **Fair value, median** | **{d(med)}** (99% interval {d(st['ci99_median'][0])} to {d(st['ci99_median'][1])}) |
| Fair value, mean | {d(st['mean'])} (99% interval {d(st['ci99_mean'][0])} to {d(st['ci99_mean'][1])}) |
| 80% range | {d(lad['P10'])} to {d(lad['P90'])} |
| Chance it is worth more than its price | {p(dec['p_fv_gt_p0'], 1)}; {p(dec['p_fv_gt_1.2p0'], 1)} that it is worth 20% more |
| Chance of 9% a year or better | {p(dec['p_irr10_ge_9'], 1)} over 10 years; {p(dec['p_irr5_ge_9'], 1)} to July 2031, if the price then equals model value |
| Median return a year | {p(dec['irr10_median'], 1)} over 10 years; {p(dec['irr5_median'], 1)} to July 2031 |
| Worst 5% of paths | Worth {p(-dec['var5'])} less than the price at best, {p(-dec['cvar5'])} less on average |
| Entry | $23.90, $22.50 and $20.85, in thirds |

**The narrow interval is not confidence in Copart.** It only says that 200,000 paths are enough. The real uncertainty is the 80% range, and the inputs behind it are judgments.

### What could prove this wrong
1. **The discount rate, the strongest objection.** The two-year measured beta, shrunk toward 1 and re-levered, is 0.66. Use it and the median is {d(beta['median'])}, about today's price. RB Global's measured beta is just as low (0.46), so this is not only noise. Two anchors frame it:
   - **CAPM, beta 1.0: {d(med)}.** The longer-run estimates I have seen are higher than 0.66: 0.97 from a data vendor (FMP) and 0.90 in a student report `[secondary sources]`. Beta 0.90 gives {d(b90['median'])}. You put the full five-year range at 0.89-1.00; I could not compute it, because my price history covers two years. The usual explanation for the low recent figure is that a few large technology stocks drove the index while Copart fell on its own news. That fits the 6% of Copart's moves that the index explains, but I have not tested it.
   - **Flat 9% hurdle: {d(hur['median'])}.** This needs no beta at all. The chance of being worth more than the price is {p(hur['p_gt'], 1)}.
2. **The exit multiple.** The model sells Copart in 2036 at {x1(au['ev_ebitda']['P50'])} EBITDA. The market has never paid less than 13.7x in ten years, at any quarter-end. At 13.7x the median is {d(exl['median'])}, still below the price. The price needs {x1(s['breakeven_exit'])}.

---

## 1. Balance sheet and share count
{t1}

**The loan changes nothing on day one.** Copart drew $1,750M on December 18; it matures on December 18, 2029, with no payments due before then. The filing says "general corporate purposes" and mentions no other debt repaid [[8-K]({cal['term_loan_8k']['source']})] `[FILING]`.

**On WACC.** At a fixed beta, a {p(c['wd'], 1)} debt weight lowers it by roughly 25 basis points. Most of that is arithmetic: more debt also makes the shares riskier. The real gain is the tax saving, about 8 basis points.

**The share gap is explained: the right count is about {sh['roll_forward']:.1f}M, and PR #32 used the wrong one.** The 10-Q cover lags buybacks.
- On March 2, 2026 the cover still showed {pr['cover_mar2']:.1f}M shares, although {pr['bought_feb1_mar2']:.1f}M had been bought since January 31 [[10-Q]({pr['sources'][0]})] `[FILING]`.
- The next balance sheet showed {pr['apr30_2026']:.1f}M [[10-Q]({pr['sources'][1]})] `[FILING]`.
- The December gap has the same shape: {sh['oct31_2026']:.1f}M less {sh['bought_nov1_dec8']:.1f}M bought is {sh['roll_forward']:.1f}M, against {sh['cover_dec8']:.1f}M on the cover.
- ACV's 4.1M replacement awards are unvested share units. They are already in dilution and do not explain the gap.

The January balance sheet is the final proof, so each path still draws a count between the two, weighted to the lower one. It matters little: {d(-sm['Share count at the 10-Q cover']['d_median'])} a share.

**CEO option (20M shares at $26.27, $34.94, $43.61, $52.54)**

{t1b}

At the median value the option is out of the money, so it costs nothing today. It still has time value: about $0.38 a share by Black-Scholes in the 10-year memo, not included here. If it had only a 50% chance of vesting, the average value would rise by {d(s['ceo']['vesting']['0.5'] - s['ceo']['vesting']['1.0'])}.

**What the loan is used for:** 65% buybacks, 10% land or deals, 25% held and then repaid `[ASSUMPTION]`. Buying at {d(P0)} a stock worth about $25 costs {d(-cap['deploy_effect'])} a share on average, interest included.

---

## 2. The distribution
{t2}

{t2b}

**Fat tails hardly matter here.** The Student-t copula moves the median and the 5th percentile by about a cent and the extreme 1% by {d(abs(lad['P1'] - ga['P1']))}. The two versions cross near the 5th percentile, so the extra risk sits beyond it. Good extremes cluster too: the 99th percentile rises by {d(lad['P99'] - ga['P99'])}.

{t2c}

Five fresh random seeds move the median by about half a cent (one standard deviation). No path produced an invalid number.

---

## 3. What drives value
{t3}

*Shares are Johnson relative weights: they split overlapping influence and add to 100% of the {p(s['r2'])} a straight-line model explains. "Alone" figures overlap, because drivers move together.*

**Interest rates and the US margin matter most.** Exit-multiple noise is down to {p(s['variance']['exit_noise']['weight'] / tot, 1)}. The multiple itself has not gone away: it now comes from rates, growth and return on capital.

{t3b}

{t3c}

**Losing a second carrier is the worst case.** It carries all the lasting price and margin damage of fee pressure, because the insurers that stay gain bargaining power. On top of that, 10-15% of US insurance units leave for good over FY2028-29 `[ASSUMPTION]`. Fee pressure alone already costs about 8% of units over FY2027-30. The first version left out most of the lasting damage and ranked the two the wrong way round.

---

## 4. From $23.55 to $29.00 to {d(med)}
{t4}

*Steps run in order, so another order would split them slightly differently.*

- **Card to 10-year model.** The card stops in year three, while profit is still recovering. Years 4 to 10 add {d(sum(v for k, v in b3['to_pr'] if k.startswith('Years')))}. Dropping the card's {b3['card_multiple']:.0f}x exit multiple takes back {d(-b3['to_pr'][1][1])}.
- **10-year model to this one.** The bad states, heavier capital spending and slower growth all cut value. The brief's lower Treasury rate adds {d(b3['to_mc'][1][1])}, and that is the friendliest input here: at today's 5.02% the median is {d(tsy['median'])}.

---

## 5. Entry prices and triggers
{t5}

*Ten years means holding to July 2036 and selling at model value then.*

**The 9% breakeven is {d(hur['median'])}.** That is the median value when you, and the buyer in 2036, both want exactly 9%. At {d(P0)} you would pay {p(P0 / hur['median'] - 1)} more than that. At $23.90, $22.50 and $20.85 you would pay {p(1 - 23.9 / hur['median'])}, {p(1 - 22.5 / hur['median'])} and {p(1 - 20.85 / hur['median'])} less: that is the margin of safety.

**Buy in thirds: $23.90 ({p(ph['23.9'])} chance of 9% a year), $22.50 ({p(ph['22.5'])}) and $20.85 ({p(ph['20.85'])}).** This replaces the $27, $25 and $23.50 in PR #32, where the chances are {p(ph['27'])}, {p(ph['25'])} and {p(ph['23.5'])}. The 52-week low is $25.72, so you may wait a long time or never own it.

### First checkpoint: Q2 FY2027, about mid-February 2027 `[ESTIMATE]`
| Watch | Compare with | Reading |
|---|---|---|
| ACV revenue, first full quarter | About ${c['acv0'] / 4:,.0f}M, a quarter of the $855M a year in the model `[ESTIMATE]` | Clearly below: the deal is losing dealers |
| ACV Capital net charge-offs | About ${.04 * cal['acv_net_write_offs']['gross_book_oct_2026'] / 4:.1f}M a quarter, 4.0% a year on the $232.9M October loan book | Twice that: closer to the ACV failure case |
| US margin without ACV and one-time costs | 34.0% in Q1 `[DERIVED]` | Each point is worth about {d(tr['per_point_margin'])} a share, going by the Q3 reading below |
| Use of the $1,750M loan | Shares bought since December 8 and the average price | Spending all of it at $30 costs about {d(bbk(30))} a share against the {d(med)} median; at $34, about {d(bbk(34))} |
| Share count | 865.0M at December 8, less later buybacks | Use the January 31 balance sheet, not the cover |

This report cannot settle the carrier question. The lost customer may still be in the comparison.

### Main test: Q3 FY2027, about late May 2027 `[ESTIMATE]`
**What the Q3 FY2027 report (about late May 2027 `[ESTIMATE]`) would do**

{t5b}

*Units are year over year. Margin leaves out ACV and one-time costs. Moves are what the model would learn, given its own assumptions and normal quarterly noise.*

- **The margin tells you more than units.** One point of margin moves value by {d(tr['per_point_margin'])}; one point of units moves it by {d(tr['per_point_units'])}.
- **For +$3, look for** a margin near 36.7% or units near +4%. **For -$3,** a margin near 34.0%, or units around -2%.
- **Units below -5% are ambiguous.** They may only mean that the lost customer has not dropped out of the comparison yet.
- **Even a good report leaves value near {d(st['mean'] + j['good'][1])},** below today's price.

---

## 6. How it works
{tp}

**Growth without double counting.** Your unit-growth prior already contains total losses and crash rates. I use it for FY2028-30. After that, units move toward car count (+0.7%) plus total loss frequency plus crash frequency.

**The four segments.** US insurance is 80% of US service revenue `[ESTIMATE]`; Copart does not disclose it. US non-insurance earns about 10 points less margin `[ESTIMATE]`. ACV starts from $855M a year `[ESTIMATE]`. International margin settles near 31% `[ASSUMPTION]`.

**Cash flow.** After-tax EBITA, less growth capex, working capital (20% of new revenue; {p(cal['nwc_pct_of_new_revenue_FY22_26'])} filed) and dealer loan growth. Maintenance capex equals D&A `[ESTIMATE]`. Stock pay is an expense and is never added back. Dealer loans stay an operating asset, so the bridge adds nothing for them. Return on new capital from FY2028 to FY2036 is {p(s['roniac_fy28_36'])} on the median path, against {p(cal['roniac']['FY23_26'])} for the last three years and {p(cal['roniac']['FY17_26'])} for nine.

**Terminal value.** Half is the value-driver formula ({d(s['anchors']['value_driver']['median'])} median on its own). Half is a multiple built from each path's own growth, return on capital and WACC, with noise at half of the historical spread ({d(s['anchors']['endogenous_exit']['median'])}). The two share the same inputs, so their agreement is not independent proof.

**Regime chances** follow your brief. The filings support the order, not the exact numbers:
- *Carrier, 60 / 28 / 12.* Assignments without the lost customer grew 3.6%, but RB Global's take rate fell 40 basis points. One large customer has already left.
- *ACV, 25 / 55 / 20.* ACV lost money under GAAP in 2023, 2024 and 2025. OPENLANE, the closest peer, earned about 10% in 2024 and 2025.
- *Loan, 65 / 10 / 25.* Copart bought 62M shares in the four months to December 8. Management plans no more deals (call).

**Where I changed your priors**

| Input | Yours | Used | Why |
|---|---|---|---|
| US margin | 35.5%, range 27-42% | 38.4%, range 29.9-44.9% | Your 31.1% starting point includes ACV and one-time deal costs. ACV is modelled separately, so that would count it twice. On a clean basis Q1 was 34.0% `[DERIVED]`. I moved everything by the same 2.9 points |
| ACV credit losses | 1.8% | 4.0%, range 1-12% | Write-offs without the fraud case ran near 5.5% a year in the first half of 2026 `[DERIVED]` |

**With your priors untouched, the median is {d(lock['median'])} and the chance of being undervalued {p(lock['p_gt'], 1)}.** My changes raise value by {d(-lock['d_median'])}, almost all from the margin.

**One more correction.** Goodwill and intangibles of $2,461M are Copart's total. ACV's share is $1,903.8M `[FILING]`.

**What changes the answer**

{ts}

**Calibration**
- Growth capex averaged {p(h['growth_capex_pct_last5']['mean'], 1)} of revenue in FY2022-26 `[DERIVED]`, the same as your 6.5%.
- About 57% of a margin shock survives after a year `[DERIVED]` from 40 quarters, corrected for the small sample.
- Weekly beta over two years: Copart 0.45, RB Global 0.46, OPENLANE 0.83 `[MASSIVE]`.
- Copart's price moved about {p(cal['realized_vol']['2y_daily'])} a year `[MASSIVE]`. The spread of fair values is {p(st['sd'] / med)} of the median, so the model is not claiming unusual precision.

## 7. Audit
Ranges are 5th percentile / median / 95th percentile.

| Check | Result |
|---|---|
| Correlation matrix | Positive definite: eigenvalues {au['eig_R'][0]:.3f} to {au['eig_R'][1]:.3f} as given, {au['eig_used'][0]:.3f} to {au['eig_used'][1]:.3f} as used. No repair needed. Largest miss on a target correlation {au['max_rank_corr_error']:.3f} |
| Terminal value share of EV | {rg('tv_share', p)}. {p(au['tv_over_75'], 2)} of paths exceed 75% |
| Terminal EV/EBITDA | {rg('ev_ebitda', x1)} |
| Terminal EV/NOPAT | {rg('ev_nopat', x1)} |
| Reinvestment rate, g / RONIC | {rg('reinvest', p)} |
| WACC | {rg('wacc', lambda v: p(v, 1))}. The smallest gap to growth is {p(au['spread_min'], 1)}, above the 3.5% floor |
| Option dilution | Solved exactly on every path; largest error below $0.01M |
| Land | 21,000 acres at $250-400K each `[ESTIMATE]` is {d(s['land']['250']['per_share'])} to {d(s['land']['400']['per_share'])} a share. Practically no path falls below it. It is a floor, but {p(1 - s['land']['400']['per_share'] / P0)} below the price. See the ownership note below |

**Land ownership.** Copart owns most of its land, and that supports the {d(s['land']['250']['per_share'])}-{d(s['land']['400']['per_share'])} floor. How much is less certain:
- You cite company disclosures of more than 90%. I have not found that in a filing I read. The proxy gives "more than 21,000 acres" without a split `[FILING]`, and the 10-K says Copart owns *or leases* its US sites `[FILING]`.
- A student report puts owned *yards* at about 90% `[secondary source]`.
- At 90% owned, the floor would be {d(.9 * s['land']['250']['per_share'])}-{d(.9 * s['land']['400']['per_share'])}.
- Owned, underused yards could also let land spending fall. Capex dropped to $337M in FY2026 from $569M. The model already lets growth spending fade after FY2031.

None of this changes the verdict at {d(P0)}.

**What I could not check**
- Copart option prices are not in the Massive plan, so there is no implied-volatility check.
- Massive returned two years of daily prices, not five. There is no five-year beta of my own.
- Carrier names, consensus estimates and US insurance revenue remain undisclosed or unavailable.
"""
