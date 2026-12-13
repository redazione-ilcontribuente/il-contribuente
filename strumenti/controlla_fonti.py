#!/usr/bin/env python3
"""Controllo di fonti, dati e foto della prima pagina (Mario, 13/12/2026).

Uso: python3 strumenti/controlla_fonti.py [index.html]
Stampa «OK» oppure l'elenco dei problemi. Esce con codice 1 se ci sono ERRORI.
Non modifica nessun file: segnala soltanto.

Controlla:
1. FONTI FUORI ELENCO (errore): ogni link dei blocchi .source deve puntare a un
   sito dell'«Elenco permanente delle fonti» di SKILL.md, oppure a una fonte
   istituzionale (siti governativi, Ue, Onu…). I link «Foto:» di Wikimedia e i
   video non contano.
2. LINK ALLA SOLA HOMEPAGE (errore): una fonte deve puntare all'articolo, non
   alla prima pagina del giornale.
3. TESTATE CITATE SENZA LINK (avviso): se il testo dice «riferisce X»,
   «secondo X», «scrive X», «riporta X»…, X deve comparire tra le fonti della
   stessa card. È un avviso perché X a volte è una persona e non una testata:
   va guardato a occhio.
4. DATI VECCHI (errore): card dei prezzi (.market-source) e note «Dati
   aggiornati al …» con una data più vecchia di 2 giorni rispetto all'edizione.
5. FOTO DOPPIE (errore): la stessa foto Wikimedia usata due volte in pagina.
"""
import re
import sys
import unicodedata
import urllib.parse
from collections import Counter
from datetime import date
from pathlib import Path

try:
    from bs4 import BeautifulSoup
except ImportError:  # pragma: no cover
    sys.exit("Serve BeautifulSoup: pip install beautifulsoup4 --break-system-packages")

ROOT = Path(__file__).resolve().parent.parent
GIORNI_MAX = 2

MESI = {m: i for i, m in enumerate(
    ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio',
     'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre'], 1)}

# Siti sempre ammessi: foto, video e il sito stesso.
SEMPRE = {'wikimedia.org', 'wikipedia.org', 'youtube.com', 'youtu.be',
          'ilcontribuente.com'}
# Fonti istituzionali / primarie (SKILL.md: «privilegiare le fonti primarie»).
ISTITUZIONALI = ('.gov', '.gov.it', '.gov.uk', '.gouv.fr', '.gob.es', '.mil',
                 '.int', 'europa.eu', 'un.org', 'unhcr.org', 'who.int',
                 'interno.gov.it', 'mimit.gov.it', 'istat.it', 'bancaditalia.it',
                 'ecb.europa.eu', 'camera.it', 'senato.it', 'quirinale.it',
                 'governo.it', 'consilium.europa.eu', 'europarl.europa.eu',
                 'ochaopt.org', 'iom.int', 'frontex.europa.eu', 'nato.int',
                 'imf.org', 'worldbank.org', 'oecd.org', 'kremlin.ru',
                 'president.gov.ua', 'whitehouse.gov', 'state.gov')

PAROLE_SKIP = {'Il', 'La', 'Lo', 'Le', 'Gli', 'I', 'L', 'Un', 'Una', 'Ue',
               'Usa', 'Stati', 'Uniti'}


def dominio(url):
    host = urllib.parse.urlparse(url).netloc.lower().split(':')[0]
    for pre in ('www.', 'm.', 'amp.'):
        if host.startswith(pre):
            host = host[len(pre):]
    return host


def radice(host):
    """sito.it, sito.co.uk, sito.com.br → ultimi 2 o 3 pezzi."""
    parti = host.split('.')
    if len(parti) >= 3 and parti[-2] in ('co', 'com', 'gov', 'org', 'net', 'ac'):
        return '.'.join(parti[-3:])
    return '.'.join(parti[-2:])


def elenco_skill():
    testo = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
    i = testo.find('Elenco permanente delle fonti')
    j = testo.find('### Principio finale', i)
    if i < 0:
        sys.exit("SKILL.md: non trovo l'«Elenco permanente delle fonti».")
    blocco = testo[i:j if j > 0 else None]
    nomi, siti = [], set()
    for nome, url in re.findall(r'^- \[([^\]]+)\]\((https?://[^)]+)\)', blocco, re.M):
        nomi.append(nome)
        siti.add(radice(dominio(url)))
    return nomi, siti


def ammesso(url, siti):
    host = dominio(url)
    r = radice(host)
    if r in siti or r in SEMPRE:
        return True
    if 'gov' in host.split('.'):  # es. mk.gov.lv, salute.gov.it
        return True
    return any(host == s.lstrip('.') or host.endswith(s) for s in ISTITUZIONALI)


def homepage(url):
    p = urllib.parse.urlparse(url)
    percorso = p.path.strip('/')
    if not percorso and not p.query:
        return True
    # es. /it/ , /en , /news/
    return '/' not in percorso and len(percorso) <= 5 and not p.query


def norm(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]', '', s.lower())


def data_da_testo(t):
    m = re.search(r'(\d{1,2})/(\d{1,2})/(\d{4})', t)
    if m:
        return date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
    m = re.search(r'(\d{1,2})\s+(' + '|'.join(MESI) + r')\s+(\d{4})', t, re.I)
    if m:
        return date(int(m.group(3)), MESI[m.group(2).lower()], int(m.group(1)))
    return None


