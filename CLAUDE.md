# fin-agent – 5 finance projektů


> **Weby na sebe neodkazují (15. 12. 2026):** uživatele mátlo přeskakování mezi weby. Kvanta, Investiční štít, Rádce a fin-agent nemají žádné odkazy na sebe navzájem (žádné „Moje weby“, žádné karty jiných webů). fin-agent má svých 5 projektů zase jako vlastní stránky v docs/; build.py stejné stránky zapisuje i jako kopie do Kvanty, Štítu a Rádce (kabát webu, bez patičky „Další projekt“) a assertem hlídá, že v nich nezůstane odkaz na jiný web. Nové odkazy mezi weby nepřidávej.

> **Přestěhováno 14. 12. 2026:** fin-agent je teď výloha „O mně“. 5 projektových stránek bydlí na webech podle tématu (slovník MOVED v build.py): earnings v kvanta, copy v kvanta/kopirovani (Politici a fondy), traders v kvanta/kopirovani/krypto (Krypto tradeři), portfolio v investi-n-stit/rebalancer, fraud v radce/podvody. python3 build.py je zapíše do lokálních klonů těch repozitářů a od 15. 12. 2026 i do docs/ (fin-agent je má zase jako vlastní stránky). Každá dostane kabát svého webu (SKINS v build.py: menu, barvy, písma), vnitřek nástrojů se nemění; web se servíruje ze složky docs/ (GitHub Pages: main, /docs). Pak commitni a pushni i ty repozitáře.

> **Pruh webu (15. 12. 2026):** E-shop má nahoře tenký pruh s menu svého webu. Kronos, Trader lab a Strategy Lab (od 15. 12. 2026) místo své lišty mají hlavičku Kvanty (logo a menu Kvanty) a pod ní řádek záložek své sekce (Kronos: Přehled, Předpověď, Ty vs Kronos, Realita, Jak to funguje, Návod; Laboratoř: Přehled, Strategy Lab, Trader lab, Boti z videa; záložky má i laborator/). Hlavičku dělá funkce heads() ve weby.py (HEADS, SUBS, značky <!--kvhead--> a <!--kvsub-->). Kronos i Strategy Lab sdílí motiv s Kvantou (localStorage kv-theme). Ve Strategy Labu hlavička při scrollu odjede a přilepená zůstane jeho ovládací lišta; build_sl.py na konci pouští weby.py, takže hlavička přežije nové sestavení. Vkládá ho `fin-agent/weby.py` (slovník APPS, značky <!--sitebar-->), spouští ho fin-agent build.py i buildy Strategy Labu (zdroj/build_sl.py) a e-shopu (zdroj/site/build.py), které teď zapisují rovnou do stránky na webu. Ruční kopírování už není potřeba. Kronos a Trader lab se znovu nesestavují (automatika mění jen data).

> **Vložení (15. 12. 2026):** přenesené stránky (MOVED v build.py) dostávají skript, který při zobrazení v iframe přidá `html.embed` a skryje lištu, záložky a efekty přes celé okno. Štít tak ukazuje rebalancer/ přímo ve své stránce `#rebalancovani`.


Statický web (HTML/CSS/JS bez frameworku a bez npm) pro studenta financí. Vznikl podle Instagram reelu „3 AI finance projekty“ a je publikovaný jako artefakt na claude.ai: https://claude.ai/artifact/LyFpkVLGDUxNTEpEofw81y

Repozitář: https://github.com/dv7kjkk6kd-star/fin-agent (veřejný) (web: https://dv7kjkk6kd-star.github.io/fin-agent/)

Uživatel píše česky, takže odpovídej česky. Text v UI je česky, názvy projektů a finanční termíny jsou anglicky.

## Struktura

```
build.py            sestaví docs/*.html ze src/ (vloží společné CSS/JS, horní lištu a data)
src/common.css      společné styly (okna, terminál, robot, karty s promptem, CV odrážky)
src/common.js       pomocné funkce, pixelový robot (robotSVG, wakeRobots), agentRun, fig(), countUp
src/fx.css, fx.js   vrstva efektů (web-z-inspirace): paleta, písma Fontshare, kurzor, magnet, konfety, tilt, kawai animace, téma, wow pás podstránek
src/static/         ikony a OG obrázek, build je kopíruje do docs/
404.html            stránka 404 pro GitHub Pages
src/index.src.html      rozcestník: terminál s robotem nahoře a 5 klikacích karet
src/earnings.src.html   1. Earnings Call Analyzer
src/portfolio.src.html  2. Portfolio Rebalancer
src/fraud.src.html      3. Fraud Detector
src/copy.src.html       4. Copy Trader (obchody politiků a fondů, data z data/data.json)
src/traders.src.html    5. Copy Traders (krypto tradeři ve stylu appky FOMO, data z data/traders.json)
docs/               hotové stránky, každá je samostatná (vše inline)
data/data.json      kompaktní data pro Copy Trader (vkládá se na místo /*@DATA@*/)
data/raw/           surové odpovědi Alpha Vantage (obchody Kongresu, týdenní ceny, 13F)
scripts/mkdata.py   z data/raw vyrobí data/data.json
scripts/mktraders.py stáhne veřejná data Hyperliquid do data/raw/hl/ a vyrobí data/traders.json (--cached jen přepočítá)
```

## Build a náhled

```
python3 build.py                 # přegeneruje out/
python3 -m http.server -d docs    # náhled na http://localhost:8000
python3 -I scripts/mkdata.py     # po změně data/raw přegeneruje data/data.json
```

