#!/usr/bin/env python3
"""Archivia l'edizione del giorno di Il Contribuente.

Uso (dalla cartella del repo, clonato con almeno 3 giorni di storia):
    python3 strumenti/archivia.py

Archivia l'EDIZIONE DEL GIORNO PRIMA (ultima versione pubblicata, presa da git):
l'edizione di oggi e' gia' in prima pagina, quindi non va nell'archivio.

Fa tre cose:
1. copia l'edizione del giorno prima in rassegne/AAAA-MM-GG.html (link sistemati, titolo,
   descrizione e indirizzo propri per Google);
2. tiene online TUTTE le edizioni dal 25 ottobre 2026 (DATA_INIZIO) in poi: non ne
   cancella piu' nessuna (Mario, 13/12/2026; prima erano le ultime 30). Dal 25/10/2026
   le edizioni hanno solo foto libere: quelle precedenti non vanno nell'archivio;
3. riscrive archivio.html con UNA CARD PER MESE (la piu' recente aperta, le altre si aprono
   al clic con l'elenco dei quotidiani del mese) e la sitemap.xml. Il primo del mese la card
   del mese nuovo nasce da sola con la prima edizione.
Layout, CSS e struttura dell'edizione restano identici.
"""
import datetime, html, os, re, sys

sys.dont_write_bytecode = True

DATA_INIZIO = "2026-10-25"  # prima edizione dell'archivio: da qui solo foto libere (Mario, 13/12/2026)
BASE = "https://ilcontribuente.com/"
MARCATORE = "<!-- ic-archivio -->"
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio",
        "agosto", "settembre", "ottobre", "novembre", "dicembre"]
PAGINE_FISSE = [
    ("", "daily", "1.0"),
    ("settimana/fatti.html", "weekly", "0.8"),
    ("SuperPotenze/superPower.html", "daily", "0.7"),
    ("sanzioni/sanzioni1.html", "daily", "0.7"),
    ("immigrazioneEuropa/immigrazione.html", "daily", "0.7"),
    ("guerre/index.html", "daily", "0.7"),
    ("guerre/israeleGuerre.html", "monthly", "0.6"),
    ("guerre/palestinaStoria.html", "monthly", "0.6"),
    ("guerre/pi.html", "monthly", "0.6"),
    ("guerre/ru.html", "monthly", "0.6"),
    ("dazi/dazi1.html", "daily", "0.7"),
    ("conflittiMondo/conflitto.html", "daily", "0.7"),
    ("glossario/glossario.html", "daily", "0.6"),
    ("petrolioBasilicata/petrolio.html", "weekly", "0.7"),
    ("archivio.html", "daily", "0.6"),
    ("redazione.html", "monthly", "0.5"),
    ("spazioPartner/comeFunziona.html", "monthly", "0.4"),
    ("spazioPartner/bitetti/", "monthly", "0.4"),
    ("spazioPartner/lucana/", "monthly", "0.4"),
    ("spazioPartner/testigrosso/", "monthly", "0.4"),
    ("spazioPartner/ilariacollins/", "monthly", "0.4"),
]


def data_lunga(d):
    a, m, g = d.split("-")
    return f"{int(g)} {MESI[int(m) - 1]} {a}"


def attr(t):
    return html.escape(t, quote=True)


def titoli_principali(s, quanti=3):
    out = []
    for m in re.findall(r"<h2[^>]*>(.*?)</h2>", s, re.S):
        t = html.unescape(re.sub(r"<[^>]+>", "", m)).strip()
        t = re.sub(r"\s+", " ", t)
        if len(t) > 40 and t not in out:
            out.append(t.split(":")[0].split(".")[0])
        if len(out) == quanti:
            break
    return out


def prefissa_link(s):
    def fix(m):
        nome, v = m.group(1), m.group(2)
        if re.match(r"^(https?:|//|/|#|data:|mailto:|tel:|javascript:|\.\./)", v) or v == "":
            return m.group(0)
        return f'{nome}="../{v}"'
    return re.sub(r'\b(href|src)="([^"]*)"', fix, s)


