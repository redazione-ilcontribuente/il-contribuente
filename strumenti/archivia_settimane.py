#!/usr/bin/env python3
"""Archivio de «I fatti della settimana» (Mario, 15/12/2026).

Uso (dalla cartella del repo):
    python3 strumenti/archivia_settimane.py

Il lunedi', DOPO aver scritto la settimana nuova in settimana/fatti.html:
1. prende da git l'ultima versione pubblicata di ogni settimana precedente che non e'
   ancora in archivio e la salva in settimana/AAAA-MM-GG.html (data del lunedi'), con
   titolo, descrizione, canonical e anteprima social propri;
2. riscrive in fondo a settimana/fatti.html l'elenco «Le settimane precedenti», diviso
   per mese (il mese e' quello della domenica; i due mesi piu' recenti sono aperti);
3. aggiorna la sitemap.xml.
Non cancella mai nessuna settimana. Si puo' rilanciare: se non c'e' niente di nuovo,
non cambia niente. Lo lancia anche strumenti/archivia.py ogni mattina, come riserva.
"""
import datetime, html, os, re, subprocess, sys

sys.dont_write_bytecode = True

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from foto_dirette import converti

BASE = "https://ilcontribuente.com/"
FATTI = "settimana/fatti.html"
MARCATORE = "<!-- ic-settimana-archiviata -->"
INIZIO, FINE = "<!-- archivio-settimane: inizio -->", "<!-- archivio-settimane: fine -->"
BOTTONE = '<a class="wa-jump" href="#settimane">Settimane precedenti ↓</a>'
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio",
        "agosto", "settembre", "ottobre", "novembre", "dicembre"]
CSS = """<style id="archivio-settimane">
  /* Archivio de «I fatti della settimana» (Mario, 15/12/2026). Non modificare. */
  .wa-jump{display:inline-block;margin-top:16px;font-family:'JetBrains Mono',monospace;font-size:12.5px;letter-spacing:.06em;color:var(--red-deep);text-decoration:none;border:1px solid var(--red-deep);border-radius:999px;padding:8px 16px;}
  .week-archive{margin:44px 0 0;padding-top:30px;border-top:3px solid var(--ink);scroll-margin-top:10px;}
  .wa-kicker{font-family:'JetBrains Mono',monospace;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--gold-deep);font-weight:700;}
  .week-archive h2{font-family:'Fraunces',serif;font-weight:900;font-size:30px;line-height:1.15;margin:6px 0;color:var(--ink);}
  .wa-hint{font-size:15px;color:var(--ink-soft);margin:0 0 20px;}
  .wa-month{background:var(--card);border:1px solid var(--rule);border-top:5px solid var(--red-deep);border-radius:10px;box-shadow:var(--shadow-sm);margin:0 0 16px;overflow:hidden;}
  .wa-month.c1{border-top-color:var(--navy);} .wa-month.c2{border-top-color:var(--gold);}
  .wa-month summary{list-style:none;cursor:pointer;display:flex;align-items:baseline;gap:14px;padding:18px 22px;}
  .wa-month summary::-webkit-details-marker{display:none;}
  .wa-month summary:focus-visible{outline:2px solid var(--navy);outline-offset:-2px;}
  .wa-name{font-family:'Fraunces',serif;font-weight:900;font-size:24px;} .wa-name small{font-family:'JetBrains Mono',monospace;font-weight:400;font-size:12px;color:var(--ink-soft);}
  .wa-count{font-size:14px;color:var(--ink-soft);}
  .wa-open{margin-left:auto;font-family:'JetBrains Mono',monospace;font-size:12px;color:var(--red-deep);white-space:nowrap;}
  .wa-open::after{content:"Apri \\25BC";} .wa-month[open] .wa-open::after{content:"Chiudi \\25B2";}
  .wa-list{padding:0 22px 8px;}
  .wa-list a{display:grid;grid-template-columns:190px 1fr auto;gap:18px;align-items:baseline;padding:15px 0;border-top:1px solid var(--rule);text-decoration:none;color:var(--ink);}
  .wa-list a:hover .wa-d{color:var(--red-deep);}
  .wa-d{font-family:'Fraunces',serif;font-weight:700;font-size:17px;}
  .wa-t{font-family:Georgia,'Times New Roman',serif;font-size:15.5px;line-height:1.5;color:var(--ink-soft);}
  .wa-l{font-family:'JetBrains Mono',monospace;font-size:12px;color:var(--red-deep);white-space:nowrap;}
  @media (max-width:640px){.wa-list a{grid-template-columns:1fr auto;gap:5px 12px;}.wa-t{grid-column:1/-1;grid-row:2;}.wa-month summary{padding:16px 18px;flex-wrap:wrap;}.wa-list{padding:0 18px 6px;}.week-archive h2{font-size:25px;}}
</style>"""


