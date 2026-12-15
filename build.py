import re, shutil, pathlib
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
# 5 projektů se přestěhovalo na weby podle tématu (12/2026); build je zapíše do jejich lokálních repozitářů
MOVED = {'earnings.html': '/kvanta/earnings/', 'copy.html': '/kvanta/kopirovani/', 'traders.html': '/kvanta/kopirovani/krypto/',
         'portfolio.html': '/investi-n-stit/rebalancer/', 'fraud.html': '/radce/podvody/'}
DOCS = pathlib.Path.home() / 'Documents'
HUBS = {'/kvanta/': (DOCS / 'kvanta', 'Trading · Kvanta'), '/investi-n-stit/': (DOCS / 'GitHub' / 'investi-n-stit', 'Investice · Investiční štít'),
        '/radce/': (DOCS / 'GitHub' / 'radce', 'Podnikání · Rádce')}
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
KV_LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#c8ff3d"/><path d="M6 22l6-7 5 4 9-11" stroke="#0b1446" '
           'stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>Kvanta')
ST_LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true" style="color:#4F7CFF"><path d="M16 3 5 7v8c0 7 4.6 12 11 14 6.4-2 11-7 11-14V7L16 3Z" fill="currentColor" opacity=".2"/>'
           '<path d="M16 3 5 7v8c0 7 4.6 12 11 14 6.4-2 11-7 11-14V7L16 3Z" fill="none" stroke="currentColor" stroke-width="2"/>'
           '<path d="m10 19 4-5 3 3 5-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>Investiční štít')
RA_LOGO = ('<span style="display:inline-grid;place-items:center;width:38px;height:38px;border-radius:12px;background:linear-gradient(135deg,#6c3cff,#ff4f8b);'
           'color:#fff;font:800 15px var(--sans)">Kč</span>Rádce podnikatele')
SKINS = {
    '/kvanta/': dict(home='/kvanta/', key='kv-theme', default='light', word='KVANTA', logo=KV_LOGO, toggle=True,
        fonts='<link rel="preconnect" href="https://api.fontshare.com"><link href="https://api.fontshare.com/v2/css?f[]=tanker@400&f[]=satoshi@400,500,700,900&display=swap" rel="stylesheet">'
              '<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">',
        nav=[('Robot', '/kvanta/robot/'), ('Laboratoř', '/kvanta/laborator/'), ('Kronos', '/kvanta/kronos/'), ('Kopírovat', '/kvanta/kopirovani/'),
             ('Riziko', '/kvanta/riziko/'), ('Makro', '/kvanta/makro/'), ('Terminál', '/kvanta/terminal/')],
        css=':root{--bg:#fff6e3;--card:#fffdf7;--ink:#12153a;--muted:#5d6185;--soft:#8d90b0;--line:rgba(18,21,58,.12);--navy:#0b1446;--navy2:#16237a;--lime:#c8ff3d;'
            '--blue:#3a6bff;--em:#25e0a4;--coral:#ff5c6c;--s1:#e9fbf2;--s2:#e9edff;--display:"Tanker",Impact,"Arial Narrow",sans-serif;--sans:"Satoshi",system-ui,sans-serif;'
            '--hb-bg:rgba(11,20,70,.86);--hb-ink:#fff;--hb-dim:#dfe4ff;--hb-line:rgba(255,255,255,.12);--hb-acc:#c8ff3d;--hb-on:#0b1446;--hb-logo:400 24px/1 var(--display)}'
            ':root[data-theme=dark]{--bg:#0f1638;--card:#141c47;--ink:#eef0ff;--muted:#a8afd8;--soft:#6f78a8;--line:rgba(238,240,255,.14);--s1:#10284a;--s2:#18235a}'
            'h1,h2,h3,.caption,.ptitle h1,.sec-h h2{font-weight:400;letter-spacing:.01em}.ptitle h1{text-transform:uppercase}'),
    '/investi-n-stit/': dict(home='/investi-n-stit/', key='stit-theme', default='light', word='ŠTÍT', logo=ST_LOGO, toggle=True,
        fonts='<link rel="preconnect" href="https://api.fontshare.com"><link href="https://api.fontshare.com/v2/css?f[]=cabinet-grotesk@700,800&f[]=satoshi@400,500,700&display=swap" rel="stylesheet">'
              '<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">',
        nav=[('Akcie', '/investi-n-stit/#prehled'), ('Portfolio', '/investi-n-stit/#portfolio'),
             ('Riziko portfolia', '/investi-n-stit/riziko-portfolia/'), ('Rebalancování', '/investi-n-stit/rebalancer/'),
             ('Nemovitosti', '/investi-n-stit/#nemovitosti'), ('Auta', '/investi-n-stit/#auta')],
        css=':root{--bg:#FBF7EE;--card:#fff;--ink:#0B1238;--muted:#4B5170;--soft:#7A7F99;--line:rgba(11,18,56,.11);--navy:#0B1238;--blue:#2B4BFF;--em:#0E9F6E;--lime:#7C5CFF;'
            '--s1:#eef1ff;--s2:#f3efff;--display:"Cabinet Grotesk","Satoshi",system-ui,sans-serif;--sans:"Satoshi",system-ui,sans-serif;'
            '--hb-bg:rgba(255,255,255,.82);--hb-ink:#0B1238;--hb-dim:#4B5170;--hb-line:rgba(11,18,56,.11);--hb-acc:#2B4BFF;--hb-on:#fff;--hb-logo:800 19px/1 var(--display)}'
            ':root[data-theme=dark]{--bg:#050816;--card:#0D1433;--ink:#EEF2FF;--muted:#A3AED6;--soft:#6E79A8;--line:rgba(160,180,255,.14);--blue:#4F7CFF;--em:#2EE6A6;--lime:#7C5CFF;'
            '--s1:#0A1030;--s2:#111A40;--hb-bg:rgba(13,20,51,.82);--hb-ink:#EEF2FF;--hb-dim:#A3AED6;--hb-line:rgba(160,180,255,.14);--hb-acc:#4F7CFF}'
            ':root[data-theme=dark] .subtabs a[aria-current=page]{color:#fff}'),
    '/radce/': dict(home='/radce/', key=None, default='light', word='RÁDCE', logo=RA_LOGO, toggle=False,
        fonts='<link rel="preconnect" href="https://api.fontshare.com"><link href="https://api.fontshare.com/v2/css?f[]=general-sans@500,600,700&f[]=satoshi@400,500,700,900&display=swap" rel="stylesheet">'
              '<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">',
        nav=[('Úvod', '/radce/'), ('Všechna témata', '/radce/#vse'), ('Detektor podvodů', '/radce/podvody/'), ('E-shop', '/radce/eshop/')],
        css=':root{--bg:#fff9f1;--card:#fff;--ink:#1e1b3a;--muted:#5b5876;--soft:#8d89a6;--line:#f0e2d0;--navy:#1e1b3a;--blue:#6c3cff;--em:#12a26b;--lime:#6c3cff;'
            '--s1:#efe8ff;--s2:#fff4e6;--display:"General Sans","Satoshi",system-ui,sans-serif;--sans:"Satoshi",system-ui,sans-serif;'
            '--hb-bg:rgba(255,255,255,.86);--hb-ink:#1e1b3a;--hb-dim:#5b5876;--hb-line:#f0e2d0;--hb-acc:#6c3cff;--hb-on:#fff;--hb-logo:700 18px/1 var(--display)}'),
}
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


