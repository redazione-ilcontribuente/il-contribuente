#!/usr/bin/env python3
"""Testata comune de «Il Contribuente» su tutte le pagine interne (Mario, 26/12/2026).

Uso: python3 strumenti/testata_comune.py pagina.html [altre pagine...]
     python3 strumenti/testata_comune.py --tutte

Mette in cima alla pagina (subito dopo <body>) la stessa testata della prima
pagina: social, «Avvisami ogni mattina», link Edizione di oggi / Archivio /
I fatti della settimana / Approfondimenti fissi, logo e menu delle sezioni.
Il titolo della pagina (h1) resta com'è, sotto la testata. Collega
/assets/stile/testata-comune.css e /assets/stile/testata-comune.js.
Idempotente: se la testata c'è già la riallinea (stesso HTML).
Non tocca: index.html, template.html, rassegne/, spazioPartner/,
petrolioBasilicata/, 404.html, google*.html. Non modificare senza richiesta di Mario.
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(__file__).resolve().parent.parent
TUTTE = ['SuperPotenze/superPower.html', 'conflittiMondo/conflitto.html', 'dazi/dazi1.html',
         'sanzioni/sanzioni1.html', 'immigrazioneEuropa/immigrazione.html', 'glossario/glossario.html',
         'archivio.html', 'redazione.html']
ESCLUSE = ('index.html', 'template.html', '404.html')

SOCIAL = ('<a aria-label="Il Contribuente su Instagram" class="instagram" href="https://www.instagram.com/ilcontribuente.redazioneit?stkn=eHFtZmc5cGo0ZnRk&amp;utm_source=qr" rel="noopener noreferrer" target="_blank" title="Instagram"><svg aria-hidden="true" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" viewBox="0 0 24 24"><rect height="18" rx="5" width="18" x="3" y="3"></rect><circle cx="12" cy="12" r="4"></circle><circle cx="17.5" cy="6.5" fill="currentColor" r="1" stroke="none"></circle></svg></a>'
          '<a aria-label="Il Contribuente su TikTok" href="https://www.tiktok.com/@ilcontribuente_ne" rel="noopener noreferrer" target="_blank" title="TikTok"><svg aria-hidden="true" fill="currentColor" viewBox="0 0 24 24"><path d="M14.6 3c.5 2.1 1.7 3.5 3.9 4.1v3.2c-1.4 0-2.7-.4-3.9-1.1v6.1a5.3 5.3 0 1 1-4.6-5.2v3.3a2.1 2.1 0 1 0 1.4 2V3h3.2z"></path></svg></a>'
          '<a aria-label="Il Contribuente su Facebook" href="https://facebook.com/share/1FB8pWXg2R/?mibextid=wwXIfr" rel="noopener noreferrer" target="_blank" title="Facebook"><svg aria-hidden="true" fill="currentColor" viewBox="0 0 24 24"><path d="M13.5 21v-7h2.4l.4-2.8h-2.8V9.4c0-.8.2-1.4 1.4-1.4h1.5V5.5c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v1.8H8V14h2.2v7h3.3z"></path></svg></a>')
SEZ = [('primo-piano', 'Primo piano'), ('confronto', 'Confronto'), ('estero', "Dall'estero"), ('italia', 'Italia'),
       ('disagio', 'Cronaca dalle città'), ('europa', 'Europa'), ('mondo', 'Mondo'), ('finanza', 'Finanza'),
       ('benessere', 'Benessere'), ('tecnologia', 'Tecnologia'), ('ia', 'IA'), ('buona-notizia', 'La buona notizia')]

TESTATA = ('<!-- testata comune: inizio (Mario, 26/12/2026) -->\n'
           '<header id="ic-top"><div class="ic-in"><div class="ic-bar"><div class="ic-left">'
           f'<div class="ic-social"><span>Seguici su</span>{SOCIAL}</div>'
           '<a class="ic-notify" href="/">🔔 Avvisami ogni mattina</a></div>'
           '<div class="ic-right"><a href="/">Edizione di oggi</a><a href="/archivio.html">Archivio edizioni</a>'
           '<a href="/settimana/fatti.html">I fatti della settimana</a><a href="/#approfondimenti-box">Approfondimenti fissi</a></div></div>'
           '<div class="ic-riga"><span>Rassegna stampa quotidiana</span></div>'
           '<a aria-label="Il Contribuente, prima pagina" class="ic-logo" href="/"><span aria-hidden="true">✎𝔦𝔩<em> ℭ𝔬𝔫𝔱𝔯𝔦𝔟𝔲𝔢𝔫𝔱𝔢</em></span></a>'
           '<div class="ic-sub">Italia, Europa, geopolitica, immigrazione, mercati e benessere — sintesi multi-fonte, con confronto diretto tra testate diverse sugli stessi fatti, senza etichette politiche.</div>'
           '<a class="ic-back" href="/">&larr; Torna a Il Contribuente</a>'
           '</div></header>\n<nav aria-label="Sezioni" id="ic-nav"><div class="ic-nav-in">'
           + ''.join(f'<a href="/#{i}">{n}</a>' for i, n in SEZ) +
           '</div></nav>\n<!-- testata comune: fine -->')
TESTA = ('<link href="/assets/stile/testata-comune.css" id="ic-top-css" rel="stylesheet"/>\n'
         '<script defer id="ic-top-js" src="/assets/stile/testata-comune.js"></script>')


CONDIVIDI = '<link href="/assets/stile/condividi.css" id="condividi-css" rel="stylesheet"/>\n<script defer id="condividi-js" src="/assets/stile/condividi.js"></script>'  # «Condividi» (Mario, 26/12/2026)

PIEDE = ('<!-- piede comune: inizio (Mario, 26/12/2026) -->\n'
         '<div id="ic-foot"><a class="ic-back" href="/">&larr; Torna a Il Contribuente</a></div>\n'
         '<!-- piede comune: fine -->')


def metti_piede(s):
    """Pulsante «Torna a Il Contribuente» in fondo alla pagina, subito prima di </body>."""
    if '<!-- piede comune: inizio' in s:
        return re.sub(r'<!-- piede comune: inizio.*?<!-- piede comune: fine -->', lambda m: PIEDE, s, count=1, flags=re.S)
    i = s.rfind('</body>')
    return s[:i] + PIEDE + '\n' + s[i:]


def solo_piede(path):
    """Solo il pulsante in fondo (Petrolio Basilicata: niente testata, Mario 26/12/2026)."""
    p = ROOT / path
    s = p.read_text(encoding='utf-8')
    if 'id="ic-foot-css"' not in s and 'id="ic-top-css"' not in s:
        s = s.replace('</head>', '<link href="/assets/stile/testata-comune.css" id="ic-foot-css" rel="stylesheet"/>\n</head>', 1)
    if 'id="condividi-js"' not in s:
        s = s.replace('</head>', CONDIVIDI + '\n</head>', 1)
    p.write_text(metti_piede(s), encoding='utf-8')
    print('ok (solo piede)', path)


def applica(path):
    p = ROOT / path
    s = p.read_text(encoding='utf-8')
    if 'id="ic-top-css"' not in s:
        s = s.replace('</head>', TESTA + '\n</head>', 1)
    if 'id="condividi-js"' not in s:
        s = s.replace('</head>', CONDIVIDI + '\n</head>', 1)
    if '<!-- testata comune: inizio' in s:
        s = re.sub(r'<!-- testata comune: inizio.*?<!-- testata comune: fine -->', lambda m: TESTATA, s, count=1, flags=re.S)
    else:
        m = re.search(r'<body\b[^>]*>', s)
        s = s[:m.end()] + '\n' + TESTATA + s[m.end():]
    s = metti_piede(s)
    p.write_text(s, encoding='utf-8')
    # paragrafi brevi e niente ``` negli approfondimenti (Mario, 26/12/2026)
    try:
        import spezza_paragrafi
        if not path.startswith(('archivio', 'redazione')):
            spezza_paragrafi.applica(p)
    except Exception as e:
        print('paragrafi non divisi in', path, e)
    print('ok', path)


if __name__ == '__main__':
    args = sys.argv[1:]
    if args == ['--tutte']:
        args = TUTTE + sorted(str(x.relative_to(ROOT)) for x in (ROOT / 'guerre').glob('*.html')) \
               + sorted(str(x.relative_to(ROOT)) for x in (ROOT / 'settimana').glob('*.html'))
        solo_piede('petrolioBasilicata/petrolio.html')
        for x in sorted((ROOT / 'rassegne').glob('*.html')):
            t = x.read_text(encoding='utf-8')
            if 'id="condividi-js"' not in t and '</head>' in t:
                x.write_text(t.replace('</head>', CONDIVIDI + '\n</head>', 1), encoding='utf-8')
    for a in args:
        if a.endswith(ESCLUSE) and '/' not in a or a.startswith(('rassegne/', 'spazioPartner/', 'petrolioBasilicata/')):
            print('saltata', a); continue
        applica(a)
