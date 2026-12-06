#!/usr/bin/env python3
"""Foto leggibili da Google (Mario, 06/12/2026).

Uso: python3 strumenti/foto_dirette.py [file.html ...]   (default: index.html)

Google non può aprire gli indirizzi «Special:FilePath» di Wikimedia Commons
(vietati dal robots.txt di Wikimedia), quindi per Google gli articoli
risultano senza foto. Questo script trasforma ogni
    <img src="https://commons.wikimedia.org/wiki/Special:FilePath/<NOME>?width=1280">
nell'indirizzo diretto di upload.wikimedia.org, che Google può leggere,
con la riserva automatica sul vecchio indirizzo:
    src="https://upload.wikimedia.org/wikipedia/commons/thumb/<h0>/<h0h1>/<NOME>/1280px-<NOME>"
    onerror="this.onerror=null;this.src='https://commons.wikimedia.org/wiki/Special:FilePath/<NOME>?width=1280'"
dove h = md5 del nome del file (spazi -> _, prima lettera maiuscola).
Se l'indirizzo diretto non carica, il browser usa da solo quello vecchio:
il lettore vede sempre la foto.

- Solo jpg, jpeg, png, gif, webp (gli altri formati restano come sono).
- Cambia SOLO l'attributo src (e aggiunge onerror) delle <img>: nient'altro.
- Il link «Foto:» alla pagina File: di Commons resta invariato.
- Si può rilanciare quante volte si vuole: le foto già convertite non si toccano.
Stampa quante foto ha convertito per file.
"""
import hashlib
import re
import sys
import urllib.parse

ESTENSIONI = ('.jpg', '.jpeg', '.png', '.gif', '.webp')
IMG = re.compile(r'<img\b[^>]*>', re.I)
SRC = re.compile(r'\bsrc="https://commons\.wikimedia\.org/wiki/Special:FilePath/([^"?]+)(?:\?[^"]*)?"')


def nome_commons(grezzo):
    nome = urllib.parse.unquote(grezzo).replace(' ', '_').strip('_')
    return nome[:1].upper() + nome[1:]


def indirizzi(grezzo):
    nome = nome_commons(grezzo)
    if not nome.lower().endswith(ESTENSIONI):
        return None
    h = hashlib.md5(nome.encode('utf-8')).hexdigest()
    q = urllib.parse.quote(nome, safe="(),-_.")
    diretto = f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/1280px-{q}'
    riserva = f'https://commons.wikimedia.org/wiki/Special:FilePath/{q}?width=1280'
    return diretto, riserva


def converti(html):
    n = 0

    def tag(m):
        nonlocal n
        t = m.group(0)
        if 'upload.wikimedia.org' in t or 'onerror=' in t:
            return t
        s = SRC.search(t)
        if not s:
            return t
        r = indirizzi(s.group(1))
        if not r:
            return t
        diretto, riserva = r
        nuovo = f'src="{diretto}" onerror="this.onerror=null;this.src=\'{riserva}\'"'
        n += 1
        return t[:s.start()] + nuovo + t[s.end():]

    return IMG.sub(tag, html), n


def main(files):
    for f in files:
        s = open(f, encoding='utf-8').read()
        nuovo, n = converti(s)
        if n:
            open(f, 'w', encoding='utf-8').write(nuovo)
        print(f'{f}: {n} foto convertite')


if __name__ == '__main__':
    main(sys.argv[1:] or ['index.html'])
