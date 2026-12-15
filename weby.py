"""Společný vzhled webů: barvy, loga a menu Kvanty, Štítu a Rádce (SKINS) a tenký pruh s menu webu nad velkými aplikacemi (APPS).

    python3 weby.py                      # vloží hlavičky a pruhy do všech aplikací
    python3 weby.py /kvanta/strategy-lab/ # jen do jedné (volají to buildy aplikací na konci)

Pruh je mezi značkami <!--sitebar--> … <!--/sitebar-->, skript ho jen nahradí, takže se dá pouštět opakovaně.
"""
import re, sys, pathlib

DOCS = pathlib.Path.home() / 'Documents'
HUBS = {'/kvanta/': (DOCS / 'kvanta', 'Trading · Kvanta'), '/investi-n-stit/': (DOCS / 'GitHub' / 'investi-n-stit', 'Investice · Investiční štít'),
        '/radce/': (DOCS / 'GitHub' / 'radce', 'Podnikání · Rádce')}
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
             ('Riziko portfolia', '/investi-n-stit/#riziko'), ('Krize', '/investi-n-stit/#krize'), ('Rebalancování', '/investi-n-stit/#rebalancovani'),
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
APPS = {'/radce/eshop/': ('/radce/eshop/', 'body{padding-top:44px}.topbar{top:44px!important}html{scroll-padding-top:116px}'),
        }


def sitebar(hub, cur):
    s = SKINS[hub]
    vars_ = re.search(r'--display:[^;]*;', s['css']).group(0) + re.search(r'--hb-bg:[^}]*', s['css']).group(0)  # barvy a písmo pruhu = horní lišta webu
    vars_ = vars_.replace('"', "'")  # do atributu style="…"
    links = ''.join(f'<a href="{u}"{" aria-current=page" if u == cur else ""}>{t}</a>' for t, u in s['nav'])
    return (f'<!--sitebar--><div id="sitebar" style="{vars_}"><a class="sb-logo" href="{s["home"]}">{SB_LOGO[hub]}</a>'
            f'<nav aria-label="{HUBS[hub][1]}">{links}</nav></div>{s["fonts"]}<!--/sitebar-->')



# Kronos a Trader lab: místo vlastní lišty (logo a menu aplikace) dostanou hlavičku Kvanty a pod ní řádek záložek své sekce,
# takže vypadají jako stránky Kvanty. Vnitřek a skripty aplikací se nemění. Značky <!--kvhead--> … <!--/kvhead-->.
LAB_TABS = [('Přehled', '/kvanta/laborator/'), ('Strategy Lab', '/kvanta/strategy-lab/'), ('Trader lab', '/kvanta/trader-lab/'),
            ('Boti z videa', '/kvanta/trader-lab/boti.html')]
KRONOS_TABS = [('Přehled', '/kvanta/kronos/'), ('Předpověď', '/kvanta/kronos/predpoved/'), ('Ty vs Kronos', '/kvanta/kronos/hra/'),
               ('Realita', '/kvanta/kronos/realita/'), ('Jak to funguje', '/kvanta/kronos/jak-to-funguje/'), ('Návod', '/kvanta/kronos/navod/')]
# složka: (položka menu, která svítí, záložky, tlačítko motivu, CSS pro odsazení obsahu pod hlavičku)
HEADS = {'/kvanta/kronos/': ('/kvanta/kronos/', KRONOS_TABS, True, 'main>section.first{padding-top:196px}'),
         '/kvanta/trader-lab/': ('/kvanta/laborator/', LAB_TABS, False, 'html{scroll-padding-top:140px}.hero{padding-top:170px!important}'),
         # Strategy Lab má vlastní přilepenou ovládací lištu (Spustit, rychlost, motiv); hlavička Kvanty nad ní při scrollu odjede
         '/kvanta/strategy-lab/': ('/kvanta/laborator/', LAB_TABS, False, '.kvh{position:absolute}body{padding-top:126px}')}
SUBS = {'/kvanta/laborator/': LAB_TABS}  # vlastní stránky Kvanty mají hlavičku, přidá se jen řádek záložek
KVH_CSS = (".kvh{position:fixed;top:12px;left:0;right:0;z-index:1000;pointer-events:none;font-family:'Satoshi',system-ui,sans-serif}"
           ".kvh *{box-sizing:border-box}.kvh-in{width:min(1200px,100% - 32px);margin:0 auto;display:flex;flex-direction:column;align-items:center;gap:8px}"
           ".kvh-bar{pointer-events:auto;position:relative;z-index:2;align-self:stretch;display:flex;align-items:center;gap:14px;padding:8px 8px 8px 18px;border-radius:999px;"
           "background:rgba(11,20,70,.8);backdrop-filter:blur(16px) saturate(1.6);-webkit-backdrop-filter:blur(16px) saturate(1.6);color:#fff;"
           "box-shadow:0 10px 40px -10px rgba(0,0,0,.5);border:1px solid rgba(255,255,255,.12)}"
           ".kvh-logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:#fff;font:400 24px/1 'Tanker',Impact,'Arial Narrow',sans-serif;letter-spacing:.04em}"
           ".kvh-logo svg{width:30px;height:30px}.kvh-nav{display:flex;gap:2px;margin-left:auto}"
           ".kvh-nav a{text-decoration:none;font:700 15px/1.2 'Satoshi',system-ui,sans-serif;padding:9px 14px;border-radius:999px;color:#dfe4ff;transition:color .2s}"
           ".kvh-nav a:hover{color:#fff}.kvh-nav a[aria-current=page]{background:#c8ff3d;color:#0b1446;box-shadow:0 0 24px rgba(200,255,61,.55)}"
           ".kvh-menu{display:none;width:42px;height:42px;border-radius:50%;border:0;background:#c8ff3d;color:#0b1446;font-size:20px;cursor:pointer}"
           ".kvh-sub{pointer-events:auto;position:relative;z-index:1;display:flex;gap:4px;max-width:100%;overflow-x:auto;scrollbar-width:none;padding:5px;border-radius:999px;"
           "background:rgba(11,20,70,.8);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.12)}"
           ".kvh-sub::-webkit-scrollbar{display:none}"
           ".kvh-sub a{flex:none;color:#dfe4ff;text-decoration:none;font:700 13.5px/1.2 'Satoshi',system-ui,sans-serif;padding:7px 13px;border-radius:999px;white-space:nowrap}"
           ".kvh-sub a:hover{color:#fff}.kvh-sub a[aria-current=page]{background:#fff;color:#0b1446}"
           ".top .kvh-sub{margin:8px auto 0;width:max-content}"
           "@media(max-width:860px){.kvh-nav{display:none;position:absolute;top:64px;right:0;flex-direction:column;background:#0b1446;padding:12px;border-radius:20px;min-width:220px}"
           ".kvh-nav.open{display:flex}.kvh-menu{display:block;margin-left:auto}.kvh-bar .theme{margin-left:auto}.kvh-bar .theme+.kvh-menu{margin-left:0}.kvh-sub{align-self:stretch}.top .kvh-sub{width:auto}}")


