import re, shutil, pathlib
from weby import DOCS, HUBS, SKINS, apply as sitebars
root = pathlib.Path(__file__).parent
src, out = root / 'src', root / 'docs'
out.mkdir(exist_ok=True)
css = (src / 'common.css').read_text() + (src / 'fx.css').read_text()
js = (src / 'common.js').read_text() + (src / 'fx.js').read_text()
SITE = 'https://dv7kjkk6kd-star.github.io/fin-agent/'
DESC = '5 AI finance projektů pro studenta: Earnings Call Analyzer, Portfolio Rebalancer, Fraud Detector, Politici a fondy a Krypto tradeři. Živé grafy, nástroje a prompty.'
FONTS = ('<link rel="preconnect" href="https://api.fontshare.com"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://api.fontshare.com/v2/css?f[]=clash-display@500,600,700&display=swap" rel="stylesheet">'
         '<link href="https://api.fontshare.com/v2/css?f[]=satoshi@400,500,700,900&display=swap" rel="stylesheet">'
         '<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">')
# (soubor, název v liště, číslo, popis pro kartu „Další“)
PAGES = [('index.html', 'Rozcestník', '', 'Zpět na rozcestník všech 5 projektů.'),
         ('earnings.html', 'Earnings Call', '1', 'Ohodnoť tón managementu a zjisti, jestli nervozita předpověděla pád akcie.'),
         ('portfolio.html', 'Portfolio', '2', 'Porovnej váhy s cílem a dostaneš přesné příkazy BUY a SELL.'),
         ('fraud.html', 'Fraud Detector', '3', 'Lupa nad výkazy: Beneish, Altman, Benford a rizikové skóre.'),
         ('copy.html', 'Politici a fondy', '4', 'Vyplatí se kopírovat obchody kongresmanů? Simulace na skutečných datech.'),
         ('traders.html', 'Krypto tradeři', '5', 'Kopírovat krypto tradery jako v aplikaci FOMO? Žebříček a simulace na skutečných účtech.')]
ASSETS = ['icon.svg', 'favicon.png', 'apple-touch-icon.png', 'og.png']
# 5 projektů má kopii i na webu podle tématu (12/2026); build je zapíše do docs/ i do lokálních repozitářů těch webů. Weby na sebe neodkazují.
MOVED = {'earnings.html': '/kvanta/earnings/', 'copy.html': '/kvanta/kopirovani/', 'traders.html': '/kvanta/kopirovani/krypto/',
         'portfolio.html': '/investi-n-stit/rebalancer/', 'fraud.html': '/radce/podvody/'}
TGL = ('<button class="tgl" id="tgl" type="button" aria-pressed="false" aria-label="Přepnout tmavý režim">'
       '<b style="left:12px;top:8px"></b><b style="left:20px;top:20px"></b><b style="left:9px;top:23px"></b><i></i></button>')
# Přestěhované stránky dostanou kabát svého webu: jeho menu, barvy a písma. Vnitřek nástrojů (terminály, grafy) se nemění.
HUBBAR_CSS = (
    '.hubbar{top:12px;margin:12px max(3vw,12px) 0;border-radius:999px;border:1px solid var(--hb-line);background:var(--hb-bg);color:var(--hb-ink);'
    'backdrop-filter:blur(16px) saturate(1.5);-webkit-backdrop-filter:blur(16px) saturate(1.5);box-shadow:0 10px 40px -12px rgba(0,0,0,.4);padding:8px 10px 8px 18px}'
    '.hubbar .brand{font:var(--hb-logo);color:inherit;gap:10px}.hubbar .brand svg{width:30px;height:30px;flex:none}'
    '.hubbar .nav a{color:var(--hb-dim);border-radius:999px}.hubbar .nav a:hover{color:var(--hb-ink);background:rgba(127,127,160,.16)}'
    '.hubbar .nav a[aria-current=page],:root[data-theme=dark] .hubbar .nav a[aria-current=page]{background:var(--hb-acc);color:var(--hb-on);box-shadow:0 0 22px -4px var(--hb-acc)}'
    '.hubbar .menu-btn{background:var(--hb-acc);color:var(--hb-on);border:0}'
    '@media(max-width:1020px){.hubbar{border-radius:24px}}'
    '.subtabs{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;margin:18px auto 0;padding:0 16px}'
    '.subtabs a{text-decoration:none;font-weight:700;padding:10px 18px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink)}'
    '.subtabs a[aria-current=page]{background:var(--navy);color:#fff;border-color:var(--navy)}'
    ':root[data-theme=dark] .subtabs a[aria-current=page]{background:var(--lime);color:var(--navy);border-color:var(--lime)}'
    '.ptitle h1>span:first-child{display:none}')
