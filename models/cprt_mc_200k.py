"""Copart (CPRT): 200,000-path fair value engine with a Student-t copula. Research only, not advice.

    python3 models/cprt_mc_calibrate.py      # writes data/cprt_mc_calibration.json (inputs)
    python3 models/cprt_mc_200k.py           # writes outputs/cprt_mc_summary.json and memos/cprt_mc_200k_fair_value.md

$M and FY (July) unless noted. Needs numpy and scipy. One path = one draw of 10 correlated drivers, 15 independent ones
and three regimes, run through a 10-year, four-segment model (FY2027-36), two terminal value anchors, the pro forma
equity bridge and an exact treasury-stock solution for every option layer. Memo text lives in cprt_mc_memo.py.

EBITA = GAAP operating income before (a) amortization of ACV-acquired intangibles (non-cash, not tax deductible in a stock
deal) and (b) the CEO option expense (charged through dilution instead). All other stock pay is an expense, never added back.
"""
import json
import multiprocessing as mp
import pathlib
import sys
import time

import numpy as np
from scipy import special, stats

ROOT = pathlib.Path(__file__).resolve().parents[1]
CAL = json.loads((ROOT / "data/cprt_mc_calibration.json").read_text())
N, SEED, NU = 200_000, 42, 6
P0 = CAL["price"]["P0"]
YRS = np.arange(2027, 2037)

# ---------------------------------------------------------------- priors (brief), with two logged overrides
KEYS = ["us_ins_unit_g", "tlf_g", "coll_freq_g", "rev_per_unit_g", "us_op_margin", "acv_rev_cagr", "acv_credit_loss", "growth_capex_pct", "rf_rate", "term_g"]
LOCKED = {  # family, mean, sd, low, high: exactly as in the brief
    "us_ins_unit_g": ("skewnorm", .032, .026, -.08, .10), "tlf_g": ("normal", .018, .009, -.005, .045), "coll_freq_g": ("normal", -.012, .011, -.045, .02),
    "rev_per_unit_g": ("normal", .028, .020, -.04, .08), "us_op_margin": ("beta", .355, .028, .27, .42), "acv_rev_cagr": ("lognormal", .115, .045, .02, .24),
    "acv_credit_loss": ("lognormal", .018, .011, .005, .075), "growth_capex_pct": ("beta", .065, .022, .025, .13), "rf_rate": ("normal", .0475, .0065, .03, .065),
    "term_g": ("beta", .030, .0045, .02, .04)}
BASIS = .029  # reported US margin 31.1% -> 34.0% without the ACV stub and one-time deal cost [FILING/DERIVED]
OVERRIDE = {"us_op_margin": ("beta", .355 + BASIS, .028, .27 + BASIS, .42 + BASIS), "acv_credit_loss": ("lognormal", .040, .016, .010, .12)}
R = np.array([
    [1.00, .55, .45, .15, .60, .20, -.15, .35, -.10, .25], [.55, 1.00, -.35, .05, .25, .05, .00, .20, .00, .15], [.45, -.35, 1.00, .10, .25, .15, -.10, .15, -.05, .10],
    [.15, .05, .10, 1.00, .40, .50, -.45, .10, -.25, .20], [.60, .25, .25, .40, 1.00, .25, -.20, .10, -.15, .35], [.20, .05, .15, .50, .25, 1.00, -.40, .15, -.25, .30],
    [-.15, .00, -.10, -.45, -.20, -.40, 1.00, -.10, .35, -.20], [.35, .20, .15, .10, .10, .15, -.10, 1.00, -.10, .25], [-.10, .00, -.05, -.25, -.15, -.25, .35, -.10, 1.00, .25],
    [.25, .15, .10, .20, .35, .30, -.20, .25, .25, 1.00]])
EXTRA = ["nonins_g", "intl_g", "intl_margin", "ronic", "exit_noise", "acv_margin", "shares", "tax", "regA", "regB", "regC", "shock", "lap", "deploy", "ma_return"]
DIM = 10 + 1 + len(EXTRA)

C = dict(  # every constant that is judgment, in one place [ASSUMPTION] unless noted
    pA=(.60, .28, .12), pB=(.25, .55, .20), pC=(.65, .10, .25),       # clean/pressure/second loss; synergy/base/failure; buybacks/land+M&A/hold then repay
    phi_m=.57, phi_g=.60,                                             # yearly persistence: margin [DERIVED, bias-corrected quarterly AR(1)]; growth
    parc=.007, rpu_lr=.025, nonins=(.065, .025, .04), intl=(.085, .03, .045), intl_veh_gap=.06, intl_m=(.31, .03),
    acv0=855.0, acv_shift=(.03, 0.0, -.07), acv_m=((.19, .025), (.11, .03), (.02, .02)), acv_ramp=(0, .10, .25, .45, .60, .75, .85, .93, 1, 1), acv_lr=.04, friction=.01, fail_loss=2.5,
    press=dict(units=-.02, rpu=-.01, margin=-.02), loss=dict(lo=.08, hi=.12, ins_share=.80, transient=-.025), p_lap=.75,
    seg_gap=.10, ronic=(.19, .022, .14, .24), ronic_rho=.5, noise=.115, nwc=.20, tax=(.21, .24), da=(.054, .045), beta=1.0, erp=.05, wd=.0555, kd=.0125,
    cash=2252.013, buyback=1165.8, loan=1750.0, leases=134.878, excise=18.854, nci=15.419, lease_i=134.878 * .053, book=225.5, sh=(865.009, 872.262), vest=1.0, base_capex27=.02, fade_capex=True, regimes=True, m0=.3405)
