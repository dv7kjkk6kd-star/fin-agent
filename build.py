import re, shutil, pathlib
from weby import apply as sitebars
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
         ('portfolio.html', 'Rebalancer', '2', 'Vlož svoje vlastní portfolio a cílové váhy. Dostaneš přesné příkazy BUY a SELL, jak se k cíli vrátit.'),
         ('fraud.html', 'Fraud Detector', '3', 'Lupa nad výkazy: Beneish, Altman, Benford a rizikové skóre.'),
         ('copy.html', 'Politici a fondy', '4', 'Vyplatí se kopírovat obchody kongresmanů? Simulace na skutečných datech.'),
         ('traders.html', 'Krypto tradeři', '5', 'Kopírovat krypto tradery jako v aplikaci FOMO? Žebříček a simulace na skutečných účtech.')]
ASSETS = ['icon.svg', 'favicon.png', 'apple-touch-icon.png', 'og.png']
TGL = ('<button class="tgl" id="tgl" type="button" aria-pressed="false" aria-label="Přepnout tmavý režim">'
       '<b style="left:12px;top:8px"></b><b style="left:20px;top:20px"></b><b style="left:9px;top:23px"></b><i></i></button>')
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


# 5 projektů bydlí jen tady ve fin-agentu (15. 12. 2026): žádné kopie na jiných webech, žádné odkazy na ně
for f in src.glob('*.src.html'):
    name = f.name.replace('.src', '')
    h = f.read_text()
    h = re.sub(r'<!--@HEAD:(.*?)@-->', lambda m: head(m.group(1), name), h)
    h = h.replace('<!--@TOPBAR@-->', topbar(name))
    h = h.replace('<body>', f'<body data-page="{name[:-5]}">', 1)
    h = h.replace('</main>', nextcard(name) + '</main>', 1)
    h = h.replace('</footer>', '<div class="wordmark springy" aria-hidden="true">fin-agent</div></footer>', 1)
    h = h.replace('/*@JS@*/', js + "\n$$('.brand-bot').forEach(n=>n.innerHTML=robotSVG());\n")
    if '/*@DATA@*/' in h:
        h = h.replace('/*@DATA@*/', open(root / 'data' / 'data.json').read().replace('</', '<\\/'))
    if '/*@TRADERS@*/' in h:
        h = h.replace('/*@TRADERS@*/', open(root / 'data' / 'traders.json').read().replace('</', '<\\/'))
    assert '/*@' not in h and '<!--@' not in h, name
    assert not re.search(r'href="/(?:kvanta|investi-n-stit|radce)/', h), name  # weby na sebe neodkazují
    (out / name).write_text(h)
    print('built', name, len(h))
for a in ASSETS:
    if (src / 'static' / a).exists():
        shutil.copy(src / 'static' / a, out / a)

sitebars()  # pruh webu nad velkými aplikacemi (weby.py)