def leggi(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def scrivi(p, s):
    if not os.path.exists(p) or leggi(p) != s:
        with open(p, "w", encoding="utf-8") as f:
            f.write(s)


def lunedi(s):
    """Data del lunedi', ricavata dalla domenica scritta in .week-dates."""
    m = re.search(r'class="week-dates">\s*Da luned[iì].*?domenica\s+(\d{1,2})°?\s+([a-z]+)\s+(\d{4})', s, re.S)
    if not m or m.group(2) not in MESI:
        return None
    dom = datetime.date(int(m.group(3)), MESI.index(m.group(2)) + 1, int(m.group(1)))
    return dom - datetime.timedelta(days=6)


def periodo(lun, anno=False, sep=" – "):
    dom = lun + datetime.timedelta(days=6)
    a = str(lun.day)
    if lun.month != dom.month:
        a += f" {MESI[lun.month - 1]}"
    if anno and lun.year != dom.year:
        a += f" {lun.year}"
    return f"{a}{sep}{dom.day} {MESI[dom.month - 1]}" + (f" {dom.year}" if anno else "")


def blocchi(s):
    return re.findall(r'<section class="week-block">.*?</section>', s, re.S)


def frase(s):
    """Prima frase di «In poche parole» del blocco «Il mondo» (o dell'ultimo che c'e')."""
    bl = blocchi(s)
    scelto = next((b for b in bl if re.search(r"<h2[^>]*>\s*Il mondo", b)), bl[-1])
    m = re.search(r'<p class="in-short">(.*?)</p>', scelto, re.S)
    t = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<strong>.*?</strong>", "", m.group(1), flags=re.S))) if m else ""
    return re.split(r"(?<=[.!?])\s", re.sub(r"\s+", " ", t).strip())[0]


def senza_archivio(s):
    if INIZIO in s:
        i, j = s.index(INIZIO), s.index(FINE) + len(FINE)
        s = s[:i].rstrip("\n") + "\n" + s[j:].lstrip("\n")
    return s.replace(BOTTONE, "")


def pagina_archiviata(guscio, vecchia, lun):
    """Testi e foto della settimana vecchia dentro la pagina attuale (stesso layout, head completo)."""
    url = f"{BASE}settimana/{lun.isoformat()}.html"
    dal = "dall'" if lun.day in (1, 8, 11) else "dal "
    dom = lun + datetime.timedelta(days=6)
    al = "all'" if dom.day in (1, 8, 11) else "al "
    per = dal + periodo(lun, anno=True, sep=f" {al}")
    titolo = f"I fatti della settimana {per} | Il Contribuente"
    descr = f"I fatti della settimana {per}: Ucraina e Russia, Europa, mondo, Israele."
    s = senza_archivio(guscio)
    bl = blocchi(s)
    i, j = s.index(bl[0]), s.index(bl[-1]) + len(bl[-1])
    s = s[:i] + "\n\n".join(blocchi(vecchia)) + s[j:]
    date = re.search(r'<div class="week-dates">.*?</div>', vecchia, re.S).group(0)
    s = re.sub(r'<div class="week-dates">.*?</div>', lambda m: date, s, count=1, flags=re.S)
    s = re.sub(r"<title>.*?</title>", lambda m: f"<title>{html.escape(titolo, quote=False)}</title>", s, count=1, flags=re.S)
    q = html.escape(descr, quote=False)
    for campo, v in (('name="description"', q), ('property="og:description"', q), ('name="twitter:description"', q),
                     ('property="og:title"', titolo), ('name="twitter:title"', titolo), ('property="og:url"', url)):
        s, n = re.subn(rf'<meta {campo} content="[^"]*">', lambda m: f'<meta {campo} content="{v}">', s, count=1)
        assert n == 1, campo
    s, n = re.subn(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s)
    assert n == 1, "canonical"
    s = s.replace("<head>", f"<head>\n{MARCATORE}", 1)
    s = s.replace('<span class="dossier-kicker">Ogni lunedì</span>', '<span class="dossier-kicker">Archivio</span>', 1)
    s = re.sub(r'(<div class="brand-line">.*?</div>)',
               lambda m: m.group(1) + '<a class="wa-jump" href="fatti.html#settimane">← Tutte le settimane</a>', s, count=1, flags=re.S)
    return converti(s)[0]


def archiviate(radice):
    cart = os.path.join(radice, "settimana")
    out = []
    for f in sorted(os.listdir(cart), reverse=True):
        if re.match(r"\d{4}-\d{2}-\d{2}\.html$", f):
            out.append(datetime.date.fromisoformat(f[:-5]))
    return out


def versioni_git(radice):
    def git(*a):
        return subprocess.run(["git", "-C", radice, *a], capture_output=True, check=True).stdout.decode("utf-8")
    for h in git("log", "--format=%H", "--", FATTI).split():
        try:
            yield git("show", f"{h}:{FATTI}")
        except subprocess.CalledProcessError:
            continue


def elenco(radice, settimane):
    mesi = {}
    for lun in settimane:
        dom = lun + datetime.timedelta(days=6)
        mesi.setdefault((dom.year, dom.month), []).append(lun)
    out = [INIZIO, '<section class="week-archive" id="settimane">', '<div class="wa-kicker">Archivio</div>',
           "<h2>Le settimane precedenti</h2>",
           '<p class="wa-hint">Scegli una settimana per rileggere i fatti principali.</p>']
    for k, ((a, m), ws) in enumerate(mesi.items()):
        n = len(ws)
        out.append(f'<details class="wa-month c{m % 3}"{" open" if k < 2 else ""}><summary>'
                   f'<span class="wa-name">{MESI[m - 1].capitalize()} <small>{a}</small></span>'
                   f'<span class="wa-count">{n} settiman{"a" if n == 1 else "e"}</span>'
                   '<span class="wa-open" aria-hidden="true"></span></summary>\n<div class="wa-list">')
        for lun in ws:
            t = html.escape(frase(leggi(os.path.join(radice, "settimana", f"{lun.isoformat()}.html"))), quote=False)
            out.append(f'<a href="{lun.isoformat()}.html"><span class="wa-d">{periodo(lun)}</span>'
                       f'<span class="wa-t">{t}</span><span class="wa-l">Leggi →</span></a>')
        out.append("</div></details>")
    out += ["</section>", FINE]
    return "\n".join(out)


def esegui(radice="."):
    p = os.path.join(radice, FATTI)
    attuale = leggi(p)
    lun_attuale = lunedi(attuale)
    if lun_attuale is None or not blocchi(attuale):
        raise SystemExit("settimana/fatti.html: date o blocchi non riconosciuti, archivio delle settimane non toccato.")
    if 'id="archivio-settimane"' not in attuale:
        attuale = attuale.replace("</head>", CSS + "\n</head>", 1)
    nuove, presenti = [], set(archiviate(radice))
    for v in versioni_git(radice):  # dalla piu' recente: vale l'ultima versione di ogni settimana
        lun = lunedi(v)
        if lun is None or lun >= lun_attuale or lun in presenti or not blocchi(v):
            continue
        scrivi(os.path.join(radice, "settimana", f"{lun.isoformat()}.html"), pagina_archiviata(attuale, v, lun))
        presenti.add(lun)
        nuove.append(lun)
    settimane = [d for d in archiviate(radice) if d < lun_attuale]
    s = senza_archivio(attuale)
    if settimane:
        s = re.sub(r'(<div class="brand-line">.*?</div>)', lambda m: m.group(1) + BOTTONE, s, count=1, flags=re.S)
        fine_blocchi = s.rindex("</section>") + len("</section>")
        s = s[:fine_blocchi] + "\n\n" + elenco(radice, settimane) + "\n" + s[fine_blocchi:].lstrip("\n")
    scrivi(p, s)
    return lun_attuale, nuove, settimane


if __name__ == "__main__":
    radice = sys.argv[1] if len(sys.argv) > 1 else "."
    attuale, nuove, tutte = esegui(radice)
    # testata comune e pulsanti «Torna a Il Contribuente» anche sulle pagine nuove delle settimane (Mario, 26/12/2026)
    try:
        import testata_comune, glob
        if os.path.abspath(radice) == str(testata_comune.ROOT):
            for f in sorted(glob.glob(os.path.join(radice, "settimana", "*.html"))):
                testata_comune.applica(os.path.relpath(f, radice))
    except Exception as e:
        print("Testata comune non applicata alle settimane:", e)
    import archivia
    archivia.aggiorna_sitemap(radice, archivia.pota(radice, archivia.edizioni(radice)), datetime.date.today().isoformat())
    print(f"Settimana in pagina: {periodo(attuale, anno=True)}.")
    print("Archiviate adesso: " + (", ".join(periodo(d, anno=True) for d in nuove) or "nessuna") + ".")
    print(f"Settimane in archivio ({len(tutte)}): " + ", ".join(d.isoformat() for d in tutte))