RSU = 6.514
OPT = [(14.679, 26.21), (4.843, 23.67)]                               # filed, other employees
CEO = [(5.0, 26.27), (5.0, 34.94), (5.0, 43.61), (5.0, 52.54)]        # filed
T_END = .589                                                          # Dec 28, 2026 -> Jul 31, 2027
TM = np.array([T_END / 2] + [T_END + k + .5 for k in range(9)])
T5, T10 = T_END + 4, T_END + 9


def nearest_pd(a, eps=1e-8):
    """Higham (2002) alternating projections to the nearest correlation matrix."""
    x, ds = a.copy(), np.zeros_like(a)
    for _ in range(200):
        r = x - ds
        w, v = np.linalg.eigh(r)
        xp = (v * np.maximum(w, eps)) @ v.T
        ds = xp - r
        x = xp.copy()
        np.fill_diagonal(x, 1.0)
        if np.linalg.eigvalsh(x)[0] > 0 and np.abs(x - xp).max() < 1e-10:
            break
    return x


PEAR = 2 * np.sin(np.pi * R / 6)       # Spearman target -> copula parameter
EIG_R, EIG_P = np.linalg.eigvalsh(R), np.linalg.eigvalsh(PEAR)
CORR = PEAR if EIG_P[0] > 1e-8 else nearest_pd(PEAR)
CHOL = np.linalg.cholesky(CORR)


def ppf(spec, u):
    """Inverse of each marginal, truncated to its hard bounds."""
    fam, mu, sd, lo, hi = spec
    if fam == "beta":
        m, v = (mu - lo) / (hi - lo), (sd / (hi - lo)) ** 2
        k = m * (1 - m) / v - 1
        return lo + (hi - lo) * special.betaincinv(m * k, (1 - m) * k, u)
    if fam == "normal":
        a, b = special.ndtr((lo - mu) / sd), special.ndtr((hi - mu) / sd)
        return mu + sd * special.ndtri(a + u * (b - a))
    if fam == "lognormal":
        s2 = np.log(1 + (sd / mu) ** 2)
        m, s = np.log(mu) - s2 / 2, np.sqrt(s2)
        a, b = special.ndtr((np.log(lo) - m) / s), special.ndtr((np.log(hi) - m) / s)
        return np.exp(m + s * special.ndtri(a + u * (b - a)))
    al = -2.0                          # skew-normal, left tail longer: a lost carrier hurts faster than a won one helps
    d = al / np.sqrt(1 + al * al)
    w = sd / np.sqrt(1 - 2 * d * d / np.pi)
    x = np.linspace(lo, hi, 20001)
    c = stats.skewnorm.cdf(x, al, mu - w * d * np.sqrt(2 / np.pi), w)
    return np.interp(u, (c - c[0]) / (c[-1] - c[0]), x)


