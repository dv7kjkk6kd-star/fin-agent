# Stáhne denní upravené ceny od 2025-12-01 z Yahoo chart JSON pro všechny tickery, které politici v roce 2026 koupili.
# Výstup: data/raw/yahoo.json {SYM: [[YYYY-MM-DD, adjclose], ...]}. Už stažené tickery přeskočí.
import json, pathlib, time, subprocess, datetime, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))  # kvůli python3 -I
raw = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'raw'
from mkdata_pols import POLS
out = raw / 'yahoo.json'
P = json.loads(out.read_text()) if out.exists() else {}
syms = sorted({x['symbol'] for f, *_ in POLS for x in json.load(open(raw / (f + '.json')))['trades']
               if x['symbol'] and x['transaction_type'] == 'BUY' and x['transaction_date'] >= '2026-01-01'})
t0 = int(datetime.datetime(2025, 12, 1).timestamp())
for s in syms:
    if P.get(s): continue
    url = f'https://query1.finance.yahoo.com/v8/finance/chart/{s.replace(".", "-")}?period1={t0}&period2=9999999999&interval=1d'
    try:
        # curl místo urllib: python.org Python na macOS často nemá kořenové certifikáty
        r = json.loads(subprocess.run(['curl', '-sf', '-m', '20', '-A', 'Mozilla/5.0', url], capture_output=True, check=True).stdout)['chart']['result'][0]
        ts, c = r['timestamp'], r['indicators']['adjclose'][0]['adjclose']
        P[s] = [[datetime.datetime.fromtimestamp(a, datetime.timezone.utc).strftime('%Y-%m-%d'), round(b, 4)] for a, b in zip(ts, c) if b]
    except Exception as e:
        P[s] = []  # neznámý / zrušený ticker: v simulaci se přeskočí
        print(s, 'chyba', e)
    time.sleep(0.25)
out.write_text(json.dumps(P, separators=(',', ':')))
print(len(P), 'tickerů,', sum(1 for v in P.values() if v), 's cenami')