# Kopírování v Kvantě má dvě záložky
TABS = {'/kvanta/kopirovani/': [('Politici a fondy', '/kvanta/kopirovani/'), ('Krypto tradeři', '/kvanta/kopirovani/krypto/')]}


def hubbar(s, url):
    cur = max((u for _, u in s['nav'] if '#' not in u and url.startswith(u)), key=len, default=None)  # nejdelší shoda, ať nesvítí „Úvod“
    links = ''.join(f'<a href="{u}"{" aria-current=page" if u == cur else ""}>{t}</a>' for t, u in s['nav'])
    return (f'<header class="topbar hubbar"><a class="brand" href="{s["home"]}">{s["logo"]}</a>'
            f'<nav class="nav" id="nav" aria-label="Stránky">{links}</nav><div class="tb-actions">{TGL if s["toggle"] else ""}'
            '<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="Menu">☰</button></div></header>')


def head(title, name):
    intro = ("<script>try{if(!sessionStorage.getItem('introSeen')&&!matchMedia('(prefers-reduced-motion: reduce)').matches)"
             "document.documentElement.classList.add('intro')}catch(e){}</script>") if name == 'index.html' else ''
    return ('<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title}</title><meta name="description" content="{DESC}"><meta name="theme-color" content="#0a1440">'
            f'<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{DESC}">'
            f'<meta property="og:url" content="{SITE}{name}"><meta property="og:image" content="{SITE}og.png">'
            '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
            '<link rel="icon" type="image/png" href="favicon.png"><link rel="icon" type="image/svg+xml" href="icon.svg"><link rel="apple-touch-icon" href="apple-touch-icon.png">'
            "<script>try{const t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}catch(e){}</script>"
            f'{intro}{FONTS}<style>{css}')


def topbar(cur):
    links = ''.join(
        f'<a href="{f}"{" aria-current=page" if f == cur else ""}>{"<b>"+n+"</b>" if n else ""}{t}</a>'
        for f, t, n, _ in PAGES)
    return (f'<header class="topbar"><a class="brand" href="index.html" aria-label="fin-agent – rozcestník">'
            f'<span class="brand-bot"></span>fin-agent</a><nav class="nav" id="nav" aria-label="Projekty">{links}</nav>'
            f'<div class="tb-actions">{TGL}'
            '<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="Menu">☰</button></div></header>')


def nextcard(cur):
    i = [p[0] for p in PAGES].index(cur)
    nf, nt, nn, nd = PAGES[(i + 1) % len(PAGES)]
    pf, pt, _, _ = PAGES[i - 1]
    lab = f'Další: {nn}. projekt' if nn else 'Zpět na začátek'
    return (f'<section class="nextwrap" aria-label="Pokračovat"><a class="next mag" href="{nf}" data-key="next"><span class="dots"></span>'
            f'<small>{lab}</small><b>{nt}</b><p>{nd}</p><span class="arrow" aria-hidden="true">→</span></a>'
            f'<nav class="pager" aria-label="Stránky"><a href="{pf}" data-key="prev" aria-label="Předchozí: {pt}">←</a>'
            f'<a class="home" href="index.html">Stránka <b>{i + 1}</b>&nbsp;z {len(PAGES)}</a>'
            f'<a href="{nf}" aria-label="Další: {nt}">→</a><span><kbd>←</kbd> <kbd>→</kbd> na klávesnici</span></nav></section>')


