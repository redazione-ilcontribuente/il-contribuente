#!/usr/bin/env python3
"""Controllo automatico dei titoli (Mario, 31/12/2026: «non deve mai più succedere»).

Uso: python3 strumenti/controlla_titoli.py index.html
Stampa ogni titolo (h2.section-title, h3, .duel-headline) delle sezioni di notizie
con DEBOLE o OK, e alla fine «OK» oppure «DA RISCRIVERE: N».
Un titolo è DEBOLE se:
 - ha più di 15 parole;
 - nelle prime 5 parole non c'è nessun «colpo»: un numero, una citazione tra «»,
   un verbo d'azione forte;
 - comincia con un verbo o una formula piatta (lancia, rivendica, fissa, resta, ...);
 - comincia con «La tesi:».
«La buona notizia» è esclusa. La parte 3 rilancia lo script finché stampa «OK».
"""
import html
import re
import sys

SEZIONI = ['primo-piano', 'confronto', 'estero', 'italia', 'disagio', 'europa',
           'mondo', 'finanza', 'benessere', 'tecnologia', 'ia']

FORTI = r'''uccid\w*|uccis\w*|bombard\w*|bombe|raid|strage|massacr\w*|crolla\w*|vola\w*|
taglia\w*|tagli|blocca\w*|caccia\w*|smentisc\w*|ammett\w*|sfida\w*|cede\w*|gela\w*|
nega\w*|accusa\w*|minaccia\w*|attacca\w*|colpisc\w*|spara\w*|pestat\w*|arrestat\w*|
condannat\w*|rubat\w*|spariti|esplod\w*|incendi\w*|accoltell\w*|morti|feriti|
sfollati|segreto|segreta|nessun\w*|mai|senza|ma\b|contro|paga\w*|costa\w*|perde\w*|
brucia\w*|affonda\w*|schiera\w*|accende\w*|rompe\w*|chiude\w*|stupidi|truffa\w*'''
FORTI = re.compile(r'\b(' + FORTI.replace('\n', '') + r')\b', re.I)

PIATTI = re.compile(r'^(?:[\w’\' ]{0,25}[,:]\s*)?(lancia|rivendica|fissa|resta|segue|annuncia|'
                    r'prosegue|registra|guadagna|chiede|chiedono|prepara|valuta|discute|'
                    r'presenta|incontra|apre|avvia|punta|parla|torna)\b', re.I)


def testo(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()


def giudica(t):
    parole = t.split()
    motivi = []
    if len(parole) > 15:
        motivi.append('più di 15 parole')
    if t.lower().startswith('la tesi'):
        motivi.append('comincia con «La tesi:»')
    testa = ' '.join(parole[:5])
    colpo = bool(re.search(r'\d', testa) or '«' in testa or FORTI.search(testa))
    if not colpo:
        motivi.append('nessun colpo nelle prime 5 parole (numero, «citazione», verbo forte)')
    if PIATTI.search(t):
        motivi.append('verbo piatto in testa')
    return motivi


def main(path):
    s = open(path, encoding='utf-8').read()
    deboli = 0
    for sec in SEZIONI:
        st = s.find(f'<div class="section" id="{sec}"')
        if st < 0:
            continue
        en = s.find('<div class="section" id=', st + 10)
        b = s[st:en if en > 0 else len(s)]
        titoli = re.findall(r'<h2 class="section-title">(.*?)</h2>|<h3>(.*?)</h3>|'
                            r'class="duel-headline"[^>]*>(.*?)</div>', b, re.S)
        for g in titoli:
            t = testo(''.join(g))
            if not t:
                continue
            m = giudica(t)
            if m:
                deboli += 1
                print(f'DEBOLE [{sec}] {t}\n        → ' + '; '.join(m))
            else:
                print(f'OK     [{sec}] {t}')
    print('OK' if deboli == 0 else f'DA RISCRIVERE: {deboli}')
    return 1 if deboli else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else 'index.html'))
