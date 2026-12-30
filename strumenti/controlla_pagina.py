#!/usr/bin/env python3
"""Controllo della prima pagina PRIMA di ogni push (Mario, 25/11/2026).

Uso: python3 strumenti/controlla_pagina.py [file.html ...]   (default: index.html)
Esce con codice 1 se la pagina è rotta: in quel caso NON pubblicare.

Controlla:
1. tag HTML bilanciati (nessun </div> in più o in meno);
2. ogni div.section con id sta dentro .main-col (altrimenti Primo piano e
   Confronto si sovrappongono, come il 25/11/2026);
3. una sola nota «Edizione … Orari italiani; eventi soggetti a cambiamenti.»
   (quella del giorno precedente va sostituita, non lasciata).
4. Confronto (Mario, 29/11/2026, «una volta e per sempre»): la prima
   .duel-grid contiene SOLO Prospettiva A e B (.duel-side left/right);
   la terza voce (.duel-side third) sta DA SOLA in una seconda .duel-grid
   con style="grid-template-columns:1fr; …". Se la terza finisce nella
   griglia a 2 colonne resta un grande spazio bianco accanto (29/11/2026).
   Dal 29/11/2026 il CSS .duel-side.third{grid-column:1 / -1;} la mette
   comunque a piena larghezza: la pagina è ROTTA se quella regola manca.
5. Testata di index.html (Mario, 16/12/2026): data e numero dell'edizione
   devono corrispondere a data-edition. Si correggono con strumenti/testata.py.
6. Blocchi fissi di stile (Mario, 28/12/2026, «non deve accadere mai più»):
   <style id="testo-uniforme"> (testo degli articoli tutto della stessa
   grandezza) e <style id="sponsor-mobile"> (sponsor su telefono e tablet)
   devono esserci in index.html IDENTICI a template.html. Se mancano o sono
   diversi la pagina è ROTTA: rimetterli copiandoli da template.html,
   subito prima di <style id="spazio-partner">.
"""
import os
import html
import re
import sys
from html.parser import HTMLParser

from testata import in_ordine

BLOCCHI_FISSI = ('testo-uniforme', 'sponsor-mobile')

VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
        'meta', 'source', 'track', 'wbr', 'param'}


