import math, csv, sys
P=302.75; SH=0.26838; ND=7.67-7.20; F0=8.66-1.28-2.06   # owner FCF FY26: FCF - one-off deferred tax - SBC
def pv(g,F,r,tg=0.03,n=10):
    v=0;f=F
    for t in range(1,n+1): f*=1+g; v+=f/(1+r)**t
    return v+f*(1+tg)/(r-tg)/(1+r)**n
def implied(EV,F,r):
    lo,hi=-0.5,1.0
    for _ in range(200):
        m=(lo+hi)/2; lo,hi=(m,hi) if pv(m,F,r)<EV else (lo,m)
    return m
EV=P*SH+ND
print(f"EV {EV:.2f}B owner FCF {F0:.2f}B yield {F0/EV:.2%} EV/owner {EV/F0:.1f}x")
for r in (0.09,0.10,0.11): print(f"  implied 10y owner-FCF CAGR @r={r:.0%}: {implied(EV,F0,r):.1%}")
# scenarios: g1,g10 (owner FCF growth), exit10, exit30, share chg/yr, prob
S={'Severe bear':(-0.03,-0.03,10,8,-0.01,0.10),
   'Bear':(0.01,0.01,12,10,-0.015,0.20),
   'Base':(0.10,0.06,1/0.06,15,-0.03,0.45),
   'Bull':(0.13,0.08,22,18,-0.035,0.25)}
rows=[];res={}
for k,(g1,g10,x10,x30,sc,p) in S.items():
    f=F0; sh=SH; path=[]
    for t in range(1,31):
        g = g1+(g10-g1)*(t-1)/9 if t<=10 else g10+(0.03-g10)*(t-10)/20 if k!='Severe bear' else g10+(0.0-g10)*(t-10)/20
        f*=1+g
        sh*= 1+(sc if t<=10 else sc/2)
        x = x10*t/10 + (EV/F0)*(1-t/10) if t<=10 else x10+(x30-x10)*(t-10)/20   # multiple glides from today's to exit
        px=(f*x-ND)/sh
        path.append(px); rows.append((k,t,round(f,3),round(x,2),round(sh*1000,1),round(px,2)))
    res[k]=dict(p10=path[9],p30=path[29],p=p,y=path)
print("\nScenario | P10 | IRR10 | P30 | IRR30")
for k,v in res.items():
    print(f"{k:12} ${v['p10']:6.0f} {(v['p10']/P)**0.1-1:+6.1%}  ${v['p30']:7.0f} {(v['p30']/P)**(1/30)-1:+6.1%}")
E10=sum(v['p']*v['p10'] for v in res.values()); G10=math.exp(sum(v['p']*math.log(v['p10']/P) for v in res.values()))
E30=sum(v['p']*v['p30'] for v in res.values())
print(f"Prob-wtd P10 ${E10:.0f} arith {(E10/P)**0.1-1:.1%} geo {G10**0.1-1:.1%}; P30 ${E30:.0f} ({(E30/P)**(1/30)-1:.1%}/yr)")
print(f"Entry for 10% prob-wtd: ${E10/1.1**10:.0f}; for 12%: ${E10/1.12**10:.0f}; trim where exp. return <6%: ${E10/1.06**10:.0f}")
# fair value DCF at 9/10% on base path
def fv(r):
    v=0;f=F0
    for t in range(1,11): f*=1+0.10+(0.06-0.10)*(t-1)/9; v+=f/(1+r)**t
    return (v+f*1.03/(r-0.03)/(1+r)**10-ND)/SH
def fv_w(r):
    tot=0
    for k,(g1,g10,_,_,_,p) in S.items():
        v=0;f=F0
        for t in range(1,11): f*=1+g1+(g10-g1)*(t-1)/9; v+=f/(1+r)**t
        tg=min(0.03,g10) if g10>0 else 0.0
        tot+=p*((v+f*(1+tg)/(r-tg)/(1+r)**10-ND)/SH)
    return tot
print(f"Fair value base DCF: @9% ${fv(0.09):.0f} @10% ${fv(0.10):.0f}; prob-weighted @9% ${fv_w(0.09):.0f} @10% ${fv_w(0.10):.0f}")
RF=1.04**10
kel=max((sum(v['p']*math.log(1+f/1000*((v['p10']/P)-RF)/RF) for v in res.values()),f/1000) for f in range(0,1001))[1]
print(f"Full Kelly {kel:.0%}; quarter {kel/4:.0%}; 7% position severe-bear hit {0.07*(res['Severe bear']['p10']/P-1):.1%}")
for y in (1,2,3,5,10,15,20,25,30): print(y, " ".join(f"{k[:4]}:${res[k]['y'][y-1]:.0f}" for k in res))
with open(sys.argv[1],'w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['scenario','year','owner_fcf_bn','ev_owner_fcf_multiple','shares_mn','price_usd']); w.writerows(rows)
