import math, csv, sys
from math import log
# ---------- Inputs (MetricDuck / SEC XBRL unless labelled) ----------
P0=229.28; SH=24.147                     # $ close 2026-10-09; bn shares 2026-07-26
MCAP=P0*SH
DEBT=33.366; CASH_DEBTSEC=56.586; MKT_EQ=42.783; NONMKT=51.157
EV=MCAP+DEBT-CASH_DEBTSEC-MKT_EQ         # non-marketable stakes excluded (no credit given)
NETCASH=CASH_DEBTSEC+MKT_EQ-DEBT
q_fcf=[22.115,34.904,48.587,21.400]; q_sbc=[1.654,1.633,1.928,2.026]; q_da=[0.614,0.812,0.997,0.846]; q_capex=[1.636,1.284,1.757,2.677]
q_ocf=[23.751,36.188,50.344,24.077]
REV_TTM=302.97; FCF=sum(q_fcf); SBC=sum(q_sbc); DA=sum(q_da); CAPEX=sum(q_capex); OCF=sum(q_ocf)
OWNER=FCF-SBC
print(f"MCAP {MCAP:,.1f}  EV(core) {EV:,.1f}  NetCash(incl mkt eq) {NETCASH:,.1f}")
print(f"TTM FCF {FCF:.2f} SBC {SBC:.2f} ({SBC/REV_TTM:.2%} rev, {SBC/OCF:.2%} OCF) OwnerFCF {OWNER:.2f}  margin {OWNER/REV_TTM:.2%}")
print(f"Maint capex(D&A proxy) {DA:.2f}  Growth capex {CAPEX-DA:.2f}  EV/OwnerFCF {EV/OWNER:.1f}x  OwnerFCF yield {OWNER/EV:.2%}")
# CCC
def ccc(ar,inv,ap,rev,cogs,days):
    dso=ar/rev*days; dio=inv/cogs*days; dpo=ap/cogs*days; return dso,dio,dpo,dso+dio-dpo
for lbl,a in [("FY2024",(9.999,5.282,2.699,60.922,16.621,365)),("FY2025",(23.065,10.080,6.310,130.497,32.639,365)),("FY2026",(38.466,21.403,9.812,215.938,62.475,365)),("Q2FY27",(63.059,31.575,15.059,96.2,96.2*0.25,91))]:
    print(lbl,"DSO %.0f DIO %.0f DPO %.0f CCC %.0f"%ccc(*a))
# ---------- Reverse DCF ----------
def pv(g,base,r,tg,n=10):
    v=0;f=base
    for t in range(1,n+1):
        f*=1+g; v+=f/(1+r)**t
    return v+f*(1+tg)/(r-tg)/(1+r)**n
def solve(base,r,tg):
    lo,hi=-0.5,1.0
    for _ in range(200):
        m=(lo+hi)/2
        lo,hi=(m,hi) if pv(m,base,r,tg)<EV else (lo,m)
    return m
FWD_FCF=432*0.40   # estimate: 4x Q3 guide ($108B) x 40% FCF margin
print("\nReverse DCF implied 10Y FCF CAGR (terminal g=3%)")
for base,lbl in [(OWNER,"TTM owner FCF"),(FWD_FCF,"Fwd run-rate FCF (est.)")]:
    print(lbl, " ".join(f"r={r:.0%}:{solve(base,r,0.03):.2%}" for r in (0.09,0.10,0.11,0.12)))
