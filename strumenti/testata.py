#!/usr/bin/env python3
"""Testata di index.html: data e numero dell'edizione (Mario, 16/12/2026).

Il 16/12/2026 nella testata era rimasta la data del giorno prima. Questo script
scrive da solo le prime due righe della testata partendo da data-edition del <body>:
    <span>Edizione digitale · n. 113</span>
    <span>16 dicembre 2026</span>
Il numero cresce di uno al giorno. La n. 1 è del 26 agosto 2026, primo giorno
online del sito. Per correggere la numerazione si cambia solo PRIMA_EDIZIONE.

Uso: python3 strumenti/testata.py
"""
import re
from datetime import date

PRIMA_EDIZIONE = date(2026, 8, 26)
MESI = ('gennaio febbraio marzo aprile maggio giugno luglio agosto settembre '
        'ottobre novembre dicembre').split()
RIGHE = re.compile(r'(<div class="masthead-top">\s*)<span>Edizione digitale[^<]*</span>\s*<span>[^<]*</span>')


def attesa(s):
    """Le due righe giuste per l'edizione scritta in data-edition."""
    d = date.fromisoformat(re.search(r'<body[^>]*data-edition="(\d{4}-\d{2}-\d{2})"', s).group(1))
    n = (d - PRIMA_EDIZIONE).days + 1
    giorno = '1°' if d.day == 1 else d.day
    return (f'<span>Edizione digitale · n. {n}</span>\n'
            f'<span>{giorno} {MESI[d.month - 1]} {d.year}</span>')


def in_ordine(s):
    m = RIGHE.search(s)
    return bool(m) and m.group(0) == m.group(1) + attesa(s)


if __name__ == '__main__':
    s = open('index.html', encoding='utf-8').read()
    nuovo, n = RIGHE.subn(lambda m: m.group(1) + attesa(s), s, count=1)
    if not n:
        raise SystemExit('ERRORE: righe della testata non trovate in index.html')
    if nuovo != s:
        open('index.html', 'w', encoding='utf-8').write(nuovo)
    print('Testata:', re.sub(r'<[^>]+>', ' ', attesa(s)).split('\n'))
