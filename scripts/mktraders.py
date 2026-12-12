"""Stáhne veřejná data traderů z Hyperliquid (bez klíče) a vyrobí data/traders.json pro stránku Copy Traders.

python3 -I scripts/mktraders.py          # stáhne žebříček, vybere tradery, stáhne historii a obchody
python3 -I scripts/mktraders.py --cached # jen přepočítá z data/raw/hl/
"""
import json, re, subprocess, sys, time, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / 'data' / 'raw' / 'hl'
RAW.mkdir(parents=True, exist_ok=True)
API = 'https://api.hyperliquid.xyz/info'
LB = 'https://stats-data.hyperliquid.xyz/Mainnet/leaderboard'
BAD = re.compile(r'@|https?:|\.com|\.io|boob|fuck|sex|porn|dick|shit|cum\b|tits|ass\b', re.I)
TOP, WORST, MIN_AV = 12, 4, 200_000


def curl(url, body=None):
    cmd = ['curl', '-s', '-m', '120', '--retry', '3', url]
    if body is not None:
        cmd += ['-X', 'POST', '-H', 'Content-Type: application/json', '-d', json.dumps(body)]
    return json.loads(subprocess.run(cmd, capture_output=True, check=True).stdout)


def win(row, k):
    return dict(row['windowPerformances'])[k]


def pick():
    rows = [r for r in curl(LB)['leaderboardRows']
            if r.get('displayName') and not BAD.search(r['displayName']) and float(r['accountValue']) >= MIN_AV]
    rows.sort(key=lambda r: -float(win(r, 'month')['pnl']))
    return rows[:TOP] + rows[-WORST:]


def fetch(rows):
    for r in rows:
        a = r['ethAddress']
        pf = dict(curl(API, {'type': 'portfolio', 'user': a}))
        time.sleep(1.1)
        fills = curl(API, {'type': 'userFills', 'user': a})[:400]
        time.sleep(1.1)
        keep = {k: pf[k] for k in ('month', 'allTime')}
        fills = [[f['time'], f['coin'], f['dir'], f['px'], f['sz'], f['closedPnl']] for f in fills]
        (RAW / f'{a}.json').write_text(json.dumps({'name': r['displayName'], 'addr': a, 'pf': keep, 'fills': fills, 'fetched': int(time.time() * 1000)}))
        print('ok', r['displayName'])


def series(h):
    av = dict((t, float(v)) for t, v in h['accountValueHistory'])
    return [[t, round(av.get(t, 0)), round(float(p))] for t, p in h['pnlHistory']]


MIN_STEP_AV = 10_000  # kroky s téměř prázdným účtem (před vkladem, po výběru) by výnos nesmyslně nafoukly


def copy_return(curve):
    """Složený výnos kopie: denní zisk tradera / hodnota účtu den předtím (vklady a výběry do výnosu nevstupují)."""
    g = 1.0
    for (_, av0, p0), (_, _, p1) in zip(curve, curve[1:]):
        if av0 >= MIN_STEP_AV:
            g *= max(0.0, 1 + (p1 - p0) / av0)
    return g - 1


assert abs(copy_return([[0, 1e5, 0], [1, 1.1e5, 1e4], [2, 9.9e4, -1e3]]) - (1.1 * (1 - 11 / 110) - 1)) < 1e-9
assert copy_return([[0, 50, 0], [1, 1e6, 500]]) == 0  # krok z prázdného účtu se nepočítá


def orders(fl):
    """Sloučí dílčí plnění (stejný trh, směr a minuta) do jednoho obchodu: [čas, trh, směr, objem $, zisk $]."""
    out = {}
    for t, coin, d, px, sz, pnl in fl:
        k = (coin, d, int(t) // 60000)
        o = out.setdefault(k, [t, coin, d, 0.0, 0.0])
        o[0] = max(o[0], t)
        o[3] += float(px) * float(sz)
        o[4] += float(pnl)
    return [[o[0], o[1], o[2], round(o[3]), round(o[4])] for o in sorted(out.values(), key=lambda o: -o[0])]


assert orders([[60000, 'BTC', 'Open Long', '10', '1', '0'], [60500, 'BTC', 'Open Long', '10', '2', '0']]) == [[60500, 'BTC', 'Open Long', 30, 0]]


def build():
    out = []
    for f in sorted(RAW.glob('*.json')):
        d = json.loads(f.read_text())
        m, al = series(d['pf']['month']), series(d['pf']['allTime'])
        if len(m) < 3:
            continue
        fl = d['fills']
        coins = {}
        for x in fl:
            coins[x[1]] = coins.get(x[1], 0) + float(x[3]) * float(x[4])
        tot = sum(coins.values()) or 1
        top = sorted(coins.items(), key=lambda c: -c[1])[:4]
        longs = sum(1 for x in fl if 'Long' in x[2])
        out.append({'n': d['name'], 'a': d['addr'], 'av': m[-1][1], 'm': m, 'all': al,
                    'pnl30': m[-1][2] - m[0][2], 'pnlAll': al[-1][2], 'ret30': round(copy_return(m), 4),
                    'nf': len(fl), 'from': fl[-1][0] if fl else None, 'long': round(longs / len(fl), 2) if fl else None,
                    'coins': [[c, round(v / tot, 3)] for c, v in top],
                    'fills': orders(fl)[:30],
                    'fetched': d['fetched']})
    out.sort(key=lambda t: -t['pnl30'])
    asof = datetime.datetime.fromtimestamp(max(t['fetched'] for t in out) / 1000, datetime.timezone.utc).strftime('%Y-%m-%d')
    (ROOT / 'data' / 'traders.json').write_text(json.dumps({'asOf': asof, 't': out}, separators=(',', ':')))
    print('traders', len(out), 'asOf', asof)


if __name__ == '__main__':
    if '--cached' not in sys.argv:
        fetch(pick())
    build()