def render(name, h, hub):
    """hub=None: stránka fin-agentu (lišta a karta Další); jinak kopie v kabátu webu, kde nástroj také bydlí."""
    h = re.sub(r'<!--@HEAD:(.*?)@-->', lambda m: head(m.group(1), name), h)
    if hub:  # kabát webu; bez číslování, karty „Další projekt“ a bez odkazů na jiné weby
        sk, url = SKINS[hub], MOVED[name]
        tabs = next((t for k, t in TABS.items() if url.startswith(k)), None)
        sub = ('<nav class="subtabs" aria-label="Kopírování">' + ''.join(f'<a href="{u}"{" aria-current=page" if u == url else ""}>{t}</a>' for t, u in tabs) + '</nav>') if tabs else ''
        h = h.replace('<!--@TOPBAR@-->', hubbar(sk, url) + sub)
        # vložená do stránky webu (Štít: #rebalancovani) se ukáže bez vlastní lišty a efektů přes celé okno
        embed = ('<script>if(window.self!==window.top)document.documentElement.classList.add("embed")</script>'
                 '<style>html.embed .hubbar,html.embed .subtabs,html.embed #fx,html.embed #glow,html.embed #progress,html.embed .wordmark{display:none!important}'
                 'html.embed body{background:transparent}</style>')
        h = h.replace(FONTS, sk['fonts']).replace('</head>', f'{embed}<style>{HUBBAR_CSS}{sk["css"]}</style></head>', 1)
        theme = f"localStorage.getItem('{sk['key']}')" if sk['key'] else 'null'
        h = h.replace("const t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t",
                      f"document.documentElement.dataset.theme={theme}||'{sk['default']}'")
        h = h.replace('fin-agent — student@mbp', HUBS[hub][1].split(' · ')[1].lower() + ' — student@mbp')
        h = re.sub(r"meta:'projekt \d · ", "meta:'", h)
        h = h.replace(DESC, re.search(r'<title>(.*?)</title>', h).group(1))
        # patička fin-agentu odkazuje na další projekt / rozcestník fin-agentu: na cizím webu ji zkrátíme
        h = re.sub(r'\s*·\s*<a href="[a-z]+\.html">[^<]*</a>(?=</footer>)', '', h)
    else:
        h = h.replace('<!--@TOPBAR@-->', topbar(name))
    h = h.replace('<body>', f'<body data-page="{name[:-5]}">', 1)
    h = h.replace('</main>', ('' if hub else nextcard(name)) + '</main>', 1)
    h = h.replace('</footer>', f'<div class="wordmark springy" aria-hidden="true">{SKINS[hub]["word"] if hub else "fin-agent"}</div></footer>', 1)
    h = h.replace('/*@JS@*/', (js.replace("localStorage.setItem('theme'", f"localStorage.setItem('{SKINS[hub]['key']}'") if hub and SKINS[hub]['key'] else js)
                  + "\n$$('.brand-bot').forEach(n=>n.innerHTML=robotSVG());\n")
    if '/*@DATA@*/' in h:
        h = h.replace('/*@DATA@*/', open(root / 'data' / 'data.json').read().replace('</', '<\\/'))
    if '/*@TRADERS@*/' in h:
        h = h.replace('/*@TRADERS@*/', open(root / 'data' / 'traders.json').read().replace('</', '<\\/'))
    assert '/*@' not in h and '<!--@' not in h, name
    if hub:  # ikony z fin-agentu; odkazy na jiné weby nesmí zůstat
        for a in ASSETS:
            h = h.replace(f'"{a}"', '"/fin-agent/' + a + '"')
        h = h.replace('fin-agent v2.0.0', HUBS[hub][1].split(' · ')[1].lower())
        bad = [u for u in re.findall(r'<a [^>]*href="(/[^"]*)"', h) if not u.startswith(hub)]
        assert not bad, (name, bad)
    else:
        bad = re.findall(r'href="/(?:kvanta|investi-n-stit|radce)/', h)
        assert not bad, (name, bad)
    return h


for f in src.glob('*.src.html'):
    name = f.name.replace('.src', '')
    h = f.read_text()
    (out / name).write_text(render(name, h, None))  # každý projekt bydlí i ve fin-agentu, ať se z něj nepřeskakuje jinam
    print('built', name)
    hub = next((k for k in HUBS if MOVED.get(name, '').startswith(k)), None)
    if hub:  # kopie na webu tématu (Kvanta, Štít, Rádce)
        dst = HUBS[hub][0] / MOVED[name][len(hub):] / 'index.html'
        if dst.parent.parent.exists():
            dst.parent.mkdir(exist_ok=True)
            dst.write_text(render(name, h, hub))
            print('  ->', dst)
for a in ASSETS:
    if (src / 'static' / a).exists():
        shutil.copy(src / 'static' / a, out / a)

sitebars()  # pruh webu nad velkými aplikacemi (weby.py)