def edizione_precedente(radice):
    """Ultima versione pubblicata dell'edizione precedente a quella di oggi, presa da git."""
    import subprocess
    oggi = re.search(r'data-edition="(\d{4}-\d{2}-\d{2})"',
                     open(os.path.join(radice, "index.html"), encoding="utf-8").read()).group(1)
    commit = subprocess.run(["git", "-C", radice, "log", "--format=%H", "-n", "200", "--", "index.html"],
                            capture_output=True, text=True, check=True).stdout.split()
    for h in commit:
        t = subprocess.run(["git", "-C", radice, "show", f"{h}:index.html"],
                           capture_output=True, check=True).stdout.decode("utf-8")
        m = re.search(r'data-edition="(\d{4}-\d{2}-\d{2})"', t)
        if m and m.group(1) < oggi:
            return t
    raise SystemExit("Edizione precedente non trovata nella cronologia git (clonare con piu' storia).")


def jsonld_edizione(a, url):
    """SEO (Mario, 13/12/2026): nei dati strutturati la CollectionPage dell'edizione archiviata
    deve indicare l'indirizzo dell'edizione, non la prima pagina (come il canonical)."""
    import json

    def fix(m):
        try:
            j = json.loads(m.group(2))
        except ValueError:
            return m.group(0)
        oggetti = j.get("@graph", [j]) if isinstance(j, dict) else j
        cambiato = False
        for o in oggetti:
            if isinstance(o, dict) and o.get("@type") in ("CollectionPage", "WebPage"):
                if o.get("url") != url:
                    o["url"], o["@id"], cambiato = url, url + "#webpage", True
        if not cambiato:
            return m.group(0)
        return m.group(1) + json.dumps(j, ensure_ascii=False, indent=2) + m.group(3)
    return re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', fix, a, flags=re.S)


def archivia(radice, s):
    d = re.search(r'data-edition="(\d{4}-\d{2}-\d{2})"', s).group(1)
    url = f"{BASE}rassegne/{d}.html"
    titolo = f"Il Contribuente — Rassegna stampa del {data_lunga(d)}"
    temi = titoli_principali(s)
    descr = f"Rassegna stampa del {data_lunga(d)}: " + "; ".join(temi) + "."
    a = prefissa_link(s)
    a = re.sub(r"<title>.*?</title>", f"<title>{html.escape(titolo)}</title>", a, count=1, flags=re.S)
    a = re.sub(r'<meta content="[^"]*" name="description"/>', f'<meta content="{attr(descr)}" name="description"/>', a, count=1)
    a = re.sub(r'<meta content="[^"]*" property="og:description"/>', f'<meta content="{attr(descr)}" property="og:description"/>', a, count=1)
    a = re.sub(r'<meta content="[^"]*" name="twitter:description"/>', f'<meta content="{attr(descr)}" name="twitter:description"/>', a, count=1)
    a = re.sub(r'<meta content="[^"]*" property="og:title"/>', f'<meta content="{attr(titolo)}" property="og:title"/>', a, count=1)
    a = re.sub(r'<meta content="[^"]*" property="og:url"/>', f'<meta content="{url}" property="og:url"/>', a, count=1)
    # SEO (Mario, 23/11/2026): un solo canonical, quello dell'edizione (togli quello della prima pagina)
    a = re.sub(r'<link\b[^>]*\brel="canonical"[^>]*>\s*', '', a)
    a = jsonld_edizione(a, url)
    a = a.replace("<head>", f'<head>\n{MARCATORE}\n<link rel="canonical" href="{url}"/>', 1)
    barra = (f'<div id="ic-archivio-bar" style="background:#1b1e22;color:#efe9da;font-family:Inter,Arial,sans-serif;'
             f'font-size:18px;font-weight:600;line-height:1.5;padding:14px 16px;text-align:center;">'
             f'Stai leggendo l\'edizione del {data_lunga(d)} · '
             f'<a href="../" style="color:#e8c66a;font-weight:700;text-decoration:underline;white-space:nowrap;">← Torna all\'edizione di oggi</a>'
             f' · <a href="../archivio.html" style="color:#efe9da;text-decoration:underline;white-space:nowrap;">Tutte le edizioni</a></div>')
    a = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + barra, a, count=1)
    os.makedirs(os.path.join(radice, "rassegne"), exist_ok=True)
    open(os.path.join(radice, "rassegne", f"{d}.html"), "w", encoding="utf-8").write(a)
    return d