for f in src.glob('*.src.html'):
    name = f.name.replace('.src', '')
    h = f.read_text()
    h = re.sub(r'<!--@HEAD:(.*?)@-->', lambda m: head(m.group(1), name), h)
    hub = next((k for k in HUBS if MOVED.get(name, '').startswith(k)), None)
    if hub:  # kabát webu, kde stránka bydlí; bez číslování a karty „Další projekt“ z fin-agentu
        sk, url = SKINS[hub], MOVED[name]
        tabs = next((t for k, t in TABS.items() if url.startswith(k)), None)
        sub = ('<nav class="subtabs" aria-label="Kopírování">' + ''.join(f'<a href="{u}"{" aria-current=page" if u == url else ""}>{t}</a>' for t, u in tabs) + '</nav>') if tabs else ''
        h = h.replace('<!--@TOPBAR@-->', hubbar(sk, url) + sub)
        h = h.replace(FONTS, sk['fonts']).replace('</head>', f'<style>{HUBBAR_CSS}{sk["css"]}</style></head>', 1)
        theme = f"localStorage.getItem('{sk['key']}')" if sk['key'] else 'null'
        h = h.replace("const t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t",
                      f"document.documentElement.dataset.theme={theme}||'{sk['default']}'")
        h = h.replace('fin-agent — student@mbp', HUBS[hub][1].split(' · ')[1].lower() + ' — student@mbp')
        h = re.sub(r"meta:'projekt \d · ", "meta:'", h)
        h = h.replace(DESC, re.search(r'<title>(.*?)</title>', h).group(1))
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
    for m, u in MOVED.items():
        h = h.replace(f'"{m}"', f'"{u}"')
    if name in MOVED:
        # stránka bydlí na webu svého tématu (kabát toho webu)
        for a in ['index.html'] + ASSETS:
            h = h.replace(f'"{a}"', '"/fin-agent/' + ('' if a == 'index.html' else a) + '"')
        dst = HUBS[hub][0] / MOVED[name][len(hub):] / 'index.html'
        if dst.parent.parent.exists():
            dst.parent.mkdir(exist_ok=True)
            dst.write_text(h.replace('fin-agent v2.0.0', HUBS[hub][1].split(' · ')[1].lower()))
            print('  ->', dst)
        continue  # v docs/ zůstanou jen stránky, které tu opravdu bydlí
    (out / name).write_text(h)
    print('built', name, len(h))
