import json,csv,io,sys
import pathlib
os_dir=str(pathlib.Path(__file__).resolve().parent.parent/'data'/'raw')+'/'
def load_prices(sym):
    raw=open(os_dir+sym+'.txt').read()
    t=raw.strip()
    if t.startswith('['): t=json.loads(t)[0]['text'].strip()
    rows=[]
    if t.startswith('{'):
        d=json.loads(t)['Weekly Adjusted Time Series']
        rows=[(k,float(v['5. adjusted close'])) for k,v in d.items()]
    else:
        for r in csv.DictReader(io.StringIO(t)): rows.append((r['timestamp'],float(r['adjusted close'])))
    return sorted([r for r in rows if r[0]>='2025-12-01'])
P={s:load_prices(s) for s in ['SPY','NVDA','AMZN','GOOGL','INTC','UBER','VST']}
BE="""2026-11-27 163.02|2026-11-20 142.39|2026-11-13 191.99|2026-11-06 173.24|2026-10-30 203.17|2026-10-23 193.30|2026-10-16 221.31|2026-10-09 280.50|2026-10-02 289.15|2026-09-25 288.70|2026-09-18 265.63|2026-09-11 275.75|2026-09-04 252.87|2026-08-28 210.77|2026-08-21 201.45|2026-08-14 229.94|2026-08-07 219.34|2026-07-31 205.81|2026-07-24 184.89|2026-07-17 214.96|2026-07-10 244.61|2026-07-02 270.89|2026-06-26 252.02|2026-06-18 328.91|2026-06-12 260.22|2026-06-05 263.61|2026-05-29 285.00|2026-05-22 302.49|2026-05-15 275.95|2026-05-08 261.03|2026-05-01 290.52|2026-04-24 231.17|2026-04-17 207.86|2026-04-10 166.70|2026-04-02 135.63|2026-03-27 133.24|2026-03-20 150.12|2026-03-13 154.51|2026-03-06 135.19|2026-02-27 155.67|2026-02-20 147.55|2026-02-13 139.74|2026-02-06 143.03|2026-01-30 151.37|2026-01-23 144.89|2026-01-16 149.50|2026-01-09 134.07|2026-01-02 98.69|2025-12-26 90.18|2025-12-19 88.82|2025-12-12 94.98|2025-12-05 119.18"""
P['BE']=sorted((a,float(b)) for a,b in (x.split() for x in BE.split('|')))
dates=[d for d,_ in P['SPY']]
for s,v in P.items():
    m=dict(v); P[s]=[m.get(d) for d in dates]
    missing=[d for d in dates if d not in m]
    if missing: print(s,'missing',missing[:3],file=sys.stderr)
def atype(x):
    c=x['asset_type_code']
    if c: return c
    n=x['asset_name'].upper()  # OCR záznamy (Khanna) typ nemají
    if n.startswith(('PUT/','CALL/')) or ' CALL ' in n or ' PUT ' in n: return 'OP'
    return 'ST' if x['symbol'] else 'OT'
def trades(f,n):
    d=json.load(open(os_dir+f));out=[]
    for x in d['trades']:
        if x['transaction_date']<n: continue
        out.append([x['symbol'] or '',x['asset_name'][:50],atype(x),x['transaction_type'],x['transaction_date'],x['filed_date'],float(x['amount_min'] or 0),float(x['amount_max'] or 0),x['owner_code']])
    return out
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from mkdata_pols import POLS
pols=[{'k':k,'n':n,'p':p,'s':st,'t':trades(f+'.json','2025-06-01')} for f,k,n,p,st in POLS]
# ceny pro ostatní tickery z Yahoo (scripts/yahoo_prices.py): poslední závěr nejvýš 6 dní před datem týdne
import bisect,datetime as _dt
Y=json.load(open(os_dir+'yahoo.json'))
def wk(rows):
    ds=[r[0] for r in rows];out=[]
    for d in dates:
        i=bisect.bisect_right(ds,d)-1
        ok=i>=0 and (_dt.date.fromisoformat(d)-_dt.date.fromisoformat(ds[i])).days<=6
        out.append(rows[i][1] if ok else None)
    return out
for sym,rows in Y.items():
    if sym not in P and rows: P[sym]=wk(rows)
for sym,v in P.items():  # díra v cenách (svátek, chybějící den): vezmi poslední známou
    for i in range(1,len(v)):
        if v[i] is None and v[i-1] is not None: v[i]=v[i-1]
def inst(f):
    d=json.load(open(os_dir+f));H=d['holdings']
    def r(h): return [h['holder_name'][:40],int(h['shares_held']),int(h['shares_changed']),h['shares_changed_percentage'],h['last_reported']]
    top=[r(h) for h in H[:10]]
    recent=[h for h in H if h['last_reported']>='2026-09-30']
    buy=sorted(recent,key=lambda h:-int(h['shares_changed']))[:8]; sell=sorted(recent,key=lambda h:int(h['shares_changed']))[:6]
    keys=['total_institutional_holders','holders_with_increased_holdings','holders_with_decreased_holdings','holders_with_unchanged_holdings','total_institutional_ownership_percentage','shares_with_increased_holdings','shares_with_decreased_holdings']
    return {'sum':{k:d[k] for k in keys},'top':top,'buy':[r(h) for h in buy],'sell':[r(h) for h in sell]}
I={s:inst(f) for s,f in [('NVDA','nvda_inst.txt'),('BE','be_inst.txt'),('INTC','intc_inst.txt')]}
data={'asof':'2026-11-27','dates':dates,'px':{k:[round(x,2) if x else None for x in v] for k,v in P.items()},'pols':pols,'inst':I}
s=json.dumps(data,separators=(',',':'),ensure_ascii=False);open(pathlib.Path(__file__).resolve().parent.parent/'data'/'data.json','w').write(s);print(len(s),[(x['k'],len(x['t'])) for x in pols],len(P),len(dates))
print(I['NVDA']['buy'][:3]); print(I['BE']['sum'])