Značky v šablonách:
- `<!--@HEAD:Titulek@-->` vloží meta, fonty a společné CSS a otevře `<style>`.
- `<!--@TOPBAR@-->` vloží navigaci.
- `/*@JS@*/` vloží common.js.
- `/*@DATA@*/` vloží data.json.
- `/*@TRADERS@*/` vloží traders.json.

Novou stránku přidáš do seznamu `PAGES` v build.py. Build sám vloží kartu „Další →“, pager a šipky ← →, wordmark do patičky a `data-page` na body (podle něj fx.js kreslí wow pás pod titulkem).

Design (12/2026): krémová #fbf5e6 a navy #0a1440, smaragdová #00c27a, modrá #2f5bff, limetka #c8ff3d, jantar #ffb020. Nadpisy Clash Display, text Satoshi (Fontshare, každé písmo vlastním odkazem, kombinovaný dotaz vrací jiný font), terminály JetBrains Mono. Proměnná `--a` je barva karet, úhel obíhajícího světla je `--ba`.

## Pravidla, která jsme dodržovali

- **Robot je vlastní pixelový design** (oranžový, anténa, azurové oči). Maskota Claude Code nekopírovat.
- **Prompty na stránkách jsou přepsané vlastními slovy** česky se všemi poli z autorova dokumentu. Autorův text nekopírovat doslova.
- **Ukázková data jsou smyšlená a na stránce tak označená:** tickery ALPH–JADE, Halden Group PLC, Company 08–31. Graf Wirecard je ilustrační index.
- **Nevymýšlet výsledky.** CV odrážky se počítají z dat na stránce a vedle nich je upozornění, ať uživatel do CV dává jen vlastní výsledky.
- **Nejde o investiční doporučení.** Žádné provádění obchodů, jen analýza a simulace.
- **Na stránce nic nesmí volat externí API,** protože artefakt na claude.ai to blokuje (CSP). Data se proto vkládají při buildu.
- **Responzivita:** nic nesmí rozšířit obrazovku 360 px, tabulky jsou v `.scroll`. Funguje světlý i tmavý režim (`data-theme`).

## Stav projektů

1. **Earnings:** dashboard CALLSCORE (živý graf, tabulka), slovníkový analyzátor přepisu (skóre, tón, hedge slova, výhled, capex tón, konkrétnost výhledu, Q&A obrana) a report ve stylu Excelu se 4 grafy a regresí (R²).
2. **Portfolio:** parser portfolia zadaného běžnou řečí, editor, PORT terminál, dashboard, terminál REBALANCE s tlačítky BUY a SELL a JSON návrh (obchody, metriky před a po, kontrola omezení). Riziko počítají předpoklady podle třídy aktiv v `CLS` a `corr()`.
3. **Fraud:** graf anomálií (klouzavé z-skóre), účetní kniha s lupou, kterou jde upravovat, Beneish M-Score, Altman Z-Score, DSO, DIO, DPO, akruály, Benford, rizikové skóre 0–100, rozpory mezi MD&A a čísly (pole `RULES`), případ Wirecard a report s pořadím firem.
4. **Copy Trader:** skutečná data z Alpha Vantage ke 27. 11. 2026. Obchody 10 kongresmanů od 6/2025 (seznam v `scripts/mkdata_pols.py`), v simulaci se vybírá, koho kopírovat (nákupy od 1/2026, nákup po zveřejnění, proti SPY). 13F pro NVDA, BE a INTC. Výsledek Pelosi: kopie −21,8 % proti SPY +0,4 %. Greene a Bresnahan v roce 2026 akcie nekupovali, simulace je u nich prázdná.

5. **Copy Traders:** skutečné veřejné účty z Hyperliquid (bez klíče) ke 12. 12. 2026. Bere 12 nejlepších a 4 nejhorší podle zisku za 30 dní, jen účty nad $200 000 a bez vulgárních přezdívek. Výnos kopie je denní zisk dělený hodnotou účtu den předtím, složený za 30 dní. Kroky s účtem pod $10 000 se vynechávají, protože vklady by výnos nafoukly. Proto stránka neukazuje složený výnos za celou dobu. Avatary jsou identikony generované z adresy. Sledování se ukládá do localStorage.

## Data pro Copy Trader

- **Zdroj:** konektor Alpha Vantage (MCP). Použité nástroje jsou CONGRESS_TRADES (bioguide_id v `scripts/mkdata_pols.py`; velké odpovědi vrací `data_url`, který jde stáhnout curlem bez klíče), TIME_SERIES_WEEKLY_ADJUSTED a INSTITUTIONAL_HOLDINGS.
- **Limit:** bezplatný klíč má 25 dotazů denně a nejvýš 1 dotaz za sekundu, takže je potřeba šetřit.
- **Ceny BE** jsou v mkdata.py natvrdo, protože přišly přímo v chatu a ne jako soubor.
- **Ceny ostatních tickerů:** `python3 -I scripts/yahoo_prices.py` stáhne z Yahoo (curlem, Python na Macu nemá certifikáty) do `data/raw/yahoo.json`. Bez ceny je jen USOU.
- **Khanna:** API vrací max. 3000 obchodů, u něj to pokrývá jen 22. 1.–listopad 2026.
- **Crenshaw:** odpověď přišla v chatu, v `crenshaw.json` jsou jen jeho obchody z roku 2026.

## Další kroky (návrhy)

- **Automatická aktualizace dat:** skript, který stáhne nová data přes Alpha Vantage API (klíč v `.env`, necommitovat), spustí mkdata.py a build.py.
- **Publikace:** po změnách znovu publikovat do artefaktu (slug `a1b86bbb-40c3-4155-a69c-bcd58aefbf84`, režim patch, soubory z `docs/`), případně na GitHub Pages.