def edizioni(radice):
    cart = os.path.join(radice, "rassegne")
    out = []
    for f in sorted(os.listdir(cart), reverse=True):
        p = os.path.join(cart, f)
        if re.match(r"\d{4}-\d{2}-\d{2}\.html$", f):
            with open(p, encoding="utf-8") as fh:
                if MARCATORE in fh.read(400):
                    out.append(f[:-5])
    return out


def pota(radice, eds):
    """Dal 13/12/2026 non cancella piu' nulla: tiene tutte le edizioni da DATA_INIZIO."""
    return [d for d in eds if d >= DATA_INIZIO]


GIORNI = ["Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato", "Domenica"]
INIZIO_MESI, FINE_MESI = "<!-- archivio-mesi: inizio -->", "<!-- archivio-mesi: fine -->"
CSS_MESI = """<style id="archivio-mesi">
  /* Archivio per mesi (Mario, 13/12/2026): una card per mese, si apre al clic. Non modificare. */
  .hint{font-size:14px;color:var(--ink-soft);margin:0 0 16px;}
  .months{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;}
  .month{background:var(--card);border:1px solid var(--rule);border-radius:10px;box-shadow:var(--shadow-sm);overflow:hidden;}
  .month[open]{grid-column:1 / -1;box-shadow:var(--shadow-md);}
  .month summary{list-style:none;cursor:pointer;padding:20px 22px;display:flex;flex-direction:column;gap:6px;position:relative;border-top:5px solid var(--red);}
  .month.c1 summary{border-top-color:var(--gold);} .month.c2 summary{border-top-color:var(--navy);}
  .month summary::-webkit-details-marker{display:none;}
  .month summary:focus-visible{outline:2px solid var(--navy);outline-offset:-2px;}
  .m-name{font-family:'Fraunces',Georgia,serif;font-weight:900;font-size:28px;line-height:1;}
  .m-year{font-family:'JetBrains Mono',monospace;font-size:12px;letter-spacing:.12em;color:var(--ink-soft);text-transform:uppercase;}
  .m-count{font-size:14px;color:var(--ink-soft);}
  .m-open{position:absolute;right:20px;top:22px;font-family:'JetBrains Mono',monospace;font-size:12px;color:var(--red);}
  .m-open::after{content:"Apri \\25BC";} .month[open] .m-open{color:var(--ink-soft);} .month[open] .m-open::after{content:"Chiudi \\25B2";}
  .m-list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 16px;padding:4px 22px 22px;}
  .m-list a{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:10px 12px;border:1px solid var(--rule);border-radius:6px;background:#fff;color:var(--ink);text-decoration:none;font-size:15px;}
  .m-list a:hover{border-color:var(--red);}
  .m-list .d{font-family:Georgia,'Times New Roman',serif;}
  .m-list .l{font-family:'JetBrains Mono',monospace;font-size:12px;color:var(--red);white-space:nowrap;}
  @media (max-width:640px){.months{grid-template-columns:1fr;}.m-list{grid-template-columns:1fr;}}
</style>"""


def _dal(g):
    return f"dall'{g}" if g in (1, 8, 11) else f"dal {g}"


def html_mesi(eds):
    import datetime
    mesi = {}
    for d in eds:  # eds e' gia' in ordine dal piu' recente
        mesi.setdefault(d[:7], []).append(d)
    out = [INIZIO_MESI,
           '<p class="hint">Le edizioni sono divise per mese: clicca su un mese per vedere tutti i quotidiani.</p>',
           '<div class="months">']
    for k, (am, giorni) in enumerate(mesi.items()):
        a, m = int(am[:4]), int(am[5:7])
        nome = MESI[m - 1]
        primo, ultimo = int(giorni[-1][8:]), int(giorni[0][8:])
        n = len(giorni)
        conteggio = f"{n} edizion{'e' if n == 1 else 'i'} · " + (
            (f"l'{primo} {nome}" if primo in (1, 8, 11) else f"il {primo} {nome}") if primo == ultimo else f"{_dal(primo)} al {ultimo} {nome}")
        voci = "".join(
            f'<a href="rassegne/{d}.html"><span class="d">{GIORNI[datetime.date.fromisoformat(d).weekday()]} '
            f'{int(d[8:])} {nome}</span><span class="l">Leggi →</span></a>\n' for d in giorni)
        out.append(f'<details class="month c{m % 3}"{" open" if k == 0 else ""}><summary>'
                   f'<span class="m-year">{a}</span><span class="m-name">{nome.capitalize()}</span>'
                   f'<span class="m-count">{conteggio}</span><span class="m-open" aria-hidden="true"></span>'
                   f'</summary>\n<div class="m-list">\n{voci}</div></details>')
    out += ['</div>', FINE_MESI]
    return "\n".join(out)


