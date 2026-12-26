#!/usr/bin/env python3
"""Spezza i «muri di testo» delle pagine di approfondimento (Mario, 26/12/2026: «si fa difficoltà
a leggerlo ... che non capiti mai più»).

Ogni <p> (o riquadro <div> senza blocchi dentro) con più di 1.200 caratteri di testo viene diviso
in paragrafi brevi: si va a capo quando una frase comincia con una data («Il 24 dicembre…»,
«Al 21 dicembre…», «Nella notte del…») oppure ogni 3 frasi / circa 550 caratteri.
Non cambia nessuna parola, link o fonte: aggiunge solo gli «a capo». Toglie anche le righe con soli ``` (segni di markdown finiti per sbaglio in pagina).
Lo lancia strumenti/testata_comune.py --tutte (la parte 3, ogni mattina). Idempotente.
Uso: python3 strumenti/spezza_paragrafi.py pagina.html [altre...]
"""
import re, sys
from pathlib import Path

SOGLIA = 1200
DATA = re.compile(r"^(?:(?:Il|Al|Dal|Fino al|Entro il|Tra il|Tra le|Nella notte (?:del|tra il|sul)|Nella notte|Lo stesso giorno|"
                  r"Il giorno dopo|Lunedì|Martedì|Mercoledì|Giovedì|Venerdì|Sabato|Domenica|L['’]|All['’]|Dall['’]|Nell['’]|"
                  r"A fine|A inizio|A metà|Nel|Aggiornamento)\b)")
BLOCCHI = re.compile(r"<(?:p|div|ul|ol|li|table|h[1-6]|section|article|blockquote|figure|br)\b", re.I)


def testo(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h)).strip()


def frasi(inner):
    """Divide l'HTML interno in frasi, solo dove nessun tag inline è aperto."""
    out, start, depth, i = [], 0, 0, 0
    n = len(inner)
    while i < n:
        c = inner[i]
        if c == "<":
            j = inner.find(">", i)
            if j < 0:
                break
            tag = inner[i:j + 1]
            if not tag.endswith("/>") and not re.match(r"<(?:br|img|wbr)\b", tag, re.I):
                depth += -1 if tag.startswith("</") else 1
            i = j + 1
            continue
        if c in ".!?" and depth == 0:
            k = i + 1
            while k < n and inner[k] in "»”\")’'":
                k += 1
            m = re.match(r"\s+", inner[k:])
            if m:
                dopo = inner[k + m.end():k + m.end() + 2]
                if dopo and (dopo[0].isupper() or dopo[0] in "«\"(“" or dopo[0] == "<"):
                    prima = inner[max(0, i - 3):i]
                    if not re.search(r"(?:\b[A-Z]|\bdr|\bSt|\bn|\bart|\bpag|\bvs|\bca)$", prima):
                        out.append(inner[start:k].strip())
                        start = k + m.end()
                        i = start
                        continue
        i += 1
    resto = inner[start:].strip()
    if resto:
        out.append(resto)
    return out


def gruppi(fr):
    g, cur = [], []
    for f in fr:
        t = testo(f)
        if cur and (DATA.match(t) or len(cur) >= 3 or len(testo(" ".join(cur))) > 550):
            g.append(cur)
            cur = []
        cur.append(f)
    if cur:
        g.append(cur)
    return [" ".join(x) for x in g]


def spezza(s):
    cambi = 0

    def p_fix(m):
        nonlocal cambi
        attrs, inner = m.group(1), m.group(2)
        if len(testo(inner)) <= SOGLIA or BLOCCHI.search(inner):
            return m.group(0)
        parti = gruppi(frasi(inner))
        if len(parti) < 2:
            return m.group(0)
        cambi += 1
        altri = re.sub(r'\s+id="[^"]*"', "", attrs)
        return "\n".join(f"<p{attrs if k == 0 else altri}>{x}</p>" for k, x in enumerate(parti))
    s = re.sub(r"<p(\b[^>]*)>((?:(?!</?p\b).)*?)</p>", p_fix, s, flags=re.S)

    def div_fix(m):
        nonlocal cambi
        apre, inner = m.group(1), m.group(2)
        if len(testo(inner)) <= SOGLIA or BLOCCHI.search(inner):
            return m.group(0)
        # tiene in testa un eventuale titolo/numero in <strong> o <span> seguito dal testo
        testa = ""
        mm = re.match(r"\s*((?:<(strong|b|span|h\d)\b[^>]*>.*?</\2>\s*)+)", inner, re.S)
        if mm and len(testo(mm.group(1))) < 120:
            testa, inner = mm.group(1), inner[mm.end():]
        parti = gruppi(frasi(inner))
        if len(parti) < 2:
            return m.group(0)
        cambi += 1
        return apre + testa + "".join(f"<p class=\"pz\">{x}</p>" for x in parti) + "</div>"
    s = re.sub(r"(<div\b[^>]*>)((?:(?!</?div\b).)*?)</div>", div_fix, s, flags=re.S)
    return s, cambi


CSS = ('<style id="spezza-paragrafi">/* paragrafi brevi negli approfondimenti (Mario, 26/12/2026) */'
       'p.pz{margin:0 0 .8em}p.pz:last-child{margin-bottom:0}</style>')


def applica(path):
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    s1 = re.sub(r"^[ \t]*```[ \t]*\n?", "", s, flags=re.M)  # niente ``` (segni di markdown) visibili in pagina
    s1 = re.sub(r"\n?```\s*(?=</html>\s*$)|(?<=</html>)\s*```\s*$", "\n", s1)
    s2, n = spezza(s1)
    if n and 'id="spezza-paragrafi"' not in s2:
        s2 = s2.replace("</head>", CSS + "\n</head>", 1)
    if s2 != s:
        p.write_text(s2, encoding="utf-8")
    return n


if __name__ == "__main__":
    for a in sys.argv[1:]:
        print(a, applica(a), "blocchi divisi")
