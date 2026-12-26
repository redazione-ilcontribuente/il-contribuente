#!/usr/bin/env python3
"""Nuovo stile quotidiano de «Il Contribuente» (Mario, 26/12/2026).

Uso: python3 strumenti/stile_quotidiano.py index.html [template.html]

Mette (o rimette, se manca) nella prima pagina tutto quello che serve al nuovo
stile, senza toccare le notizie:
  - il blocco CSS <style id="stile-quotidiano"> prima di </head>
    (copiato da strumenti/stile_quotidiano.css);
  - lo script <script id="stile-quotidiano-js"> prima di </body>
    (copiato da strumenti/stile_quotidiano.js);
  - in cima alla testata la barra con i social, «Avvisami ogni mattina»
    e i link Archivio / I fatti della settimana / Approfondimenti fissi;
  - il menu delle sezioni (<nav class="sez-nav">) sotto la testata;
  - il riquadro «Approfondimenti fissi» (id="approfondimenti-box") in cima
    alla colonna delle notizie;
  - il mappamondo dentro la card «Mappa delle notizie», con la Terra di giorno.
Si può rilanciare quante volte si vuole: se un pezzo c'è già non lo duplica,
CSS e script li riallinea sempre ai file in strumenti/.
Non modificare questo script senza una richiesta di Mario.
"""
import re
import sys
import html
from pathlib import Path

DIR = Path(__file__).resolve().parent
CSS = (DIR / 'stile_quotidiano.css').read_text(encoding='utf-8').strip()
JS = (DIR / 'stile_quotidiano.js').read_text(encoding='utf-8').strip()

AP_FALLBACK = [
    ('SuperPotenze/superPower.html', 'Geopolitica', 'Le tre superpotenze: guerre, alleanze e potere nel mondo'),
    ('conflittiMondo/conflitto.html', 'Conflitti nel mondo', 'La mappa interattiva di tutte le guerre attive oggi sul pianeta.'),
    ('guerre/index.html', 'Guerre', 'Palestina-Israele, Russia-Ucraina e altri conflitti, dalle origini a oggi.'),
    ('dazi/dazi1.html', 'Dazi e guerre commerciali', 'La cronologia dei dazi e delle guerre commerciali, aggiornata ogni giorno.'),
    ('sanzioni/sanzioni1.html', 'Sanzioni nel mondo', 'Iran, Russia, Corea del Nord: come funzionano i tre principali regimi sanzionatori attivi.'),
    ('glossario/glossario.html', 'Cosa significa', 'Il piccolo glossario dei termini che tornano ogni giorno nella rassegna.'),
]
MESI = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio',
        'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre']


def testo(frammento):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', frammento)).split())


def blocco_div(s, start):
    """Restituisce la fine (indice dopo </div>) del <div> che comincia a start."""
    depth = 0
    for m in re.finditer(r'<div\b|</div>', s[start:]):
        depth += 1 if m.group(0) != '</div>' else -1
        if depth == 0:
            return start + m.end()
    raise ValueError('div non chiuso')


CONDIVIDI = '<link href="/assets/stile/condividi.css" id="condividi-css" rel="stylesheet"/>\n<script defer id="condividi-js" src="/assets/stile/condividi.js"></script>'


