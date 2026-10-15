"""EIKN (Eikon Therapeutics) cash/runway, rNPV, catalyst-scenario and sizing model.

Inputs: Q2-2026 10-Q figures via research notes and LSEG report (2026-10-15).
PoS, peak sales, multiples and scenario probabilities are analyst assumptions.
Run: python3 models/eikn_model.py
"""
import itertools, math
P=7.01; SH=54.165  # basic shares (M), Aug 3 2026 10-Q cover
FD=SH+7.92+0.74     # + options + warrants (treasury method ignored -> conservative)
cash_jun=531.2
print(f"Mkt cap basic ${P*SH:.0f}M | FD ${P*FD:.0f}M")
# ---- cash & runway
for q3 in (70,80,90):
    c=cash_jun-q3; c_oct=c-q3/6
    print(f"Q3 burn {q3}: cash 9/30 ${c:.0f}M ({c/SH:.2f}/sh), ~10/15 ${c_oct:.0f}M, EV ${P*SH-c_oct:.0f}M, quarters left {c/q3:.1f}")
# ---- rNPV: value at approval = mult x peak sales x (1-royalty), discounted at r, x PoS
r=0.12
progs=[ # name, peak $M, years to approval, PoS, royalty burden
 ("EIK1001 1L NSCLC (Ph2)",      2500,4.5,0.10,0.12),
 ("EIK1001 1L melanoma (Ph2/3)", 1200,3.5,0.15,0.12),
 ("EIK1003 PARP1 (Ph1/2)",       1000,5.5,0.06,0.12),
 ("EIK1004 brain-pen PARP1 (Ph1)",800,6.5,0.04,0.12),
 ("EIK1005 WRN (Ph1/2)",         1000,6.5,0.04,0.00),
 ("EIK1006 / ARv7 (early)",       800,7.5,0.03,0.00),
]
def rnpv(mult=3.0,pos_scale=1.0,peak_scale=1.0,show=False):
    tot=0
    for n,pk,y,pos,roy in progs:
        v=mult*pk*peak_scale*(1-roy)/(1+r)**y*min(pos*pos_scale,1)
        tot+=v
        if show: print(f"  {n:32s} peak ${pk:>5}M PoS {pos:>4.0%} -> ${v:5.0f}M")
    return tot
g=rnpv(show=True); print(f"Gross pipeline rNPV ${g:.0f}M")
# expected PV of future opex: base burn $340M/yr; probability program continues decays
def pv_costs(burn=340,years=5,surv=0.80):
    return sum(burn*surv**t/(1+r)**(t+0.5) for t in range(years))
c_oct=531.2-80-13
for burn,surv in ((300,0.75),(340,0.80),(380,0.85)):
    cost=pv_costs(burn,5,surv)
    for mult in (2.5,3.0,4.0):
        eq=rnpv(mult)+c_oct-cost
        print(f"burn {burn} surv {surv} mult {mult}: costs PV ${cost:.0f}M equity ${eq:.0f}M = ${eq/FD:.2f}/FD sh")
# ---- 12-18m catalyst scenarios (subjective probabilities)
sc=[("Bull: randomized/partnered validation",0.20,28.0),
    ("Base: mixed data, dilutive raise",0.45,7.0),
    ("Bear: TLR7/8 thesis fails",0.35,3.5)]
ev=sum(p*v for _,p,v in sc)
print(f"Expected price ${ev:.2f} ({ev/P-1:+.0%}); P(loss)~{0.35+0.45*0.5:.0%}")
lr=sum(p*math.log(v/P) for _,p,v in sc)
print(f"Expected log return {lr:+.2f} (geometric {math.exp(lr)-1:+.0%})")
# Kelly for a single bet with these outcomes (fraction f of wealth)
best=max(((f, sum(p*math.log(1+f*(v/P-1)) for _,p,v in sc)) for f in [i/1000 for i in range(0,1000)]),key=lambda x:x[1])
print(f"Full Kelly f*={best[0]:.1%}; quarter-Kelly {best[0]/4:.1%}")
# sensitivity: shift bull prob to 10%
for pb in (0.10,0.15,0.20,0.25):
    pr=[pb,0.45+(0.20-pb)/2,0.35+(0.20-pb)/2]
    e=sum(p*v for p,(_,_,v) in zip(pr,sc)); 
    k=max(((f, sum(p*math.log(1+f*(v/P-1)) for p,(_,_,v) in zip(pr,sc))) for f in [i/1000 for i in range(0,1000)]),key=lambda x:x[1])[0]
    print(f"P(bull)={pb:.0%}: E[price] ${e:.2f} ({e/P-1:+.0%}), full Kelly {k:.1%}")
print(f"Annualized vol from 5.11% daily: {5.11*math.sqrt(252):.0f}%")
