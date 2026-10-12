import csv, sqlite3, statistics as st
db=sqlite3.connect('screen.db'); c=db.cursor()
c.execute('drop table if exists raw'); c.execute('create table raw(ticker,sector,price_pdf real,price_md real,pe real,peg real,roe real,pb real,de real,note)')
f=lambda v: float(v) if v not in ('',None) else None
for r in csv.DictReader(open('inputs.csv')):
    c.execute('insert into raw values(?,?,?,?,?,?,?,?,?,?)',(r['ticker'],r['sector'],f(r['price_pdf']),f(r['price_md']),f(r['pe']),f(r['peg']),f(r['roe']),f(r['pb']),f(r['de']),r['note']))
db.commit()
rows=[]
for t,s,pp,pm,pe,peg,roe,pb,de,n in c.execute('select * from raw'):
    eps = pm/pe if pe else None                 # TTM EPS implied by filing data
    pe2 = pp/eps if eps else None               # re-priced at PDF quote
    bvps= pm/pb if pb else None
    pb2 = pp/bvps if bvps else None
    g   = pe/peg if (pe and peg) else None      # EPS growth % embedded in PEG
    peg2= pe2/g if (pe2 and g) else None
    rows.append(dict(t=t,s=s,pe=pe2,peg=peg2,roe=roe,pb=pb2,de=de,g=g,n=n))
c.execute('drop table if exists metrics'); c.execute('create table metrics(ticker,sector,pe,peg,roe,pb,de,eps_growth)')
c.executemany('insert into metrics values(?,?,?,?,?,?,?,?)',[(r['t'],r['s'],r['pe'],r['peg'],r['roe'],r['pb'],r['de'],r['g']) for r in rows]); db.commit()
# sector P/E medians (positive P/E only, full universe)
sec={}
for r in rows:
    if r['pe'] and r['pe']>0: sec.setdefault(r['s'],[]).append(r['pe'])
allpe=st.median([p for v in sec.values() for p in v])
def relpe(r):
    v=sec.get(r['s'],[]); m=st.median(v) if len(v)>=2 else allpe
    return r['pe']/m
surv=[r for r in rows if r['peg'] is not None and r['peg']<=1.5 and r['de'] is not None and 0<=r['de']<=2 and r['roe'] is not None and r['roe']>0 and r['pe'] and r['pe']>0]
print("survivors:",[r['t'] for r in surv])
def z(vals): m=st.mean(vals); s=st.pstdev(vals) or 1; return [(v-m)/s for v in vals]
zp=z([r['peg'] for r in surv]); zr=z([r['roe'] for r in surv]); zq=z([relpe(r) for r in surv])
for r,a,b,q in zip(surv,zp,zr,zq): r['rel']=relpe(r); r['score']=-0.40*a+0.35*b-0.25*q
surv.sort(key=lambda r:-r['score'])
print(f"{'tkr':5} {'PE':>7} {'PEG':>6} {'ROE%':>7} {'PB':>6} {'DE':>5} {'gEPS%':>7} {'relPE':>6} {'score':>6}")
for r in surv: print(f"{r['t']:5} {r['pe']:7.2f} {r['peg']:6.3f} {r['roe']:7.2f} {r['pb']:6.2f} {r['de']:5.2f} {r['g']:7.0f} {r['rel']:6.2f} {r['score']:6.2f}")