def applica(path):
    s = Path(path).read_text(encoding='utf-8')
    fatto = []

    # 1) CSS e script, sempre riallineati ai file
    nuovo_css = f'<style id="stile-quotidiano">\n{CSS}\n</style>'
    if '<style id="stile-quotidiano">' in s:
        s = re.sub(r'<style id="stile-quotidiano">.*?</style>', lambda m: nuovo_css, s, count=1, flags=re.S)
    else:
        s = s.replace('</head>', nuovo_css + '\n</head>', 1); fatto.append('CSS')
    nuovo_js = f'<script id="stile-quotidiano-js">\n{JS}\n</script>'
    if '<script id="stile-quotidiano-js">' in s:
        s = re.sub(r'<script id="stile-quotidiano-js">.*?</script>', lambda m: nuovo_js, s, count=1, flags=re.S)
    else:
        i = s.rfind('</body>')
        s = s[:i] + nuovo_js + '\n' + s[i:]; fatto.append('script')

    # 1b) «Condividi» sotto ogni articolo (Mario, 26/12/2026)
    if 'id="condividi-js"' not in s:
        s = s.replace('</head>', CONDIVIDI + '\n</head>', 1); fatto.append('Condividi')

    # 2) barra in cima alla testata: social + Avvisami + link
    if 'class="mh-bar"' not in s:
        i = s.find('<div aria-label="Social ufficiali')
        if i < 0:
            i = s.find('class="market-socials"'); i = s.rfind('<div', 0, i) if i > 0 else -1
        links, notify = '', ''
        if i >= 0:
            j = blocco_div(s, i)
            soc = s[i:j]
            links = ''.join(re.findall(r'<a [^>]*class="market-social-link[^"]*"[^>]*>.*?</a>', soc, re.S))
            mm = re.search(r'<a [^>]*id="notifyBtn"[^>]*>.*?</a>', soc, re.S)
            notify = mm.group(0) if mm else ''
            s = s[:i] + s[j:]
        bar = ('<div class="mh-bar"><div class="mh-left"><div class="mh-social"><span>Seguici su</span>'
               f'{links}</div>{notify}</div><div class="mh-right"><a href="archivio.html">Archivio edizioni</a>'
               '<a href="settimana/fatti.html">I fatti della settimana</a>'
               '<a href="#approfondimenti-box">Approfondimenti fissi</a></div></div>')
        s = s.replace('<div class="masthead">', '<div class="masthead">\n' + bar, 1); fatto.append('barra social')

    # 3) menu delle sezioni sotto la testata (preso dall'indice)
    if 'class="sez-nav"' not in s:
        m = re.search(r'<div class="toc-links">(.*?)</div>', s, re.S)
        voci = re.findall(r'<a class="toc-link" href="([^"]+)">(.*?)</a>', m.group(1)) if m else []
        nav = '<nav class="sez-nav" aria-label="Sezioni"><div class="sez-nav-in">' + ''.join(
            f'<a href="{h}">{t.replace("Intelligenza Artificiale", "IA")}</a>' for h, t in voci) + '</div></nav>\n'
        s = s.replace('<div class="ticker-wrap">', nav + '<div class="ticker-wrap">', 1); fatto.append('menu')

    # 4) riquadro «Approfondimenti fissi» in cima alla colonna delle notizie
    if 'id="approfondimenti-box"' not in s:
        sb = re.search(r'<div class="sidebar-kicker">Approfondimenti fissi</div>(.*?)</div>\s*<div class="sidebar-block">', s, re.S)
        voci = re.findall(r'<a class="sidebar-item" href="([^"]+)">\s*<span class="sidebar-item-title">(.*?)</span>\s*<span class="sidebar-item-desc">(.*?)</span>', sb.group(1), re.S) if sb else []
        voci = voci or AP_FALLBACK
        feat = [v for v in voci if 'conflitto' in v[0]] or [AP_FALLBACK[1]]
        feat = feat[0]
        altri = [v for v in voci if v is not feat and v[0] != feat[0]]
        mc = re.search(r'market-card-conflitti.*?<div class="market-value">(.*?)</div><div class="market-delta">(.*?)</div>', s, re.S)
        num, lab = (testo(mc.group(1)), testo(mc.group(2))) if mc else ('', 'conflitti attivi')
        pub = re.search(r'data-published="(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})', s)
        agg = (f'aggiornato alle {int(pub.group(4))}:{pub.group(5)} del {int(pub.group(3))} '
               f'{MESI[int(pub.group(2)) - 1]} {pub.group(1)}') if pub else 'aggiornati ogni mattina'
        lista = ''.join(f'<a class="ap-item" href="{h}"><h4>{t}</h4><p>{d}</p><span class="ap-go">Apri →</span></a>' for h, t, d in altri)
        box = ('<section aria-label="Approfondimenti fissi" class="ap-box" id="approfondimenti-box">'
               f'<div class="ap-head"><span>Approfondimenti fissi</span><em>{agg}</em></div><div class="ap-grid">'
               f'<a class="ap-feat" href="{feat[0]}"><div class="ap-kicker">In primo piano</div><div class="ap-num">{num}</div>'
               f'<div class="ap-num-lab">{lab}</div><h3>{feat[1]}</h3><p>{feat[2]}</p><span class="ap-go">Apri la mappa →</span></a>'
               f'<div class="ap-list">{lista}</div></div></section>\n')
        s = s.replace('<div class="main-col">', '<div class="main-col">\n' + box, 1); fatto.append('approfondimenti')

    # 5) mappamondo dentro la card «Mappa delle notizie», con la Terra di giorno
    g = re.search(r'<div aria-hidden="true" class="masthead-brand-globe" id="geo3dMiniGlobe"></div>', s)
    if g:
        s = s[:g.start()] + s[g.end():]
        s = s.replace('<div class="geo3d-index-head">',
                      '<div class="geo3d-index-head"><div aria-hidden="true" class="geo3d-mini-globe" id="geo3dMiniGlobe"></div>', 1)
        fatto.append('mappamondo')
    if 'window.__GEO3D_DAY' not in s:
        s = s.replace('window.__GEO3D_NIGHT="/assets/globo/terra-notte.jpg";',
                      'window.__GEO3D_NIGHT="/assets/globo/terra-notte.jpg";window.__GEO3D_DAY="/assets/globo/terra-giorno.jpg";', 1)
    s = s.replace("miniGlobe=Globe()(miniHost).width(z).height(z).backgroundColor('rgba(0,0,0,0)').globeImageUrl(window.__GEO3D_NIGHT)",
                  "miniGlobe=Globe()(miniHost).width(z).height(z).backgroundColor('rgba(0,0,0,0)').globeImageUrl(window.__GEO3D_DAY||window.__GEO3D_NIGHT)", 1)

    Path(path).write_text(s, encoding='utf-8')
    print(f'{path}: ' + (', '.join(fatto) + ' aggiunti' if fatto else 'già a posto (CSS e script riallineati)'))


if __name__ == '__main__':
    for p in sys.argv[1:] or ['index.html']:
        applica(p)