def card_di(nodo):
    """Il contenitore più piccolo che contiene il blocco .source."""
    for p in nodo.parents:
        cls = p.get('class') or []
        if any(c in cls for c in ('article', 'duel-side', 'pp-card', 'card',
                                  'primo-card', 'lead-article')):
            return p
        if p.name == 'div' and 'section' in cls:
            return p
    return nodo.parent


ATTRIB = re.compile(
    r"\b(?:riferisce|riferiscono|riporta|riportava|riportano|scrive|scriveva|"
    r"titola|sintetizza|sottolinea|ricorda|racconta|rilancia|precisa|aggiunge|"
    r"secondo|citat[oaie] da|ripres[oaie] da)\s+"
    r"(?:il |la |lo |l[’'] ?|i |gli |le |dal |dalla |dall[’'] ?)?"
    r"((?:[A-Z][\w’'.&\-]*|[A-Z]{2,})(?:\s+(?:[A-Z0-9][\w’'.&\-]*|di|del|della|of|the))*)")


def main():
    path = Path(sys.argv[1] if len(sys.argv) > 1 else 'index.html')
    html = path.read_text(encoding='utf-8')
    soup = BeautifulSoup(html, 'html.parser')
    nomi_skill, siti = elenco_skill()
    nomi_skill_n = {norm(n) for n in nomi_skill}
    errori, avvisi = [], []

    # data dell'edizione: la più frequente tra «Edizione GG/MM/AAAA»
    date_ed = Counter(re.findall(r'Edizione (\d{2}/\d{2}/\d{4})', html))
    if date_ed:
        g, m, a = map(int, date_ed.most_common(1)[0][0].split('/'))
        oggi = date(a, m, g)
    else:
        oggi = date.today()

    def titolo(card):
        h = card.find(['h2', 'h3']) or card.find(class_='duel-headline')
        return h.get_text(' ', strip=True)[:70] if h else '(senza titolo)'

    def sezione(nodo):
        s = nodo.find_parent('div', class_='section')
        return s.get('id', '?') if s else '?'

    # 1-2-3. fonti
    for src in soup.select('.source'):
        card = card_di(src)
        dove = f"[{sezione(src)}] {titolo(card)}"
        testi_fonti = []
        for a in src.find_all('a', href=True):
            href = a['href']
            if 'wikimedia.org' in href or 'File:' in href:
                continue
            testi_fonti.append(norm(a.get_text(' ', strip=True)) + norm(dominio(href)))
            if not href.startswith('http'):
                continue
            if not ammesso(href, siti):
                errori.append(f"FONTE FUORI ELENCO {dove}: «{a.get_text(' ', strip=True)}» → {dominio(href)}")
            elif homepage(href):
                errori.append(f"LINK ALLA HOMEPAGE {dove}: «{a.get_text(' ', strip=True)}» → {href}")
        # testate citate nel testo della card
        testo = ' '.join(p.get_text(' ', strip=True) for p in card.find_all('p'))
        fonti_tutte = ' '.join(testi_fonti)
        visti = set()
        for m in ATTRIB.finditer(testo):
            nome = m.group(1).strip(" .,;:’'")
            parole = [w for w in nome.split() if w not in PAROLE_SKIP]
            if not parole:
                continue
            chiave = norm(parole[0])
            if len(chiave) < 3 or chiave in visti:
                continue
            visti.add(chiave)
            if chiave not in fonti_tutte:
                tipo = 'testata dell\'elenco' if any(chiave in n for n in nomi_skill_n) else 'testata o persona'
                avvisi.append(f"CITATA SENZA LINK {dove}: «{nome}» ({tipo}) non è tra le fonti della card")

    # 4. dati vecchi
    for c in soup.select('.market-card'):
        lab = c.select_one('.market-label')
        s = c.select_one('.market-source')
        d = data_da_testo(s.get_text(' ', strip=True)) if s else None
        if d and (oggi - d).days > GIORNI_MAX:
            errori.append(f"DATO VECCHIO card «{lab.get_text(strip=True) if lab else '?'}»: "
                          f"{d:%d/%m/%Y}, edizione {oggi:%d/%m/%Y}")
    for n in soup.find_all(string=re.compile(r'[Dd]ati aggiornati al')):
        d = data_da_testo(str(n))
        if d and (oggi - d).days > GIORNI_MAX:
            errori.append(f"DATO VECCHIO dashboard [{sezione(n.parent)}]: aggiornata al "
                          f"{d:%d/%m/%Y}, edizione {oggi:%d/%m/%Y}")

    # 5. foto doppie
    foto = Counter()
    for img in soup.find_all('img'):
        blob = (img.get('src') or '') + ' ' + (img.get('onerror') or '')
        m = re.search(r'Special:FilePath/([^?"\'\s]+)', blob) or \
            re.search(r'upload\.wikimedia\.org/wikipedia/commons/(?:thumb/)?\w/\w\w/([^/?"\'\s]+)', blob)
        if m:
            foto[norm(urllib.parse.unquote(m.group(1)).replace(' ', '_'))] += 1
    for nome, n in foto.items():
        if n > 1:
            errori.append(f"FOTO DOPPIA: {nome} usata {n} volte")

    if not errori and not avvisi:
        print(f"OK {path}")
        return 0
    for e in errori:
        print('ERRORE  ', e)
    for a in avvisi:
        print('AVVISO  ', a)
    print(f"\n{path}: {len(errori)} errori, {len(avvisi)} avvisi")
    return 1 if errori else 0


if __name__ == '__main__':
    sys.exit(main())
