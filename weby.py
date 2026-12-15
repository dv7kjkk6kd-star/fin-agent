"""Společný vzhled webů: barvy, loga a menu Kvanty, Štítu a Rádce (SKINS) a tenký pruh s menu webu nad velkými aplikacemi (APPS).

    python3 weby.py                      # vloží pruh do všech aplikací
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



def apply(only=None):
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