# ---------- Scenarios ----------
TTM_MULT=43.68   # MetricDuck EV/FCF at 2026-10-09
sc={
 "Bear":dict(rev=[400,320,288]+[None]*7, g=0.03, m10=0.28, x10=TTM_MULT*0.35, sh=0.0,  g30=(0.02,0.02), x30=12, p=0.25),
 "Base":dict(rev=[432], g=0.07, m10=0.38, x10=TTM_MULT*0.50, sh=-0.01, g30=(0.07,0.03), x30=15, p=0.50),
 "Bull":dict(rev=[432], g=0.15, m10=0.45, x10=TTM_MULT*0.70, sh=-0.015,g30=(0.15,0.04), x30=18, p=0.25),
}
M0=0.40; X0=EV/(432*M0)  # forward multiple at t0
rows=[]; res={}
for k,s in sc.items():
    rev=[]; r=None
    for t in range(1,31):
        if t<=len(s['rev']) and s['rev'][t-1] is not None: r=s['rev'][t-1]
        elif t<=10: r=r*(1+s['g'])
        else:
            a,b=s['g30']; gt=a+(b-a)*(t-10)/20; r=r*(1+gt)
        rev.append(r)
    out=[]
    for t in range(1,31):
        m = M0+(s['m10']-M0)*min(t,10)/10
        fcf=rev[t-1]*m
        x = X0+(s['x10']-X0)*t/10 if t<=10 else s['x10']+(s['x30']-s['x10'])*(t-10)/20
        sh=SH*(1+s['sh'])**t
        px=(fcf*x+NETCASH)/sh
        out.append((t,rev[t-1],m,fcf,x,sh,px)); rows.append((k,t,round(rev[t-1],1),round(m,4),round(fcf,1),round(x,2),round(sh,3),round(px,2)))
    p10=out[9][6]; p30=out[29][6]
    res[k]=dict(p10=p10,p30=p30,irr10=(p10/P0)**0.1-1,irr30=(p30/P0)**(1/30)-1,mult10=p10/P0,mult30=p30/P0,fcf10=out[9][3],x10=s['x10'],rev10=out[9][1],p=s['p'],revcagr=(out[9][1]/REV_TTM)**0.1-1,fcfcagr=(out[9][3]/OWNER)**0.1-1)
print(f"\nt0 forward EV/FCF {X0:.1f}x")
for k,v in res.items():
    print(f"{k}: Rev10 {v['rev10']:.0f} (CAGR vs TTM {v['revcagr']:.1%}) FCF10 {v['fcf10']:.0f} (CAGR vs owner {v['fcfcagr']:.1%}) X10 {v['x10']:.1f}x ({v['x10']/TTM_MULT-1:.0%})  P10 ${v['p10']:.0f} IRR10 {v['irr10']:.1%} x{v['mult10']:.2f} | P30 ${v['p30']:.0f} IRR30 {v['irr30']:.1%} x{v['mult30']:.1f}")
E10=sum(v['p']*v['mult10'] for v in res.values()); E30=sum(v['p']*v['mult30'] for v in res.values())
G10=math.exp(sum(v['p']*log(v['mult10']) for v in res.values()))
print(f"Prob-weighted 10Y multiple {E10:.2f}x (arith CAGR {E10**0.1-1:.1%}); geometric (median-like) {G10:.2f}x ({G10**0.1-1:.1%}); 30Y arith {E30:.1f}x")
# entry price for 10% hurdle
for k,v in res.items(): print(f"Entry for 10% IRR10 ({k}): ${v['p10']/1.1**10:.0f}")
EP=sum(v['p']*v['p10'] for v in res.values())
print(f"Prob-weighted P10 ${EP:.0f}; entry for 10%: ${EP/1.1**10:.0f}; for 8%: ${EP/1.08**10:.0f}")
# ---------- Kelly ----------
RF=1.04**10
def growth(f): return sum(v['p']*log(1+f*(v['mult10']-RF)/RF) for v in res.values())
best=max((growth(f/1000),f/1000) for f in range(0,1001))
print(f"\nMulti-outcome Kelly vs 4% rf (10Y): f*={best[1]:.1%}")
# binary collapse: win=prob-weighted up outcomes, loss=bear
up=[v for k,v in res.items() if k!='Bear']; pw=sum(v['p'] for v in up)
b=sum(v['p']*(v['mult10']-RF) for v in up)/pw/RF; lossfrac=(RF-res['Bear']['mult10'])/RF
p=pw;q=1-p
fk=(p*b-q*lossfrac)/(b*lossfrac)
print(f"Binary: p={p:.2f} b={b:.3f} loss={lossfrac:.3f} -> f*={(p*b-q)/b:.1%} (formula, full loss) ; f*(partial loss)={fk:.1%}")
with open(sys.argv[1],'w',newline='') as fh:
    w=csv.writer(fh); w.writerow(["scenario","year","revenue_bn","fcf_margin","fcf_bn","ev_fcf_multiple","shares_bn","price_usd"]); w.writerows(rows)