def subtabs(tabs, here):
    return ('<nav class="kvh-sub" aria-label="Části sekce">' +
            ''.join(f'<a href="{u}"{" aria-current=page" if u == here else ""}>{t}</a>' for t, u in tabs) + '</nav>'
            # na úzkém displeji posune řádek záložek tak, aby byla vidět ta aktuální
            "<script>(function(){var n=document.currentScript.previousElementSibling,c=n.querySelector('[aria-current]');"
            "if(c)n.scrollLeft=c.offsetLeft-(n.clientWidth-c.offsetWidth)/2})()</script>")


def kvhead(cur, tabs, here, theme):
    s = SKINS['/kvanta/']
    links = ''.join(f'<a href="{u}"{" aria-current=page" if u == cur else ""}>{t}</a>' for t, u in s['nav'])
    btn = '<button class="theme" type="button" aria-label="Přepnout motiv">🌙</button>' if theme else ''
    return (f'<!--kvhead--><header class="kvh"><div class="kvh-in"><div class="kvh-bar"><a class="kvh-logo" href="/kvanta/" aria-label="Kvanta, úvod">{KV_LOGO}</a>'
            f'<nav class="kvh-nav" id="kvhNav" aria-label="Trading · Kvanta">{links}</nav>{btn}'
            '<button class="kvh-menu" type="button" aria-expanded="false" aria-controls="kvhNav" aria-label="Menu">☰</button></div>'
            f'{subtabs(tabs, here)}</div></header>'
            "<script>(function(){var b=document.querySelector('.kvh-menu'),n=document.getElementById('kvhNav');"
            "b.onclick=function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'✕':'☰'};"
            "addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open'))b.onclick()})})()</script><!--/kvhead-->")


def url_of(app, folder, f):
    rel = f.relative_to(folder).as_posix()
    return app + (rel[:-len('index.html')] if rel.endswith('index.html') else rel)


def heads(only=None):
    for app, (cur, tabs, theme, css) in HEADS.items():
        if only and not any(app.startswith(o) for o in only):
            continue
        folder = HUBS['/kvanta/'][0] / app[len('/kvanta/'):]
        for f in folder.rglob('*.html'):
            if {'zdroj', 'kod', 'lab', 'data', 'Kronos'} & set(f.relative_to(folder).parts[:-1]):
                continue
            h = f.read_text()
            fonts = re.escape(SKINS['/kvanta/']['fonts'])  # písma hned za stylem hlavičky patří k ní, odstraní se s ním (i staré kopie)
            h = re.sub(r'<!--sitebar-->.*?<!--/sitebar-->|<style id="sb-css">.*?</style>|(?:' + fonts + ')*<style id="kvh-css">.*?</style>(?:' + fonts + ')*', '', h, flags=re.S)
            block = kvhead(cur, tabs, url_of(app, folder, f), theme)
            if '<!--kvhead-->' in h:
                h = re.sub(r'<!--kvhead-->.*?<!--/kvhead-->', lambda m: block, h, count=1, flags=re.S)
            else:
                h, n = re.subn(r'<header class="top">.*?</header>', lambda m: block, h, count=1, flags=re.S)
                if not n:  # aplikace bez vlastní lišty webu (Strategy Lab): hlavička jde hned za <body>
                    h = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + block, h, count=1)
            h = h.replace('</head>', f'<style id="kvh-css">{KVH_CSS}{css}</style>{SKINS["/kvanta/"]["fonts"]}</head>', 1)
            f.write_text(h)
            print('  hlavička ->', f)
    for page, tabs in SUBS.items():
        f = HUBS['/kvanta/'][0] / page[len('/kvanta/'):] / 'index.html'
        h = re.sub(r'<!--kvsub-->.*?<!--/kvsub-->|<style id="kvh-css">.*?</style>', '', f.read_text(), flags=re.S)
        h = h.replace('</div></div></header>', f'</div><!--kvsub-->{subtabs(tabs, page)}<!--/kvsub--></div></header>', 1)
        h = h.replace('</head>', f'<style id="kvh-css">{KVH_CSS}</style></head>', 1)
        f.write_text(h)
        print('  záložky ->', f)


def apply(only=None):
    heads(only)
    for app, (cur, extra) in APPS.items():
        if only and not any(app.startswith(o) for o in only):
            continue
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


if __name__ == '__main__':
    apply(sys.argv[1:] or None)
