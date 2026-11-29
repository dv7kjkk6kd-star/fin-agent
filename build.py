import re, pathlib
root = pathlib.Path(__file__).parent
src, out = root / 'src', root / 'out'
out.mkdir(exist_ok=True)
css = (src / 'common.css').read_text()
js = (src / 'common.js').read_text()
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">')
PAGES = [('index.html', 'Rozcestník', ''), ('earnings.html', 'Earnings Call', '1'), ('portfolio.html', 'Portfolio', '2'), ('fraud.html', 'Fraud Detector', '3'), ('copy.html', 'Copy Trader', '4')]

def topbar(cur):
    links = ''.join(
        f'<a href="{f}"{" aria-current=page" if f == cur else ""}>{"<b>"+n+"</b>" if n else ""}{t}</a>'
        for f, t, n in PAGES)
    return (f'<header class="topbar"><a class="brand" href="index.html" aria-label="fin-agent – rozcestník">'
            f'<span class="brand-bot"></span>fin-agent</a><nav class="nav" aria-label="Projekty">{links}</nav></header>')

for f in src.glob('*.src.html'):
    name = f.name.replace('.src', '')
    h = f.read_text()
    h = re.sub(r'<!--@HEAD:(.*?)@-->', lambda m: (
        '<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{m.group(1)}</title>{FONTS}<style>{css}'), h)
    h = h.replace('<!--@TOPBAR@-->', topbar(name))
    h = h.replace('/*@JS@*/', js + "\n$$('.brand-bot').forEach(n=>n.innerHTML=robotSVG());\n")
    if '/*@DATA@*/' in h: h = h.replace('/*@DATA@*/', open(root / 'data' / 'data.json').read().replace('</','<\\/'))
    (out / name).write_text(h)
    print('built', name, len(h))