def draws(n=N, seed=SEED):
    """Scrambled Sobol points plus their antithetic mirrors, interleaved so that any even prefix is balanced."""
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")    # n/2 is not a power of two; fine for scrambled points
        u = stats.qmc.Sobol(DIM, scramble=True, seed=seed).random(n // 2)
    u = np.clip(u, 1e-9, 1 - 1e-9)
    out = np.empty((n, DIM))
    out[0::2], out[1::2] = u, 1 - u
    return out


def per_share(eq, base, vest):
    """Exact fixed point P*(base + RSU) + sum n*max(P-K,0) = equity: piecewise linear in P, so it has a closed form."""
    lay = sorted([(k, n) for n, k in OPT] + [(k, n * vest) for n, k in CEO if vest > 0])
    sh, add = base + RSU, 0.0
    p = eq / sh
    for k, n in lay:
        sh, add = sh + n, add + n * k
        p = np.where(p > k, (eq + add) / sh, p)
    return np.maximum(p, 0.0)


def simulate(U, copula="t", c=None, priors=None, full=True):
    c = {**C, **(c or {})}
    pr = {**LOCKED, **OVERRIDE, **(priors or {})}
    n = len(U)
    z = special.ndtri(U[:, :10]) @ CHOL.T
    if copula == "t":
        z = z * np.sqrt(NU / stats.chi2.ppf(U[:, 10], NU))[:, None]
        u10 = np.clip(special.stdtr(NU, z), 1e-9, 1 - 1e-9)
    else:
        u10 = special.ndtr(z)
    x = {k: ppf(pr[k], u10[:, i]) for i, k in enumerate(KEYS)}
    g10 = special.ndtri(u10)
    e = {k: U[:, 11 + i] for i, k in enumerate(EXTRA)}
    q = {k: special.ndtri(e[k]) for k in ("nonins_g", "intl_g", "intl_margin", "ronic", "exit_noise", "acv_margin")}
    reg = {k: np.searchsorted(np.cumsum(c[p])[:2], e[k]) for k, p in (("regA", "pA"), ("regB", "pB"), ("regC", "pC"))}
    A, B, D = reg["regA"], reg["regB"], reg["regC"]
    if not c["regimes"]:
        A, B = np.zeros(n, int), np.ones(n, int)
    a2, a3 = (A == 1) * 1.0, (A == 2) * 1.0
    # a second carrier leaving contains the fee-pressure case: the same lasting price and margin loss on the cars that stay,
    # plus a permanent step down in units (never recovered) and a temporary margin hit from idle yards
    ap = a2 + a3
    tax = c["tax"][0] + (c["tax"][1] - c["tax"][0]) * e["tax"]

    # ---- US insurance: near-term growth (FY28-30) is the draw; later it decays to car parc + total loss rate + crash rate
    d1 = x["us_ins_unit_g"] + a2 * c["press"]["units"]
    lap = e["lap"] < c["p_lap"]
    q3 = np.where(lap, .6 * d1, -.05 + a2 * c["press"]["units"])
    q4 = np.where(lap, .8 * d1, -.01 + a2 * c["press"]["units"])
    lr = c["parc"] + x["tlf_g"] + x["coll_freq_g"]
    S = (c["loss"]["lo"] + (c["loss"]["hi"] - c["loss"]["lo"]) * e["shock"]) / c["loss"]["ins_share"] * a3
    dp = x["rev_per_unit_g"] + ap * c["press"]["rpu"]
    zn = .3 * g10[:, 0] + .3 * g10[:, 3] + np.sqrt(1 - .18 - .18 * CORR[0, 3]) * q["nonins_g"]
    dn, di = c["nonins"][0] + c["nonins"][1] * zn, c["intl"][0] + c["intl"][1] * q["intl_g"]
    da_ = x["acv_rev_cagr"] + np.take(c["acv_shift"], B)
    zm = .3 * g10[:, 5] + np.sqrt(.91) * q["acv_margin"]
    am = np.take([m for m, _ in c["acv_m"]], B) + np.take([s for _, s in c["acv_m"]], B) * zm
    mstar = x["us_op_margin"] + ap * c["press"]["margin"]
    im = c["intl_m"][0] + c["intl_m"][1] * q["intl_margin"]
    lo, hi = c["ronic"][2:]
    ronic = ppf(("beta", *c["ronic"]), special.ndtr(c["ronic_rho"] * g10[:, 4] + np.sqrt(1 - c["ronic_rho"] ** 2) * q["ronic"]))

    ins, non, isv, iveh = 3388.287 * .8, 3388.287 * .2 + 419.143, 581.233, 277.546
    w0 = non / (ins + non)
    acv = np.full(n, c["acv0"])
    core_prev = np.full(n, 4666.209)
    book, REV, EB, SEG, FCF, capg = np.full(n, c["book"]), [], [], [], [], None
    pre = []
    for t in range(10):
        fade = c["phi_g"] ** max(0, t - 3)
        if t == 0:
            gu = (-.071 - .065 + q3 + q4) / 4
            gp, gn, gi, gv = .018, .07, .125, .04
        else:
            gu = lr + (d1 - lr) * fade - (S / 2 if t in (1, 2) else 0) - (.01 * ~lap if t == 1 else 0)
            gp = c["rpu_lr"] + (dp - c["rpu_lr"]) * fade
            gn, gi = c["nonins"][2] + (dn - c["nonins"][2]) * fade, c["intl"][2] + (di - c["intl"][2]) * fade
            gv = np.maximum(gi - c["intl_veh_gap"] * fade, .02 * (1 - fade))
            acv = acv * (1 + (da_ if t <= 4 else c["acv_lr"] + (da_ - c["acv_lr"]) * c["phi_g"] ** (t - 4)))
        ins, non = ins * (1 + gu) * (1 + gp), non * (1 + gn)
        isv, iveh = isv * (1 + gi), iveh * (1 + gv)
        m = mstar + (c["m0"] - mstar) * c["phi_m"] ** (t + .5) + a3 * c["loss"]["transient"] * (0 if t == 0 else c["phi_m"] ** max(0, t - 2))
        us = ins + non
        w2 = non / us
        op_us = us * (m - c["seg_gap"] * (w2 - w0))
        op_non = non * (m - c["seg_gap"] * (1 - w0))
        op_in = (isv + iveh) * (im + (.277 - im) * .8 ** t)
        loss = x["acv_credit_loss"] * np.where((B == 2) & (1 <= t <= 3), c["fail_loss"], 1.0) * book
        op_acv = acv * (am * c["acv_ramp"][t] - (c["friction"] if t <= 1 else 0)) - loss
        core = us + isv + iveh
        eb = op_us + op_in + op_acv
        nb = c["book"] * acv / c["acv0"]
        pre.append((core + acv, eb, core, acv, c["nwc"] * (core - core_prev), nb - book))
        SEG.append((op_us - op_non, op_non, op_acv, op_in, m))
        core_prev, book = core, nb
    rev = np.stack([p[0] for p in pre], 1)
    ebita = np.stack([p[1] for p in pre], 1)
    nopat = (ebita + c["lease_i"] * rev / rev[:, :1]) * (1 - tax)[:, None]
    dnwc, dfin = np.stack([p[4] for p in pre], 1), np.stack([p[5] for p in pre], 1)
    da = np.stack([c["da"][0] * p[2] + c["da"][1] * p[3] for p in pre], 1)

    wacc = (1 - c["wd"]) * (x["rf_rate"] + c["beta"] * c["erp"]) + c["wd"] * (x["rf_rate"] + c["kd"]) * (1 - tax)
    if c.get("fix_wacc"):              # stress only
        wacc = np.full(n, c["fix_wacc"])
    g = np.minimum(x["term_g"], wacc - .035)
    clipped = float(np.mean(g < x["term_g"]))
    # growth capex: the draw rules FY29-31, then moves in a straight line to what terminal growth needs by FY36
    need = np.maximum(g / ronic * nopat[:, 9] - dnwc[:, 9] - dfin[:, 9], 0) / rev[:, 9]
    dc = x["growth_capex_pct"]
    pct = np.stack([np.full(n, c["base_capex27"]), (c["base_capex27"] + dc) / 2, dc, dc, dc] + [dc + (need - dc) * (k / 5 if c["fade_capex"] else 0) for k in range(1, 6)], 1)
    fcff = nopat - pct * rev - dnwc - dfin
    fcff[:, 0] *= .75                  # the balance sheet is dated Oct 31: nine months left in FY2027

    # ---- terminal value, two anchors
    N10 = nopat[:, 9]
    vd = N10 * (1 + g) * (1 - g / ronic) / (wacc - g)
    g_end = np.clip(rev[:, 9] / rev[:, 8] - 1, 0, .08)
    pv, lvl = np.zeros(n), np.ones(n)
    for k in range(1, 11):             # ten more years: growth fades from its year-10 rate to g
        gk = g_end + (g - g_end) * k / 10
        lvl = lvl * (1 + gk)
        pv += lvl * (1 - gk / ronic) / (1 + wacc) ** (k - .5)
    mult = (pv + lvl * (1 + g) * (1 - g / ronic) / (wacc - g) / (1 + wacc) ** 9.5) * np.exp(c["noise"] * q["exit_noise"] - c["noise"] ** 2 / 2)
    vd_end = vd * (1 + wacc) ** .5      # both values stated at Jul 31, 2036
    ex = N10 * mult
    if c.get("force_exit"):             # stress only: a fixed EV/EBITDA for every path
        vd_end = ex = c["force_exit"] * (ebita[:, 9] + da[:, 9])

    fixed = c["cash"] - c["buyback"] + c["loan"] - c["loan"] - c["leases"] - c["excise"] - c["nci"]
    base = c["sh"][0] + (c["sh"][1] - c["sh"][0]) * (1 - np.sqrt(1 - e["shares"]))   # triangular, mode at the roll-forward
    # ---- what the $1,750M does
    L, mth = c["loan"], .25 + .75 * e["deploy"]
    carry = -L * (.01 + .0025 * e["deploy"]) * (1 - tax) * np.where(D == 2, 2 * mth, mth)
    ma = np.where(D == 1, L * np.clip((.06 + .08 * e["ma_return"]) * .9 / wacc - 1, -.5, .5), 0.0)
    bb = np.where(D == 0, L, 0.0)

    def equity(tv, w):
        """Per-share value: operating EV + bridge + loan use. Buybacks are made at the market price P0."""
        disc = (1 + w)[:, None] ** TM[None, :]
        pvf = (fcff / disc).sum(1)
        ptv = tv / (1 + w) ** T10
        eq = pvf + ptv + fixed + carry + ma
        return pvf, ptv, per_share(eq - bb, base - bb / P0, c["vest"]), eq
    tv = .5 * vd_end + .5 * ex
    pvf, ptv, fv, eq = equity(tv, wacc)
    out = dict(fv=fv, x=x, wacc=wacc, g=g, ronic=ronic, A=A, B=B, D=D)
    if not full:
        return out
    r9 = np.full(n, .09)
    cumw = (1 + wacc)[:, None] ** (TM[None, 5:] - T5)
    ev5 = (fcff[:, 5:] / cumw).sum(1) + tv / (1 + wacc) ** (T10 - T5)

    def v5(r):
        q_ = (fcff[:, :5] / (1 + r)[:, None] ** TM[None, :5]).sum(1) + ev5 / (1 + r) ** T5 + fixed + carry + ma
        return per_share(q_ - bb, base - bb / P0, c["vest"])

    def irr(f):
        a, b = np.full(n, -.30), np.full(n, .60)
        for _ in range(26):
            mid = (a + b) / 2
            up = f(mid) > P0
            a, b = np.where(up, mid, a), np.where(up, b, mid)
        return (a + b) / 2
    eb10 = ebita[:, 9] + da[:, 9]
    out.update(fv_vd=equity(vd_end, wacc)[2], fv_ex=equity(ex, wacc)[2], v9_10=equity(tv, r9)[2], v9_5=v5(r9), irr10=irr(lambda r: equity(tv, r)[2]), irr5=irr(v5),
               ev=pvf + ptv, tvshare=ptv / (pvf + ptv), ev_ebitda=tv / eb10, ev_nopat=tv / N10, vd_nopat=vd_end / N10, ex_nopat=ex / N10, reinvest=g / ronic, clipped=clipped,
               fv_nodeploy=per_share(eq - carry - ma, base, c["vest"]), fv_noceo=per_share(eq - bb, base - bb / P0, 0.0), eq=eq - bb, base=base - bb / P0, basic=base, carry=carry, ma=ma,
               rev=rev, ebita=ebita, nopat=nopat, fcff=fcff, seg=SEG, da=da, fixed=fixed, equity=equity, eb10=eb10, tax=tax, mstar=mstar, q3=q3, m27=SEG[0][4], spread=wacc - g,
               extra=dict(nonins_g=dn, intl_g=di, intl_margin=im, ronic=ronic, exit_noise=q["exit_noise"], acv_margin=am, tax=tax, share_count=base))
    return out


def ladder(v, ps=(1, 5, 10, 20, 25, 33, 50, 67, 75, 80, 90, 95, 99)):
    return {f"P{p}": float(np.percentile(v, p)) for p in ps}


def moments(v, reps=400):
    n, s = len(v), v.std(ddof=1)
    h, ed = np.histogram(v, 200)
    k = np.convolve(h, np.ones(9) / 9, "same").argmax()
    pairs = v.reshape(-1, 2)
    rng = np.random.default_rng(SEED)
    bm, bd = [], []
    for _ in range(reps):               # resample antithetic pairs, not single paths
        w = pairs[rng.integers(0, len(pairs), len(pairs))]
        bm.append(w.mean())
        bd.append(np.median(w))
    f = lambda b: [float(np.percentile(b, .5)), float(np.percentile(b, 99.5))]  # noqa: E731
    return dict(mean=float(v.mean()), median=float(np.median(v)), mode=float((ed[k] + ed[k + 1]) / 2), sd=float(s), skew=float(stats.skew(v)), ex_kurtosis=float(stats.kurtosis(v)),
                mcse_mean=float(s / n ** .5), mcse_median=float(np.std(bd, ddof=1)), ci99_mean=f(bm), ci99_median=f(bd))


def decompose(o):
    """Spearman, squared standardized regression betas, first-order variance share E-binned, and Johnson relative weights (sum = R2)."""
    y = o["fv"]
    X = {**o["x"], **o["extra"]}
    names = list(X)
    n = len(y)
    first = {}
    for k in names:
        r = (np.argsort(np.argsort(X[k])) * 50) // n
        m = np.bincount(r, y) / np.bincount(r)
        first[k] = float(np.var(m) / np.var(y))
    dum = []
    for lab, a, k in (("Regime A: carrier", o["A"], 3), ("Regime B: ACV", o["B"], 3), ("Regime C: loan use", o["D"], 3)):
        m, cnt = np.bincount(a, y, k) / np.bincount(a, minlength=k), np.bincount(a, minlength=k)
        first[lab] = float((cnt * (m - y.mean()) ** 2).sum() / n / np.var(y))
        dum.append((lab, m[a]))         # regime coded by its conditional mean
    cols = [X[k] for k in names] + [d for _, d in dum]
    lab = names + [k for k, _ in dum]
    Z = np.column_stack([(v - v.mean()) / v.std() for v in cols])
    yy = (y - y.mean()) / y.std()
    rxx, rxy = Z.T @ Z / n, Z.T @ yy / n
    beta = np.linalg.solve(rxx, rxy)
    w, v = np.linalg.eigh(rxx)
    lam = (v * np.sqrt(w)) @ v.T
    rel = (lam ** 2) @ (np.linalg.solve(lam, rxy) ** 2)
    ry = np.argsort(np.argsort(y))
    return {k: dict(spearman=float(np.corrcoef(np.argsort(np.argsort(cols[i])), ry)[0, 1]), src2=float(beta[i] ** 2), first=first[k], weight=float(rel[i])) for i, k in enumerate(lab)}, float(rxy @ beta)


_U = None


def _job(k):
    """One light run for the worker pool: ('rep', seed) or ('run', keyword arguments)."""
    return simulate(draws(N, k[1]) if k[0] == "rep" else _U, full=False, **({} if k[0] == "rep" else k[1]))["fv"]


def main():
    global _U
    t0 = time.time()
    U = _U = draws()
    o = simulate(U)
    pool = mp.get_context("fork").Pool(min(4, mp.cpu_count()))   # workers share U read-only
    med_pr = lambda ks: [float(np.median(v)) for v in pool.map(_job, [("run", k) for k in ks], 1)]  # noqa: E731
    ga = {"fv": pool.apply(_job, (("run", {"copula": "gaussian"}),))}
    fv = o["fv"]
    assert all(np.isfinite(o[k]).all() for k in ("fv", "fv_vd", "fv_ex", "irr5", "irr10", "v9_10")), "NaN or inf"
    assert o["spread"].min() >= .035 - 1e-12
    by = [float(np.median(fv[o["A"] == i])) for i in range(3)]
    assert by[2] < by[1] < by[0], f"carrier outcomes out of order: {by}"
    # the option solution must satisfy its own fixed point on every path
    p = fv
    lhs = p * (o["base"] + RSU) + sum(n * np.maximum(p - k, 0) for n, k in OPT + CEO)
    resid = float(np.abs(lhs - np.maximum(o["eq"], 0)).max())
    s = dict(meta=dict(n=N, seed=SEED, nu=NU, P0=P0, price_date=CAL["price"]["date"]), stats=moments(fv), ladder=ladder(fv))
    s["gaussian"] = dict(mean=float(ga["fv"].mean()), median=float(np.median(ga["fv"])), sd=float(ga["fv"].std()), **ladder(ga["fv"], (1, 5, 10, 90, 95, 99)))
    s["convergence"] = {}
    for n in (10_000, 50_000, 100_000, 200_000):
        v = fv[:n]
        s["convergence"][str(n)] = dict(mean=float(v.mean()), median=float(np.median(v)), P10=float(np.percentile(v, 10)), P90=float(np.percentile(v, 90)), mcse=float(v.std(ddof=1) / n ** .5))
    reps = pool.map(_job, [("rep", 1000 + i) for i in range(5)], 1)   # honest error of this sampler: fresh scrambles
    s["replicates"] = dict(n=5, sd_mean=float(np.std([v.mean() for v in reps], ddof=1)), sd_median=float(np.std([np.median(v) for v in reps], ddof=1)))
    sr = stats.spearmanr(np.column_stack([o["x"][k] for k in KEYS])).statistic
    qs = lambda v: {k: float(np.percentile(v, q)) for k, q in (("P5", 5), ("P50", 50), ("P95", 95))}  # noqa: E731
    s["audit"] = dict(eig_R=[float(EIG_R[0]), float(EIG_R[-1])], eig_used=[float(EIG_P[0]), float(EIG_P[-1])], higham_needed=bool(EIG_P[0] <= 1e-8), max_rank_corr_error=float(np.abs(sr - R).max()), option_residual=resid,
                      zero_value_paths=int((fv <= 0).sum()), g_clipped=o["clipped"], tv_share=qs(o["tvshare"]), tv_over_75=float((o["tvshare"] > .75).mean()), ev_ebitda=qs(o["ev_ebitda"]), ev_nopat=qs(o["ev_nopat"]),
                      reinvest=qs(o["reinvest"]), ronic=qs(o["ronic"]), wacc=qs(o["wacc"]), wacc_mean=float(o["wacc"].mean()), spread_min=float(o["spread"].min()), runtime_s=None)
    s["anchors"] = {k: dict(mean=float(o[v].mean()), median=float(np.median(o[v]))) for k, v in (("value_driver", "fv_vd"), ("endogenous_exit", "fv_ex"), ("composite", "fv"))}
    q5 = np.percentile(fv, 5)
    s["decision"] = {"p_fv_gt_p0": float((fv > P0).mean()), "p_fv_gt_1.2p0": float((fv > 1.2 * P0).mean()), "p_irr5_ge_9": float((o["irr5"] >= .09).mean()), "p_irr10_ge_9": float((o["irr10"] >= .09).mean()),
                     "irr5_median": float(np.median(o["irr5"])), "irr10_median": float(np.median(o["irr10"])), "var5": float(q5 / P0 - 1), "cvar5": float(fv[fv <= q5].mean() / P0 - 1), "v9_10_median": float(np.median(o["v9_10"]))}
    s["entry"] = {str(c): dict(ten_year=float(np.percentile(o["v9_10"], 100 - c)), five_year=float(np.percentile(o["v9_5"], 100 - c)), p_fv=float((fv > np.percentile(o["v9_10"], 100 - c)).mean())) for c in (50, 65, 75, 80, 85, 90)}
    s["p_hurdle_at"] = {str(x): float((o["v9_10"] >= x).mean()) for x in (34.14, 27, 25, 23.9, 23.5, 22.5, 20.85)}
    dec, r2 = decompose(o)
    s["variance"], s["r2"] = dec, r2
    AN, BN, CN = ("Clean lap", "Fee pressure", "Second carrier lost"), ("Synergy", "Base", "Failure"), ("Buybacks", "Land or M&A", "Hold, then repay")
    s["regimes"] = {}
    for nm, a in ((AN, o["A"]), (BN, o["B"]), (CN, o["D"])):
        for i, k in enumerate(nm):
            v = fv[a == i]
            s["regimes"][k] = dict(share=float((a == i).mean()), mean=float(v.mean()), median=float(np.median(v)), p_gt=float((v > P0).mean()))
    s["regime_grid"] = {AN[i]: {BN[j]: float(np.median(fv[(o["A"] == i) & (o["B"] == j)])) for j in range(3)} for i in range(3)}
    # ---- CEO option: drag at chosen points of the distribution, and vesting sensitivity
    drag = o["fv_noceo"] - fv
    s["ceo"] = {}
    for k, val in (("P10", np.percentile(fv, 10)), ("P50", np.median(fv)), ("Mean", fv.mean()), ("P90", np.percentile(fv, 90))):
        sh = sum(n * max(0, 1 - K / val) for n, K in CEO)
        w = np.abs(fv - val) < .25
        s["ceo"][k] = dict(value=float(val), net_shares=float(sh), drag=float(drag[w].mean()))
    s["ceo"]["vesting"] = {str(v): float(np.mean(per_share(o["eq"], o["base"], v))) for v in (0.0, .5, .75, 1.0)}
    # ---- operating medians
    s["path"] = {str(y): dict(revenue=float(np.median(o["rev"][:, i])), us_margin=float(np.median(o["seg"][i][4])), ebita=float(np.median(o["ebita"][:, i])), ebita_margin=float(np.median(o["ebita"][:, i] / o["rev"][:, i])),
                              us_ins=float(np.median(o["seg"][i][0])), us_non=float(np.median(o["seg"][i][1])), acv=float(np.median(o["seg"][i][2])), intl=float(np.median(o["seg"][i][3])), fcff=float(np.median(o["fcff"][:, i]) / (.75 if i == 0 else 1))) for i, y in enumerate(YRS)}
    # ---- sensitivities, same random numbers
    runs = {
        "Brief's priors exactly as given (US margin 35.5%, credit loss 1.8%)": dict(priors=LOCKED),
        "10-year Treasury centred on today's 5.02%, not 4.75%": dict(priors={"rf_rate": ("normal", .0502, .0065, .03, .065)}),
        "Beta 0.66 (measured over 2 years, shrunk toward 1, re-levered) instead of 1.0": dict(c={"beta": .66}),
        "Beta 0.90 instead of 1.0": dict(c={"beta": .90}),
        "Every discount rate set to your 9% hurdle": dict(c={"fix_wacc": .09}),
        "FY2036 sale at 13.7x EBITDA, the 10-year low": dict(c={"force_exit": 13.7}),
        "Tax rate 21% flat": dict(c={"tax": (.21, .21)}),
        "Growth capex never fades": dict(c={"fade_capex": False}),
        "No bad carrier or ACV outcomes": dict(c={"regimes": False}),
        "Share count at the 10-Q cover (872.26M)": dict(c={"sh": (872.262, 872.262)}),
        "Leases left in operating cost, not in the bridge": dict(c={"leases": 0.0, "lease_i": 0.0}),
        "Terminal return on new capital 14% flat": dict(c={"ronic": (.14001, .00001, .14, .1401)}),
    }
    S = dict(zip(runs, pool.map(_job, [("run", k) for k in runs.values()], 1)))
    s["sensitivity"] = {k: dict(median=float(np.median(v)), mean=float(v.mean()), d_median=float(np.median(v) - np.median(fv)), p_gt=float((v > P0).mean())) for k, v in S.items()}
    s["bridge3"] = bridge3(med_pr, fv)
    pool.close()
    s["triggers"] = triggers(o)
    lo, hi = 5.0, 40.0                  # the FY2036 EV/EBITDA that makes the median path worth today's price
    for _ in range(12):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if np.median(o["equity"](mid * o["eb10"], o["wacc"])[2]) > P0 else (mid, hi)
    s["breakeven_exit"] = (lo + hi) / 2
    dn = o["nopat"][:, 9] - o["nopat"][:, 0]
    s["roniac_fy28_36"] = float(np.median(dn / (o["nopat"][:, :9].sum(1) - o["fcff"][:, 1:9].sum(1) - o["fcff"][:, 0] / .75)))
    s["land"] = {str(a): dict(per_share=21000 * a / 1000 / (868 + 12), below=float((fv < 21000 * a / 1000 / 880).mean())) for a in (250, 400)}
    s["cap"] = dict(bridge=dict(cash=C["cash"], buyback=-C["buyback"], loan_cash=C["loan"], loan_debt=-C["loan"], leases=-C["leases"], excise=-C["excise"], nci=-C["nci"], net=float(o["fixed"])),
                    basic=[float(o["basic"].min()), float(o["basic"].mean()), float(o["basic"].max())], deploy_effect=float((fv - o["fv_nodeploy"]).mean()), carry_mean=float(o["carry"].mean()), ev_mean=float(o["ev"].mean()))
    s["audit"]["runtime_s"] = round(time.time() - t0, 1)
    (ROOT / "outputs/cprt_mc_summary.json").write_text(json.dumps(s, indent=1) + "\n")
    return s


def bridge3(med_pr, fv):
    """Repo 3-year card -> PR #32 10-year DCF -> this engine, one swap at a time."""
    sys.path.insert(0, str(ROOT / "framework-v2/coverage/CPRT"))
    import ic_model as ic
    card = json.loads((ROOT / "framework-v2/coverage/CPRT/fair_value.json").read_text())
    mj = json.loads((ROOT / "framework-v2/coverage/CPRT/model.json").read_text())
    Sx, prob = ic.A["scenarios"], ic.A["prob"]
    ke, w = .1006, ic.wacc()["wacc"]
    med = card["fair_value"]["p50"] if isinstance(card.get("fair_value"), dict) and "p50" in card["fair_value"] else 23.55
    sc = mj["scenarios"].values()
    mult = sum(s["prob"] * s["multiple_y3"] for s in sc) / sum(s["prob"] for s in sc)
    acc = dict(cards_mult=0., stop=0., full=0., us=0., intl=0., acv=0.)
    um36, gc = 0.0, 0.0
    for k, sn in Sx.items():
        rows = ic.project(sn)
        r3 = rows[2]
        pv3 = lambda r: sum(ic.flow(x) / (1 + r) ** ic.t_mid(x["year"]) for x in rows[:3])  # noqa: E731
        t3 = ic.T_END + 2
        acc["cards_mult"] += prob[k] * ic.per_share(pv3(ke) + mult * r3["fcff"] / (1 + ke) ** t3 + ic.NET_CASH)
        vd = r3["nopat"] * (1 + sn["g"]) * (1 - sn["g"] / sn["ronic"]) / (w - sn["g"])
        stop = ic.per_share(pv3(w) + vd / (1 + w) ** (t3 - .5) + ic.NET_CASH)
        full = ic.dcf(sn)["fv"]
        acc["stop"] += prob[k] * stop
        acc["full"] += prob[k] * full
        L = rows[-1]
        um36 += prob[k] * L["us_op"] / L["us_rev"]
        gc += prob[k] * sum(x["capex"] - x["da"] for x in rows[2:5]) / sum(x["rev"] for x in rows[2:5])
        d = {"us": L["us_op"] - r3["us_op"], "intl": L["in_op"] - r3["in_op"], "acv": L["acv_op"] - r3["acv_op"]}
        for j, v in d.items():
            acc[j] += prob[k] * (full - stop) * v / sum(d.values())
    now = float(np.median(fv))
    seq = [("Share count: 865.0M roll-forward, not the 872.3M cover", dict(c={"sh": (872.262, 872.262)})),
           ("10-year Treasury: 4.75% average, not 5.04%", dict(priors={"rf_rate": ("normal", .0504, .0065, .03, .067)})),
           ("Tax: 21-24%, not 21%", dict(c={"tax": (.21, .21)})), ("Leases counted as debt", dict(c={"leases": 0.0, "lease_i": 0.0})),
           ("Loan use: carry cost, and buybacks at $34.14", dict(c={"loan": 0.0})), ("Bad carrier and ACV outcomes", dict(c={"regimes": False})),
           (f"Growth capex: 6.5% of revenue, not {gc:.1%}", dict(priors={"growth_capex_pct": ("beta", gc, .012, 0.0, .09)})),
           (f"US margin: settles lower than PR #32's {um36:.1%}", dict(priors={"us_op_margin": ("beta", um36 + .004, .028, um36 - .09, um36 + .06)}))]
    cc, pp, ks = {}, {}, []
    for _, k in seq:
        cc, pp = {**cc, **k.get("c", {})}, {**pp, **k.get("priors", {})}
        ks.append(dict(c=cc, priors=pp))
    vals = [now] + med_pr(ks)
    steps = [(lab, vals[i] - vals[i + 1]) for i, (lab, _) in enumerate(seq)]
    steps.append(("Growth path and coupled terminal value (remainder)", vals[-1] - acc["full"]))
    return dict(card_median=med, card_multiple=mult, pr_full=acc["full"], to_pr=[("Year-3 cash flow under the 10-year forecast, at the card's own average multiple", acc["cards_mult"] - med), ("Card's exit multiple replaced by steady-state value of FY2029 earnings", acc["stop"] - acc["cards_mult"]),
                ("Years 4-10: US recovery and growth", acc["us"]), ("Years 4-10: international", acc["intl"]), ("Years 4-10: ACV", acc["acv"])], to_mc=steps, mc_median=now, mc_mean=float(fv.mean()))


def triggers(o):
    """What the Q3 FY2027 print would do to the average fair value: regress and bin fair value on simulated prints."""
    rng = np.random.default_rng(SEED)
    fv, n = o["fv"], len(o["fv"])
    unit = o["q3"] + rng.normal(0, .015, n)                    # quarter noise [ASSUMPTION]
    mar = o["m27"] + (o["mstar"] - o["m27"]) * .15 + rng.normal(0, .010, n)
    X = np.column_stack([np.ones(n), unit, mar])
    b = np.linalg.lstsq(X, fv, rcond=None)[0]
    one = {}
    for lab, v, edges in (("units", unit, [-.07, -.05, -.03, -.01, .01, .03, .05]), ("margin", mar, [.33, .34, .35, .36, .37])):
        rows = []
        for a, c_ in zip([-9] + edges, edges + [9]):
            w = (v >= a) & (v < c_)
            if w.sum() > 400:
                rows.append([a, c_, float(w.mean()), float(fv[w].mean() - fv.mean()), *[float((o["A"][w] == i).mean()) for i in range(3)]])
        one[lab] = rows
    joint = {}
    for lab, w in (("good", (unit > .03) & (mar > .36)), ("bad", (unit < -.01) & (mar < .34)), ("very_good", (unit > .04) & (mar > .37)), ("very_bad", (unit < -.03) & (mar < .33))):
        joint[lab] = [float(w.mean()), float(fv[w].mean() - fv.mean())]
    return dict(per_point_units=float(b[1] / 100), per_point_margin=float(b[2] / 100), mean_units=float(unit.mean()), mean_margin=float(mar.mean()), bins=one, joint=joint)


def report(s):
    st_, d, a = s["stats"], s["decision"], s["audit"]
    print(f"CPRT {N:,} paths, seed {SEED}, t copula nu={NU} | P0 ${P0} ({CAL['price']['date']}) | {a['runtime_s']}s")
    print(f"FAIR VALUE median ${st_['median']:.2f}  mean ${st_['mean']:.2f}  mode ${st_['mode']:.2f}  sd {st_['sd']:.2f}  skew {st_['skew']:.2f}  kurt {st_['ex_kurtosis']:.2f}")
    print(f"99% CI mean {st_['ci99_mean'][0]:.2f}-{st_['ci99_mean'][1]:.2f}  median {st_['ci99_median'][0]:.2f}-{st_['ci99_median'][1]:.2f}  MCSE {st_['mcse_mean']:.4f} / {st_['mcse_median']:.4f}  fresh-seed sd {s['replicates']['sd_mean']:.4f} / {s['replicates']['sd_median']:.4f}")
    print("ladder   ", "  ".join(f"{k} {v:.2f}" for k, v in s["ladder"].items()))
    print("gaussian ", "  ".join(f"{k} {v:.2f}" for k, v in s["gaussian"].items()))
    for k, v in s["convergence"].items():
        print(f"  N={int(k):>7,}", "  ".join(f"{x} {y:.3f}" for x, y in v.items()))
    print("decision ", "  ".join(f"{k} {v:.3f}" for k, v in d.items()))
    print("audit    ", "  ".join(f"{k} {v if not isinstance(v, (dict, list)) else [round(x, 3) for x in (v.values() if isinstance(v, dict) else v)]}" for k, v in a.items()))
    print("anchors  ", {k: round(v["median"], 2) for k, v in s["anchors"].items()}, "| breakeven FY36 EV/EBITDA", round(s["breakeven_exit"], 1), "| return on new capital FY28-36", round(s["roniac_fy28_36"], 3))
    print("entry    ", {k: (round(v["ten_year"], 2), round(v["five_year"], 2)) for k, v in s["entry"].items()})
    for k, v in s["regimes"].items():
        print(f"  {k:<20} {v['share']:.0%}  median {v['median']:.2f}  P(>P0) {v['p_gt']:.1%}")
    for k, v in sorted(s["variance"].items(), key=lambda t: -t[1]["weight"])[:10]:
        print(f"  {k:<20}", "  ".join(f"{x} {y:.3f}" for x, y in v.items()))
    for k, v in s["sensitivity"].items():
        print(f"  {k:<70} {v['median']:.2f}  P(>P0) {v['p_gt']:.1%}")
    b = s["bridge3"]
    print("  card", round(b["card_median"], 2), *[f"\n    {v:+.2f} {k}" for k, v in b["to_pr"]], "\n  PR #32", round(b["pr_full"], 2), *[f"\n    {v:+.2f} {k}" for k, v in b["to_mc"]], "\n  median", round(b["mc_median"], 2))
    print("triggers ", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in s["triggers"].items() if k != "bins"})


if __name__ == "__main__":
    summary = main()
    report(summary)
    sys.path.insert(0, str(ROOT / "models"))
    import cprt_mc_memo
    (ROOT / "memos/cprt_mc_200k_fair_value.md").write_text(cprt_mc_memo.render(summary, CAL, C))