def aggiorna_archivio(radice, eds):
    p = os.path.join(radice, "archivio.html")
    s = open(p, encoding="utf-8").read()
    blocco = html_mesi(eds)
    if INIZIO_MESI in s:
        i = s.index(INIZIO_MESI)
        j = s.index(FINE_MESI, i) + len(FINE_MESI)
        s = s[:i] + blocco + s[j:]
    else:  # primo passaggio: sostituisce il vecchio elenco unico <div class="list">…</div>
        i = s.index('<div class="list">')
        depth, j = 0, i
        for m in re.finditer(r"<div\b|</div>", s[i:]):
            depth += -1 if m.group() == "</div>" else 1
            if depth == 0:
                j = i + m.end()
                break
        s = s[:i] + blocco + s[j:]
    if 'id="archivio-mesi"' not in s:
        s = s.replace("</head>", CSS_MESI + "\n</head>", 1)
    s = s.replace("Tutte le rassegne stampa pubblicate, in ordine cronologico.",
                  "Tutte le rassegne stampa pubblicate, mese per mese.")
    # SEO (Mario, 23/11/2026): archivio.html deve avere sempre canonical e robots
    if 'rel="canonical"' not in s:
        r = "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1"
        s = s.replace("</head>",
                      '<!-- SEO: canonical e robots, non rimuovere (Mario, 23/11/2026) -->\n'
                      '<link rel="canonical" href="https://ilcontribuente.com/archivio.html">\n'
                      f'<meta name="robots" content="{r}">\n<meta name="googlebot" content="{r}">\n</head>', 1)
    open(p, "w", encoding="utf-8").write(s)


def aggiorna_sitemap(radice, eds, oggi):
    righe = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    cart = os.path.join(radice, "settimana")  # settimane archiviate (Mario, 15/12/2026)
    sett = sorted((f for f in os.listdir(cart) if re.match(r"\d{4}-\d{2}-\d{2}\.html$", f)), reverse=True)
    voci = PAGINE_FISSE + [(f"settimana/{f}", "never", "0.6") for f in sett] \
        + [(f"rassegne/{d}.html", "never", "0.6") for d in eds]
    for p, f, pr in voci:
        lm = p[9:19] if p.startswith("rassegne/") else oggi
        if re.match(r"settimana/\d", p):  # pubblicata il lunedi' dopo
            lm = (datetime.date.fromisoformat(p[10:20]) + datetime.timedelta(days=7)).isoformat()
        righe += ["  <url>", f"    <loc>{BASE}{p}</loc>", f"    <lastmod>{lm}</lastmod>",
                  f"    <changefreq>{f}</changefreq>", f"    <priority>{pr}</priority>", "  </url>"]
    righe.append("</urlset>")
    open(os.path.join(radice, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(righe) + "\n")


if __name__ == "__main__":
    radice = sys.argv[1] if len(sys.argv) > 1 else "."
    s = edizione_precedente(radice)
    fatta = archivia(radice, s)
    oggi = __import__("datetime").date.today().isoformat()
    eds = pota(radice, edizioni(radice))
    aggiorna_archivio(radice, eds)
    try:  # riserva: se il lunedi' l'archivio delle settimane e' saltato, lo rimette in pari
        import archivia_settimane
        archivia_settimane.esegui(radice)
    except (Exception, SystemExit) as e:
        print(f"AVVISO: archivio delle settimane non aggiornato ({e})")
    aggiorna_sitemap(radice, eds, oggi)
    print(f"Archiviata {fatta}. Edizioni online ({len(eds)}): {', '.join(eds)}")