class Check(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errors, self.outside = [], [], []
        self.grids, self.grid_open = [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get('class') or '').split()
        if tag == 'div' and 'section' in cls and a.get('id'):
            if not any('main-col' in (c or '').split() for _, c, _ in self.stack):
                self.outside.append((a['id'], self.getpos()[0]))
        if tag == 'div' and 'duel-grid' in cls:
            rec = {'line': self.getpos()[0], 'style': (a.get('style') or '').replace(' ', ''), 'sides': []}
            self.grids.append(rec)
            self.grid_open.append((len(self.stack), rec))
        if tag == 'div' and 'duel-side' in cls and self.grid_open:
            self.grid_open[-1][1]['sides'].append(' '.join(c for c in cls if c != 'duel-side'))
        if tag not in VOID:
            self.stack.append((tag, a.get('class'), self.getpos()[0]))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        line = self.getpos()[0]
        if not self.stack or self.stack[-1][0] != tag:
            aperto = self.stack[-1] if self.stack else None
            self.errors.append(f'riga {line}: </{tag}> ma era aperto {aperto[0] + " (riga " + str(aperto[2]) + ")" if aperto else "niente"}')
            for i in range(len(self.stack) - 1, -1, -1):
                if self.stack[i][0] == tag:
                    del self.stack[i:]
                    break
        else:
            self.stack.pop()
        while self.grid_open and self.grid_open[-1][0] >= len(self.stack):
            self.grid_open.pop()


def controlla(path):
    s = open(path, encoding='utf-8').read()
    p = Check()
    p.feed(s)
    p.close()
    errs = list(p.errors)
    errs += [f'tag non chiuso: <{t}> riga {l}' for t, _, l in p.stack]
    errs += [f'sezione #{i} (riga {l}) fuori da .main-col' for i, l in p.outside]
    css_ok = re.search(r'\.duel-side\.third\s*\{[^}]*grid-column\s*:\s*1\s*/\s*-1', s) is not None
    if p.grids and not css_ok:
        errs.append('CSS: manca grid-column:1 / -1 in .duel-side.third (terza voce del Confronto a piena larghezza)')
    for g in p.grids:
        if css_ok:
            continue
        sides = g['sides']
        if 'third' in sides:
            if sides != ['third'] or 'grid-template-columns:1fr' not in g['style']:
                errs.append(f'Confronto (riga {g["line"]}): la terza voce deve stare DA SOLA in una seconda .duel-grid '
                            f'con style="grid-template-columns:1fr; border-top:1px solid var(--rule);" — trovato {sides}')
        elif len(sides) > 2:
            errs.append(f'Confronto (riga {g["line"]}): {len(sides)} prospettive nella griglia a 2 colonne {sides}')
    note = re.findall(r'Edizione [^<]{0,60}?Orari italiani; eventi soggetti a cambiamenti', s)
    if path.endswith('index.html') and len(note) > 1:
        errs.append(f'{len(note)} note «Edizione … Orari italiani»: deve essercene una sola -> ' + ' | '.join(note))
    if os.path.normpath(path) == 'index.html' and not in_ordine(s):
        errs.append('testata: data o numero dell\'edizione sbagliati -> lancia: python3 strumenti/testata.py')
    if os.path.normpath(path) == 'index.html' and os.path.exists('template.html'):
        t = open('template.html', encoding='utf-8').read()
        for bid in BLOCCHI_FISSI:
            mi = re.search(r'<style id="' + bid + r'">.*?</style>', s, re.S)
            mt = re.search(r'<style id="' + bid + r'">.*?</style>', t, re.S)
            if mt and not mi:
                errs.append(f'manca <style id="{bid}">: rimettilo copiandolo IDENTICO da template.html, subito prima di <style id="spazio-partner">')
            elif mt and mi and mi.group(0) != mt.group(0):
                errs.append(f'<style id="{bid}"> diverso da template.html: ricopialo IDENTICO da template.html')
    elif os.path.basename(path) == 'template.html':
        for bid in BLOCCHI_FISSI:
            if f'<style id="{bid}">' not in s:
                errs.append(f'template.html: manca <style id="{bid}"> (non va mai tolto)')
    if os.path.normpath(path) == 'index.html':
        errs += titoli_doppi(s)
    return errs


def _pulisci(t):
    t = re.sub(r'<[^>]+>', '', t)
    t = html.unescape(t).replace('\u2019', "'").lower()
    return re.sub(r'[^\w]+', ' ', t).strip()


def titoli_doppi(s):
    """Mario, 30/12/2026 («che non capiti mai più»): il titolo della sezione
    (h2.section-title) non deve mai essere uguale al titolo (h3) di un suo articolo."""
    errs = []
    parti = re.split(r'(?=<div class="section"[^>]*\bid=")', s)
    for parte in parti[1:]:
        m_id = re.match(r'<div class="section"[^>]*\bid="([^"]+)"', parte)
        m_h2 = re.search(r'<h2 class="section-title">(.*?)</h2>', parte, re.S)
        if not m_id or not m_h2:
            continue
        h2 = _pulisci(m_h2.group(1))
        if not h2:
            continue
        for h3 in re.findall(r'<h3[^>]*>(.*?)</h3>', parte, re.S):
            if _pulisci(h3) == h2:
                errs.append(f'sezione #{m_id.group(1)}: il titolo della sezione è UGUALE al titolo dell\'articolo '
                            f'(«{re.sub(r"<[^>]+>", "", m_h2.group(1)).strip()}»): riscrivi l\'h2 con parole diverse '
                            f'che riassumono la sezione, e la sua voce nel ticker')
                break
    return errs


def main():
    files = sys.argv[1:] or ['index.html']
    ko = False
    for f in files:
        errs = controlla(f)
        if errs:
            ko = True
            print(f'ROTTA {f}:')
            for e in errs[:20]:
                print('  -', e)
        else:
            print(f'OK {f}')
    sys.exit(1 if ko else 0)


if __name__ == '__main__':
    main()