for a in ASSETS:
    if (src / 'static' / a).exists():
        shutil.copy(src / 'static' / a, out / a)

# Velké aplikace s vlastním designem (Kronos, laboratoře, Milion pod tlakem, e-shop) dostanou nahoře tenký pruh svého webu.
# Jejich vlastní menu i vnitřek zůstávají; posouváme jen jejich pevnou horní lištu pod pruh.
SB_CSS = ('#sitebar{position:fixed;top:0;left:0;right:0;z-index:2147482000;height:44px;display:flex;align-items:center;gap:14px;padding:0 max(3vw,12px);'
          'background:var(--hb-bg);color:var(--hb-ink);border-bottom:1px solid var(--hb-line);font:600 14px/1 "Satoshi",system-ui,-apple-system,sans-serif;'
          'backdrop-filter:blur(14px) saturate(1.5);-webkit-backdrop-filter:blur(14px) saturate(1.5);box-sizing:border-box}'
          '#sitebar *{box-sizing:border-box}'
          '#sitebar .sb-logo{display:flex;align-items:center;gap:8px;text-decoration:none;color:inherit;font:var(--hb-logo);white-space:nowrap;flex:none}'
          '#sitebar .sb-logo>svg,#sitebar .sb-logo>span{width:24px!important;height:24px!important;font-size:10px!important;border-radius:7px!important;flex:none}'
          '#sitebar nav{display:flex;gap:2px;margin-left:auto;overflow-x:auto;scrollbar-width:none}#sitebar nav::-webkit-scrollbar{display:none}'
          '#sitebar nav a{color:var(--hb-dim);text-decoration:none;padding:7px 11px;border-radius:999px;white-space:nowrap;font-size:14px}'
          '#sitebar nav a:hover{color:var(--hb-ink)}#sitebar nav a[aria-current=page]{background:var(--hb-acc);color:var(--hb-on)}'
          '@media(max-width:700px){#sitebar .sb-logo b{display:none}}')
SB_LOGO = {'/kvanta/': KV_LOGO.replace('Kvanta', '<b>Kvanta</b>'), '/investi-n-stit/': ST_LOGO.replace('Investiční štít', '<b>Investiční štít</b>'),
           '/radce/': RA_LOGO.replace('Rádce podnikatele', '<b>Rádce podnikatele</b>')}
# složka aplikace: (položka menu, která svítí, CSS pro posun její vlastní lišty)
APPS = {'/kvanta/kronos/': ('/kvanta/kronos/', '.top{top:44px!important}'),
        '/kvanta/trader-lab/': ('/kvanta/laborator/', {'*': '.top{top:44px!important}', 'boti.html': 'body{padding-top:44px}'}),
        '/kvanta/strategy-lab/': ('/kvanta/laborator/', 'body{padding-top:44px}.lapp{min-height:calc(100vh - 44px)}.ltop{top:56px}'
                                  '@media(min-width:901px){.lnav{top:130px;height:calc(100vh - 142px)}}@media(max-width:900px){.ltop{top:52px}}'),
        '/investi-n-stit/riziko-portfolia/': ('/investi-n-stit/riziko-portfolia/', '.top{top:44px!important}.stage{top:150px}'),
        '/radce/eshop/': ('/radce/eshop/', 'body{padding-top:44px}.topbar{top:44px!important}html{scroll-padding-top:116px}'),
        }


def sitebar(hub, cur):
    s = SKINS[hub]
    vars_ = re.search(r'--display:[^;]*;', s['css']).group(0) + re.search(r'--hb-bg:[^}]*', s['css']).group(0)  # barvy a písmo pruhu = horní lišta webu
    vars_ = vars_.replace('"', "'")  # do atributu style="…"
    links = ''.join(f'<a href="{u}"{" aria-current=page" if u == cur else ""}>{t}</a>' for t, u in s['nav'])
    return (f'<!--sitebar--><div id="sitebar" style="{vars_}"><a class="sb-logo" href="{s["home"]}">{SB_LOGO[hub]}</a>'
            f'<nav aria-label="{HUBS[hub][1]}">{links}</nav></div>{s["fonts"]}<!--/sitebar-->')


for app, (cur, extra) in APPS.items():
    hub = next(k for k in HUBS if app.startswith(k))
    folder = HUBS[hub][0] / app[len(hub):]
    for f in folder.rglob('*.html'):
        if {'zdroj', 'kod', 'lab', 'data'} & set(f.relative_to(folder).parts[:-1]):
            continue
        h = f.read_text()
        h = re.sub(r'<!--sitebar-->.*?<!--/sitebar-->|<style id="sb-css">.*?</style>|<a id="hub-back".*?</a>', '', h, flags=re.S)
        css = extra if isinstance(extra, str) else extra.get('*', '') + extra.get(f.name, '')
        h = h.replace('</head>', f'<style id="sb-css">{SB_CSS}{css}</style></head>', 1)
        h = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + sitebar(hub, cur), h, count=1)
        f.write_text(h)
        print('  sitebar ->', f)
