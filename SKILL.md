---
name: rassegna-stampa-quotidiana
title: "Rassegna stampa quotidiana — 5:00"
description: "Rassegna stampa giornaliera che confronta fonti giornalistiche italiane e internazionali, traduce e sintetizza le notizie in italiano e mette in evidenza differenze, convergenze e prospettive delle diverse testate. La linea editoriale di Il Contribuente è il confronto tra fonti, non l'espressione di una posizione politica propria."
---

# 1. CONTROLLO SEO E INDICIZZAZIONE — PRIMA DI TUTTO
Prima di qualsiasi aggiornamento editoriale dell’edizione quotidiana, verificare SEMPRE che la homepage mantenga invariati questi elementi:

- **URL della homepage:** `https://ilcontribuente.com/`
- **Canonical:** `https://ilcontribuente.com/`
- **DOMINIO UFFICIALE (Mario, 27/11/2026):** il sito è su `https://ilcontribuente.com/` (dominio proprio, comprato su Cloudflare). Il vecchio indirizzo `ilcontribuente.redazioneit.workers.dev` NON va più usato in nessun file: canonical, og:url, JSON-LD, sitemap, robots.txt, link interni. Se lo trovi, sostituiscilo con `https://ilcontribuente.com`.
- **Titolo SEO fisso:** `Il Contribuente — Rassegna stampa quotidiana`
- lo stesso titolo fisso deve essere usato anche in `og:title` e `twitter:title`;
- `robots` e `googlebot` devono restare configurati per consentire indicizzazione e scansione;
- la struttura permanente dei dati JSON-LD del sito/testata non deve essere rimossa o alterata durante l’aggiornamento quotidiano; restano invece da aggiornare i campi temporali e la data dell’edizione già previsti dalle regole del file.

**REGOLA ASSOLUTA:** non inserire mai la data nel `<title>`, in `og:title` o in `twitter:title`. La data dell’edizione deve invece essere aggiornata nella meta description e nei contenuti/metadati temporali previsti dal template.

L’aggiornamento quotidiano di notizie, testi, immagini, dati, KPI, data dell’edizione e meta description **NON crea una nuova pagina e NON richiede una nuova indicizzazione manuale ogni mattina**, purché URL, canonical e titolo SEO sopra indicati restino stabili. Google può rilevare gli aggiornamenti attraverso le normali scansioni e la sitemap.

La richiesta manuale di indicizzazione va utilizzata solo quando serve realmente, per esempio dopo una modifica SEO importante o quando Google continua a mostrare una versione obsoleta.

Questo controllo SEO deve essere eseguito come **PRIMA verifica operativa** prima di modificare o generare l’edizione del giorno.

---

# Rassegna stampa quotidiana — Il Contribuente

## 2. IDENTITÀ EDITORIALE — REGOLA PRINCIPALE

Il Contribuente è una rassegna stampa comparativa.

La sua caratteristica distintiva non è semplicemente raccogliere molte notizie, ma mostrare al lettore COME testate diverse raccontano gli stessi fatti.

La linea editoriale permanente è quindi il CONFRONTO TRA FONTI.

Il giornale deve:

- selezionare le notizie più rilevanti della giornata;
- confrontare, quando disponibili, più fonti sullo stesso fatto;
- utilizzare testate italiane e internazionali;
- utilizzare fonti primarie e istituzionali quando servono a verificare i fatti;
- evidenziare convergenze e divergenze tra le fonti;
- distinguere sempre i fatti verificabili dalle interpretazioni;
- riportare le posizioni delle diverse parti senza trasformarle automaticamente nella posizione del giornale;
- tradurre in italiano le fonti straniere;
- offrire abbastanza contesto da permettere al lettore di capire la notizia;
- evitare qualsiasi filler creato soltanto per aumentare il numero di articoli.

Il Contribuente NON deve diventare un giornale che sceglie una narrativa e cerca fonti che la confermino.

Il confronto è il prodotto.

### Principio fondamentale

NON bisogna creare artificialmente un conflitto tra fonti quando non esiste.

Se più fonti concordano sui fatti principali, riportare il fatto e indicare le fonti.

Se invece differiscono per:

- fatti riportati;
- numeri;
- attribuzione di responsabilità;
- ricostruzione degli eventi;
- interpretazione;
- enfasi;
- conseguenze politiche;

la differenza deve essere resa visibile.

Il lettore deve poter capire:

1. cosa sappiamo;
2. cosa sostiene ciascuna fonte;
3. dove le fonti concordano;
4. dove divergono;
5. quali elementi restano non verificati.

Il giornale non deve dire al lettore cosa pensare.

Deve metterlo nella condizione di farsi un'idea.

---

# 3. CONTROLLO DI INTEGRITÀ — PRIMA DI PRODURRE LA RASSEGNA
Prima di costruire l'edizione quotidiana:

1. Verificare che `SKILL.md` sia integro.
2. Verificare che `template.html` esista nella stessa cartella.
3. Leggere integralmente `template.html`.
4. Verificare che il template contenga almeno:
   - `.article-image`;
   - la logica di layout dinamico già prevista dal template;
   - l'overlay "Un modo diverso di leggere le notizie";
     (dal 26/11/2026 la finestra compare alla prima interazione del lettore — scorrimento, tocco, tasto — e non all'apertura, così Google legge subito le notizie: lo script `intro-overlay-wait` va copiato identico, Mario 26/11/2026);
   - il blocco `.footer-legal`;
   - gli script permanenti del template.
5. Se il template manca o è chiaramente incompleto, NON inventare una nuova struttura HTML.
6. Informare Mario di ciò che manca e chiedere il ripristino del template/backup.

Il template è la fonte di verità per struttura, CSS e comportamento della pagina.

---

# 4. TEMPLATE HTML — REGOLA ASSOLUTA
`template.html` è il template permanente del quotidiano "Il Contribuente".

Deve essere utilizzato come base di ogni nuova edizione.

NON ridisegnare il giornale ogni giorno.

NON creare un CSS alternativo.

NON cambiare arbitrariamente:

- struttura HTML;
- CSS;
- classi;
- font;
- dimensioni;
- bordi;
- colori;
- script;
- overlay;
- footer legale;
- licenza;
- comportamento responsive.

Quando Mario richiede una modifica strutturale o grafica permanente, la modifica deve essere fatta nel `template.html`, non soltanto nell'edizione del giorno.

Ogni nuova edizione deve aggiornare i contenuti, non reinventare il contenitore.

---

# 5. ORDINE DI COSTRUZIONE
L'ordine operativo corretto è:

1. controllo integrità;
2. lettura del template;
3. verifica dell'indice e delle sezioni;
4. ricerca delle notizie;
5. confronto e verifica delle fonti;
6. selezione dei titoli (in autonomia: NON chiedere a Mario conferma dei titoli — regola di Mario, 20/9/2026 e 9/10/2026);
7. scrittura degli articoli;
8. ricerca, selezione e inserimento autonomo delle immagini pertinenti agli articoli;
9. aggiornamento ticker, mercati, citazioni, agenda, statistiche e dashboard;
10. controllo finale di freschezza, fonti, lunghezza, layout e coerenza;
11. generazione dell'HTML definitivo.

---

# 6. INDICE — STRUTTURA DA RISPETTARE
L'indice attuale di Il Contribuente è (aggiornato al 6/12/2026):

1. Primo piano
2. Confronto
3. Dall'estero
4. Italia
5. Cronaca dalle città
6. Europa
7. Mondo
8. Finanza
9. Benessere
10. Tecnologia
11. Intelligenza Artificiale
12. Immigrazione Italia
13. La buona notizia (dal 26/12/2026, sezione 69: ultima sezione di notizie, subito prima delle dashboard)

Dal 26/12/2026 l'elenco dell'indice non si vede più nella pagina (lo sostituisce il menu `.sez-nav` sotto la testata, sezione 70), ma `.toc-links` resta nel codice e va aggiornato come sempre. Sotto l'indice ci sono le card fisse (`.toc-dashboard-card`), in quest'ordine: Video in evidenza, Cronaca dalle città (video), Dati Immigrazione, Immigrazione in Europa (pagina `immigrazioneEuropa/immigrazione.html`), Sicurezza Pubblica, Petrolio Basilicata (pagina `petrolioBasilicata/petrolio.html`). Dati Immigrazione e Sicurezza Pubblica sono dashboard dentro l'index; Immigrazione in Europa e Petrolio Basilicata sono pagine a sé.

Queste sono le voci da rispettare.

NON aggiungere automaticamente nuove sezioni all'indice.

In particolare, "Immigrazione Europa" NON è una voce autonoma dell'indice attuale e quindi non deve essere trasformata in una sezione separata senza una richiesta esplicita di Mario.

Le notizie sull'immigrazione europea possono essere trattate:

- nella sezione Europa, quando sono principalmente una notizia europea;
- nella sezione Immigrazione Italia, quando riguardano l'Italia;
- nel Confronto, quando esiste un vero contrasto di prospettive;
- nei Dati Immigrazione, quando si tratta di dati e serie statistiche;
- nella pagina fissa «Immigrazione in Europa», che aggiorna ogni mattina la parte 3.

L'ordine delle sezioni deve rimanere invariato.

---

# 7. LAYOUT — PRIMA LA STRUTTURA, POI I CONTENUTI
Il layout è una regola strutturale, non editoriale.

Il CSS del template decide automaticamente la disposizione delle card.

La prima notizia di una sezione a formato articoli è il lead e occupa tutta la larghezza.

Regola generale:

- 1 articolo → piena larghezza;
- 2 articoli → entrambi a piena larghezza, uno sotto l'altro;
- 3 articoli → lead pieno + due card affiancate;
- 4 articoli → lead pieno + tre card affiancate.

NON scegliere manualmente larghezze diverse per le singole card.

REGOLA VINCOLANTE E PERMANENTE (Mario, 20/9/2026, "da oggi in poi"): gli articoli non vanno MAI impilati uno sotto l'altro a piena larghezza quando sono più di uno nella stessa sezione — devono sempre stare affiancati in orizzontale nella stessa riga, sullo stesso principio già fissato per "Le ultime notizie" di Petrolio Basilicata. Aggiornata di conseguenza la regola per 2 articoli totali: ora stanno affiancati in 2 colonne uguali (non più impilati uno sopra l'altro). La regola vale per tutte le sezioni a formato articoli, incluso qualunque caso limite (5 o più notizie) analogo a quello già risolto per Petrolio Basilicata: applicare la stessa tecnica CSS (`:has()` + colonne `minmax(0, 1fr)`) se il numero di articoli di una sezione standard dovesse mai superare 4.

NON lasciare spazi vuoti intenzionali.

NON modificare il CSS dell'edizione per correggere manualmente la griglia.

Il primo articolo deve essere marcato come:

`class="article lead"`

e il template deve occuparsi del resto.

Dati Immigrazione utilizza il proprio formato dashboard e non segue la griglia `.articles`.

---

# 8. COMPONENTI E BOX
Devono essere mantenuti i componenti già presenti nel template, tra cui:

- masthead;
- ticker;
- market bar;
- statistiche;
- agenda;
- verify badge;
- section;
- section-head;
- section-title;
- section-note;
- context-box;
- articles;
- article;
- article.lead;
- article-image;
- body-extra;
- source;
- duel;
- duel-side;
- chart-card;
- kpi-row;
- footer-legal.

Non creare componenti alternativi quando il template possiede già quello necessario.

## Da sapere per capire

`context-box` deve spiegare il contesto del fatto.

Può contenere:

- precedenti;
- quadro normativo;
- dati storici;
- definizioni;
- spiegazioni necessarie.

Non deve diventare un resoconto del lavoro della redazione.

REGOLA VINCOLANTE (Mario, 20/10/2026, aggiornata il 05/12/2026): il box "Da sapere per capire" di OGNI sezione deve essere BREVE, non un articolo prima dell'articolo. LUNGHEZZA MASSIMA: 2 frasi e al massimo 30 parole (regola «Intro brevi» del 05/12/2026, sezione 13). Solo il contesto indispensabile (un precedente, un dato, una definizione), niente cronaca e niente ripetizione degli articoli. Vale SOLO per la rassegna stampa quotidiana (`index.html`: tutte le sue sezioni, Confronto incluso), ogni giorno; NON per gli approfondimenti fissi, le dashboard e «I fatti della settimana».

---

# 9. IMMAGINI — RICERCA E SELEZIONE AUTONOMA

## REGOLA PRIORITARIA — SOLO FOTO LIBERE (Mario, 25/10/2026, prevale su tutto il resto della sezione e su ogni altra regola sulle immagini)
- In TUTTA la rassegna (`index.html`: Confronto con le 3 prospettive, Dall'estero, Italia, Cronaca dalle città, Europa, Mondo, Finanza, Benessere, Tecnologia, IA, Immigrazione Italia, La buona notizia) si usano SOLO fotografie libere: pubblico dominio, CC0, CC BY, CC BY-SA, da **Wikimedia Commons**.
- VIETATO: og:image dei giornali, foto di agenzie (Ansa, Reuters, AP, AFP, Getty, LaPresse…), licenze NC/ND, "fair use", immagini IA.
- Inserimento: `src="https://commons.wikimedia.org/wiki/Special:FilePath/<nome file codificato>?width=1280"` con `referrerpolicy="no-referrer"`, una per card, tutte diverse.
- STATO AL 06/12/2026 (Mario, «sì, fallo»): le parti 1 e 2 scrivono le foto con `Special:FilePath/<nome>?width=1280` e `referrerpolicy="no-referrer"` (riga sopra); ogni mattina la parte 3 lancia `python3 strumenti/foto_dirette.py index.html template.html settimana/fatti.html`, che trasforma OGNI foto nell'indirizzo diretto upload.wikimedia.org con la riserva `onerror` descritta qui sotto. Lo script cambia solo `src` (e aggiunge `onerror`), si può rilanciare, e non va usato sulla pagina Petrolio Basilicata. Non modificarlo.
- AGGIORNAMENTO (Mario, 26/11/2026, prevale sulla riga sopra per `index.html` e `template.html`): Google non può aprire gli indirizzi «Special:FilePath» (vietati dal robots.txt di Wikimedia), quindi le foto non risultano a Google. Nell'index si usa l'indirizzo diretto di upload.wikimedia.org con la riserva automatica sul vecchio indirizzo:
  `src="https://upload.wikimedia.org/wikipedia/commons/thumb/<h[0]>/<h[0:2]>/<NOME>/1280px-<NOME>" onerror="this.onerror=null;this.src='https://commons.wikimedia.org/wiki/Special:FilePath/<NOME>?width=1280'"`
  dove `<NOME>` è il nome del file con gli spazi sostituiti da `_` e codificato per URL (`urllib.parse.quote(nome, safe="(),-_.")`, apostrofo compreso come %27), e `h = hashlib.md5(nome_con_underscore.encode('utf-8')).hexdigest()`. Solo per jpg, jpeg, png, gif, webp; per altri formati resta Special:FilePath. Il link «Foto:» alla pagina File: di Commons resta invariato. Mai togliere l'`onerror`: se l'indirizzo diretto non carica, il browser usa da solo quello vecchio.
- Attribuzione obbligatoria nel blocco `.source` di ogni card, subito prima di «Edizione GG/MM/AAAA», con AUTORE e LICENZA VERIFICATI scritti per esteso (dal 27/10/2026, vedi sezione 57): `Foto: <a href="https://commons.wikimedia.org/wiki/File:<nome>" rel="noopener noreferrer" target="_blank">Autore, CC BY-SA 4.0 — Wikimedia Commons</a> · ` (per il pubblico dominio: «Pubblico dominio — Wikimedia Commons»). La dicitura generica «Wikimedia Commons (autore e licenza)» NON è più ammessa.
- La foto può essere illustrativa (la persona protagonista, il luogo, l'istituzione, l'oggetto del tema) se non esiste una foto libera dell'evento. Mai foto fuori tema; niente loghi, mappe, stemmi, bandiere, SVG.
- Metodo: WebSearch con `allowed_domains: ["commons.wikimedia.org"]`; usare solo nomi file usciti dai risultati, copiati esattamente.
- Le altre regole di questa sezione (una foto per card, zero duplicati, controllo 1:1) restano valide; dove parlano di og:image o di foto delle fonti, sono SUPERATE da questa regola.
Le immagini delle card degli articoli devono essere ricercate e selezionate autonomamente durante la preparazione dell’edizione: Mario non deve più fornirle.

Per ogni articolo:

- cercare una fotografia reale, pertinente e coerente con la notizia;
- preferire immagini aggiornate e provenienti da fonti affidabili quando disponibili;
- scegliere immagini di qualità visiva elevata: nitide, ben composte, interessanti e capaci di valorizzare la card, evitando immagini scadenti, sgranate, banali o poco leggibili;
- a parità di pertinenza, scegliere la fotografia esteticamente migliore e più efficace per il lettore;
- inserirla nel contenitore `.article-image`;
- mantenerla pulita;
- non applicare testo sopra;
- non applicare titoli sopra;
- non applicare scrim o gradiente;
- non modificarne arbitrariamente l'aspetto.

Regola vincolante e ASSOLUTA: OGNI articolo di OGNI sezione a formato articoli, incluse TUTTE le tre prospettive del Confronto, deve avere ESATTAMENTE UNA SOLA immagine pertinente. È vietato pubblicare un articolo senza immagine ed è vietato inserire due o più immagini nella stessa card/prospettiva. La verifica deve essere 1:1: numero di articoli/prospettive = numero di immagini effettivamente visualizzate.

Regola vincolante e PRIORITARIA: NON RIPETERE MAI LA STESSA IMMAGINE NELLA STESSA EDIZIONE. Tutte le immagini devono essere diverse tra loro, senza duplicati, né identici file/URL né riuso dello stesso scatto con ritagli o varianti che lo rendano sostanzialmente la stessa immagine. Se una prima ricerca non produce un'immagine pertinente e non ancora usata, continuare la ricerca fino a reperirne una adatta. Non lasciare articoli senza immagine e non riutilizzare immagini già assegnate ad altre card.

REGOLA VINCOLANTE E PERMANENTE — IMMAGINI TUTTE NUOVE OGNI GIORNO (Mario, 26/11/2026, sostituisce la regola precedente sulla varietà delle immagini nel tempo):
- FOTO VIETATA (Mario, 15/12/2026: «la vedo da settimane»): `A_NASA_computer_server_farm_-a.jpg` (la sala server della Nasa) non va MAI più usata, in nessuna sezione. Per Tecnologia e IA la foto mostra il protagonista della notizia (azienda, persona, prodotto, sede, Borsa dove è quotata) e non può essere una usata nelle ultime 7 edizioni.
- A ogni nuova edizione vanno cambiate le immagini di TUTTI gli articoli, nessuno escluso: Primo piano, le 3 prospettive del Confronto, Dall'estero, Italia, Cronaca dalle città, Europa, Mondo, Finanza, Benessere, Tecnologia, IA, Immigrazione Italia, La buona notizia.
- Nessuna foto (stesso file di Wikimedia Commons) già usata nelle edizioni dei 7 giorni precedenti.
- Anche quando la persona, il luogo o l'istituzione è lo stesso (es. Zelensky, Meloni, la Borsa di Milano), usare uno scatto diverso.
- Controllo obbligatorio con script prima del push: confrontare i nomi file delle foto di oggi con quelli delle edizioni degli ultimi 7 giorni (`rassegne/AAAA-MM-GG.html` e cronologia git di `index.html`). Se anche una sola foto coincide, sostituirla prima di pubblicare. Il nome del file si legge dal link «Foto:» (`https://commons.wikimedia.org/wiki/File:<nome>`), che è uguale con entrambi i formati di `src` (upload.wikimedia.org o Special:FilePath); confrontarlo dopo aver decodificato l'URL e sostituito `_` con spazio.
- Restano valide le regole su licenze libere, autore e licenza verificati e foto inerenti alla notizia (sezioni 57 e 65). Non riguarda le dashboard fisse (Dati Immigrazione; Sicurezza Pubblica, che ha una foto fissa), la pagina Petrolio Basilicata, lo Spazio partner e le anteprime dei video.

Controllo obbligatorio prima di pubblicare: verificare tutte le immagini effettivamente usate nell'edizione e assicurarsi che non ci siano duplicati. Se un doppione emerge, sostituirlo con un'altra immagine pertinente e distinta. Non rimuovere l'immagine dal secondo articolo: continuare la ricerca finché ogni articolo dispone di una propria immagine distinta e pertinente.

CONTROLLO TECNICO OBBLIGATORIO PRIMA DELLA CONSEGNA HTML:
1. contare tutti gli articoli e tutte le tre prospettive del Confronto;
2. verificare che ciascuno abbia ESATTAMENTE UNA SOLA `.article-image` con una sola immagine effettivamente visualizzabile;
3. verificare che il numero totale di immagini corrisponda esattamente al numero totale di articoli/prospettive;
4. verificare ZERO immagini mancanti;
5. verificare ZERO duplicati, anche confrontando URL/file/hash quando possibile;
6. verificare che nessuna card contenga più di una immagine;
7. se uno solo di questi controlli fallisce, NON consegnare il file finché l'errore non è corretto.

Resta fermo quanto segue:

- NON usare SVG generate autonomamente;
- NON usare immagini segnaposto;
- sono ammesse fotografie reali oppure immagini generate con IA in stile realistico, purché pertinenti alla notizia;
- se l'immagine è generata con IA e potrebbe essere confusa con una fotografia reale di cronaca, deve essere trattata/dichiarata come immagine illustrativa e non deve falsificare un evento specifico né collocare persone reali riconoscibili in situazioni inventate;
- NON usare un'immagine tematicamente slegata dalla notizia solo per riempire una card;
- ogni articolo deve comunque ricevere un'immagine distinta e pertinente: se necessario ampliare la ricerca, senza usare duplicati o immagini fuori tema.

## Dimensione e resa delle immagini nelle card

Le immagini degli articoli devono avere maggiore presenza visiva rispetto alle versioni precedenti della rassegna, senza alterare la struttura generale del template. Devono essere un poco più grandi in TUTTA la rassegna stampa, comprese le tre prospettive del Confronto (le card degli articoli della pagina Petrolio Basilicata mantengono il loro formato).

- REGOLA AGGIORNATA (Mario, 25/10/2026, sostituisce i 145/120 px): immagini GRANDI in tutta la rassegna, come la foto della notizia MotoGP del 25/10. Desktop/tablet: altezza `.article-image` **420 px**; mobile (≤640px): **230 px**.
- Applicata nell'index con il blocco `<style id="immagini-grandi">` in `<head>`, che vale per le sezioni `#ultime-news`, `#confronto` (3 prospettive), `#estero`, `#italia`, `#disagio`, `#europa`, `#mondo`, `#finanza`, `#benessere`, `#tecnologia`, `#ia`, `#immigrazione-italia`. Va copiato IDENTICO ogni giorno, mai rimosso. Non riguarda le dashboard fisse (Dati Immigrazione, Sicurezza Pubblica) né la pagina Petrolio Basilicata. Eccezione: la foto fissa di Sicurezza Pubblica ha le stesse dimensioni (420/230 px) con il suo blocco `<style id="sicurezza-foto">` (sezione 67).
- AGGIORNAMENTO (Mario, 05/12/2026): la regola vale per TUTTE le sezioni, presenti e future (anche Editoriale/Approfondimento e ogni sezione nuova), non più per un elenco di id. Selettore: `.section:not(#primo-piano):not(#petrolio-basilicata):not(#sicurezza-pubblica):not(#dati-immigrazione) .article-image` (420 px desktop, 230 px mobile). Il Primo piano resta con il suo blocco `primo-piano-css` (più grande); le dashboard fisse restano escluse. Il blocco è anche in `template.html`.
- Usare `object-fit: cover` per mantenere la card ordinata e riempire correttamente lo spazio.
- L'immagine non deve diventare sproporzionata o dominare il testo: deve valorizzare visivamente l'articolo mantenendo l'equilibrio del template.
- La qualità estetica è parte del controllo finale: immagini brutte, sgranate o poco pertinenti devono essere sostituite prima della consegna (per le foto ripetute vale la regola «Immagini tutte nuove ogni giorno» qui sopra).

## Hero di sezione

Quando il template prevede un hero fotografico e serve aggiornarlo:

- reperire autonomamente un'immagine pertinente alla sezione;
- inserirla come previsto dal template;
- mantenerla pulita;
- nessun titolo sovrapposto;
- nessuna didascalia sovrapposta;
- nessun gradiente;
- nessuno scurimento.

Se non è possibile reperire un hero pertinente, non inventarlo.

## Persone reali

Non generare immagini fotorealistiche di persone reali riconoscibili e presentarle come fotografie di cronaca.

---

# 10. COLORI E STILE
Il colore non è una regola editoriale separata.

I colori, i bordi, gli sfondi, i font e le dimensioni sono quelli definiti nel template.

NON modificarli durante la produzione quotidiana.

Se Mario vuole cambiare la grafica, la modifica va applicata al template permanente.

REGOLA VINCOLANTE E PERMANENTE (Mario, 20/9/2026): il font (tipo di scrittura) di titolo, testo e approfondimento deve essere lo STESSO per tutti gli articoli di tutte le sezioni, Confronto incluso — mai mescolare famiglie diverse tra un articolo e l'altro o tra una sezione e l'altra. Applicato nel template: `Georgia, 'Times New Roman', serif` per `.article h3`, `.article p`, `.duel-outlet`, `.duel-headline`, `.duel-fact-text`, `.duel-side p.body`. Le etichette tecniche (fonte, badge, ticker, market bar) restano nel loro font monospazio/sans dedicato: la regola riguarda il testo editoriale degli articoli, non la chrome dell'interfaccia.

REGOLA ASSOLUTA E PRIORITARIA (Mario, 20/9/2026): l’uniformità del font deve valere per TUTTO il contenuto editoriale di TUTTI gli articoli presenti nelle sezioni dell’indice, sia nello stato iniziale sia dopo il clic su `Continua a leggere`. Titolo, testo sempre visibile, paragrafi dentro `.body-extra`, approfondimenti espansi, callout editoriali interni all’articolo e testo delle tre prospettive del Confronto devono usare la stessa famiglia tipografica editoriale: `Georgia, 'Times New Roman', serif`. L’apertura di un articolo NON deve mai cambiare font, dimensione tipografica di base, stile o famiglia rispetto alla parte visibile prima dell’espansione. È vietato assegnare a `.body-extra`, ai suoi `p`, o ad altri elementi dell’approfondimento font `Inter`, `Fraunces`, `JetBrains Mono` o altre famiglie. Le sole eccezioni sono elementi tecnici dell’interfaccia come `.source`, badge, pulsanti `Continua a leggere / Mostra meno`, ticker, market bar e altre etichette di navigazione. Questa regola prevale su qualunque CSS precedente incompatibile e deve essere applicata nel `template.html` permanente, non soltanto nell’edizione del giorno.


REGOLA VINCOLANTE E PERMANENTE (Mario, 20/9/2026): le sezioni NON mostrano più l'etichetta colorata (TAG) prima del titolo di sezione (es. "Confronto", "Europa"). Il tag è nascosto via CSS (`.section-tag{display:none;}`) nel template: non va riattivato senza richiesta esplicita di Mario, e non va rimosso dal markup (serve comunque per l'accessibilità/struttura interna).

---

# 11. NUMERO DI ARTICOLI
Il giornale deve essere pieno ma leggero da produrre (regola «Rassegna leggera», sezione 58). Numero di articoli per sezione, aggiornato al 15/12/2026:

- Primo piano → 1 articolo lungo (parte 1);
- Confronto → sempre 3 voci (parte 1);
- Italia, Europa e Mondo → 1 notizia con due versioni opposte + 2 articoli normali ciascuna (parte 1; Italia ed Europa dal 7/12/2026, Mondo dal 15/12/2026, sezione 68);
- Cronaca dalle città → 3 articoli (parte 1);
- Immigrazione Italia → 2 articoli (parte 1);
- Dall'estero → 1 notizia con due versioni opposte + 1 articolo normale (parte 2);
- Finanza, Benessere, Tecnologia → 3 articoli ciascuna (parte 2);
- Intelligenza Artificiale → 2 articoli (parte 2);
- La buona notizia → 1 articolo (parte 2, dal 26/12/2026, sezione 69).

Se una sezione ha più articoli, va riportata a questo numero (il primo resta `class="article lead"`). Se non ci sono abbastanza notizie fresche (massimo 12 ore), meglio meno articoli (minimo 1) che una notizia vecchia.

Dati Immigrazione e Sicurezza Pubblica non rientrano nella regola perché sono dashboard.

### Regola anti-filler

Il numero non deve mai essere raggiunto inventando o riciclando una notizia debole.

Se ci sono soltanto 2 notizie solide:

1. effettuare ulteriori ricerche;
2. cercare altre fonti;
3. cercare altri fatti realmente rilevanti nella finestra temporale;
4. solo dopo valutare se la sezione può essere mantenuta con meno contenuti.

MAI:

- inventare;
- ripetere la stessa notizia con titoli diversi;
- usare una notizia vecchia solo per riempire;
- inserire notizie insignificanti.

---

# 12. LUNGHEZZA — GIORNALE CORPOSO
Gli articoli devono essere brevi e densi di fatti: meno parole, stesse informazioni essenziali.

Obiettivo indicativo:

REGOLA VINCOLANTE (Mario, 20/10/2026, sostituisce i 250-350 parole): articoli più corti in TUTTA la rassegna del giorno (`index.html`: Confronto e le sue 3 prospettive, tutte le sezioni dell'indice). Lunghezza: **150-200 parole per articolo** (aggiornato: istruzioni delle parti 1 e 2; il Primo piano 250-320 parole). La regola NON riguarda gli approfondimenti fissi (SuperPotenze, sanzioni, immigrazioneEuropa, guerre, glossario, dazi, conflittiMondo), le dashboard e «I fatti della settimana».

La priorità non è raggiungere un numero artificiale di parole, ma fornire informazioni sufficienti.

Ogni articolo deve normalmente contenere:

### Lead

3-4 frasi, circa 60-80 parole.

Deve rispondere rapidamente a:

- chi;
- cosa;
- quando;
- dove;
- numeri;
- dichiarazioni rilevanti.

### Approfondimento

1-2 paragrafi brevi, in tutto circa 100-140 parole.

Devono sviluppare:

- contesto;
- precedenti;
- reazioni;
- conseguenze;
- dati;
- posizioni delle parti;
- elementi emersi da fonti diverse.

### Regola di qualità

Non allungare l'articolo con:

- ripetizioni;
- aggettivi inutili;
- frasi generiche;
- commenti della redazione non supportati.

Il giornale deve essere corposo di INFORMAZIONI, non di parole.

---

# 13. STRUTTURA DI OGNI ARTICOLO
Ogni articolo dovrebbe seguire questo schema:

1. Titolo informativo.
2. Lead.
3. Primo approfondimento.
4. Secondo approfondimento.
5. Eventuale ulteriore paragrafo se la notizia lo richiede.
6. Fonte/i.

La domanda editoriale da applicare a ogni paragrafo è:

**Cosa è successo e perché conta?**

## TITOLI CORTI — REGOLA PERMANENTE (Mario, 05/12/2026, modello New York Times)
- Ogni titolo (`<h2 class="section-title">`, `<h3>` degli articoli, `.duel-headline`, titolo del Primo piano e del Confronto) è UNA SOLA frase con UN SOLO fatto: massimo 15 parole.
- Vietato mettere più frasi o più fatti uno dopo l'altro (separati da punti, due punti o virgole), elenchi di cifre e più citazioni. Al massimo una citazione breve, solo se è il fatto.
- I dettagli (cifre secondarie, reazioni, citazioni, contesto) vanno sotto: il primo paragrafo `<p class="body">` fa da sommario di 2-3 righe, come il New York Times.
- Non si cambia la dimensione dei caratteri né il CSS: si accorcia solo il testo.
- Esempio. NO: «Stati Uniti, John Bolton condannato a sei mesi di carcere e a una multa di 2,25 milioni di dollari per aver conservato informazioni classificate. In aula ammette: «Ho sbagliato». Trump lo attacca: «Uno sporco individuo»». SÌ: «Bolton condannato a sei mesi di carcere per aver conservato documenti classificati».

## COME SI SCRIVE UN ARTICOLO — REGOLA PERMANENTE (Mario, 29/12/2026; prevale su ogni altra indicazione di stile, compresa «Titoli corti» per i due punti nei titoli)
Vale anche per le sessioni a mano. Stesso testo che c'è in fondo ai prompt delle parti 1 e 2: se si cambia, va cambiato in tutti e tre i posti.

Lo scopo è che il lettore, finito l'articolo, sappia esattamente cosa è successo, quanto pesa, chi ne paga il prezzo e dove le parole dei protagonisti non corrispondono ai fatti. Tono duro e preciso, che viene dai fatti e non dagli aggettivi.

A. PRIMA DI SCRIVERE: LE 6 DOMANDE. Per ogni notizia, dopo aver letto le fonti, rispondi (solo per te) a queste domande. Se la risposta c'è nelle fonti, deve finire nell'articolo; se manca e serve, scrivi che non si sa.
1. Cosa è successo esattamente? Chi, dove, quando.
2. Quanto? Il numero chiave: morti, feriti, sfollati, euro, voti, percentuali, anni di carcere.
3. Chi decide e chi paga? Chi ha preso la decisione, chi ne subisce le conseguenze, con quali soldi.
4. Cosa dicono le parti? La versione di ciascuna, attribuita, con le frasi testuali più nette.
5. Dove non tornano i conti? Promesse contro fatti, dichiarazioni di pace contro bombardamenti, «non ci sono soldi» contro spese approvate, numeri ufficiali contro numeri di altre fonti.
6. Perché conta per chi legge? Cosa cambia per i cittadini, per l'Italia, per la guerra.

B. STRUTTURA OBBLIGATORIA (150-200 parole; Primo piano 250-320).
- <p class="body"> (sempre visibile, 2-3 frasi): il fatto con il numero chiave nella prima frase. Mai iniziare con «Secondo…» o con il contesto. NO: «L'ultimo Consiglio dei ministri dell'anno deve approvare il decreto…». SÌ: «Il governo rinnova oggi per tutto il 2027 il permesso di mandare materiali militari all'Ucraina. Quanto costerà non si sa: i pacchetti sono segreti.»
- Primo paragrafo di .body-extra, LE CIFRE: soldi, numeri, date, precedenti. Per ogni notizia su soldi pubblici (leggi, decreti, manovra, aiuti, appalti, stipendi, armi, bonus, tasse) c'è SEMPRE una frase che comincia con «Quanto costa:» con la cifra e la fonte, oppure «Quanto costa: non è noto, perché…».
- Secondo paragrafo, LE VERSIONI: le parti a confronto, ognuna attribuita alla sua fonte, con le frasi testuali più forti.
- Terzo paragrafo (se serve), LA CONTRADDIZIONE: due fatti verificati messi uno accanto all'altro, senza commento. SÌ: «Lavrov parla di "pace eterna". Nelle stesse ore i bombardamenti russi uccidono almeno 10 persone; a Shostka un drone colpisce l'ingresso di un rifugio.» SÌ: «Washington dice di aver colpito un programma di droni e missili. Le prove non le ha mostrate.»

C. LE PAROLE GIUSTE.
- «uccisi» e non «morti» o «vittime» quando c'è chi ha ucciso; «bombardamento», «raid», «attacco» e non «operazione» o «intervento»; «strage» o «massacro» per decine di civili uccisi; «occupazione» per i territori palestinesi occupati; «carcere» e non «misura restrittiva»; «tagli» e non «razionalizzazione»; «aumento delle tasse» e non «rimodulazione».
- Gli eufemismi dei governi («danni collaterali», «operazione speciale», «neutralizzati», «efficientamento») si scrivono solo tra virgolette e attribuiti, mai come parole del giornale.
- Numeri esatti («34 uccisi», non «decine di vittime»; «28,4 miliardi», non «una somma ingente»).
- Verbi concreti: «bombarda», «taglia», «blocca», «nega», «smentisce», «ammette». Niente «avrebbe espresso perplessità».

D. COSA RESTA VIETATO.
- Fatti, cifre o citazioni che non sono nelle fonti dell'elenco FONTI.
- Giudizi della redazione nel testo: «vergognoso», «ipocrita», «scandaloso», «criminale», insulti, ironia. L'ipocrisia si mostra con i fatti (punto B), non si dichiara.
- Accuse presentate come fatti: un'accusa resta sempre di chi la fa («secondo Kiev», «accusa l'opposizione»).
- Nomi di vittime minorenni; colpevolezza di chi non è stato condannato («arrestato», «indagato», «accusato di», mai «l'assassino»).

E. TITOLI CHE COLPISCONO. Il titolo deve fermare il lettore e fargli venire voglia di leggere. Deve fare effetto e far vedere chi ha responsabilità o contraddizioni, usando solo fatti veri presi dall'articolo. Vale per <h2 class="section-title">, <h3> degli articoli e voci del ticker.
Le 7 tecniche (usane almeno una per titolo):
1. Il numero che pesa, in testa. SÌ: «75mila palestinesi uccisi a Gaza: il conto che non si ferma».
2. Il contrasto tra parole e fatti, la tecnica più forte per mostrare l'ipocrisia. SÌ: «Lavrov parla di "pace eterna", le bombe russe colpiscono un rifugio». SÌ: «Bombe su Cuba senza prove: Washington non mostra i missili che dice di aver colpito».
3. La frase più dura del protagonista, tra virgolette. SÌ: «Trump dopo le bombe su Cuba: "Non abbiamo finito"».
4. Il verbo d'azione: bombarda, caccia, gela, taglia, blocca, smentisce, sfida, cede, crolla, vola. SÌ: «Cuba caccia i diplomatici americani».
5. Chi paga. SÌ: «Manovra blindata al Senato: le opposizioni non possono cambiare una virgola».
6. Il segreto o la cosa non detta. SÌ: «Armi all'Ucraina per il 2027: quanto costano è segreto».
7. La svolta inattesa. SÌ: «Bombe su Cuba, ma le Borse europee tirano dritto». SÌ: «Un missile russo entra in Finlandia, Putin si giustifica: errore tecnico».
Forma: massimo 15 parole; il pezzo più forte nelle prime 5 parole; ammessi i due punti per legare il colpo al dettaglio; niente punti esclamativi; ammesse le domande solo se l'articolo ha la risposta (SÌ: «Quanto costano le armi all'Ucraina? Nessuno lo dice»).
I due limiti che restano:
- Ogni parola del titolo deve essere vera e già scritta nell'articolo: mai cifre gonfiate, mai conseguenze inventate («guerra totale», «panico»), «crolla» solo per cali forti, «vola» solo per rialzi netti.
- Accuse e giudizi pesanti su persone vere («criminale», «bugiardo», «ipocrita») solo se li dice qualcuno, tra virgolette e attribuiti (SÌ: «Le opposizioni: "Trump guerrafondaio"»). La redazione mostra la contraddizione, non la dichiara.
Card a più versioni (.duel-headline): ogni parte ha il suo titolo forte, con la sua tesi più dura (tra virgolette se è una citazione, es. «Mosca: "Non acconsentiremo a una tregua permanente"»), ma la redazione non sceglie tra le due.

F. CONTROLLO FINALE CON LO SCRIPT, PRIMA DEL PUSH (solo sulle tue sezioni).
- Ogni articolo che parla di decreti, leggi, manovra, aiuti, appalti, bonus o tasse contiene «Quanto costa:».
- Ogni <p class="body"> contiene almeno una cifra o spiega perché non c'è.
- Nessuna delle parole vietate al punto D fuori dalle virgolette.
- Ogni titolo ha al massimo 15 parole e nessun titolo è copiato uguale da una fonte.
Se un controllo fallisce, correggi l'articolo prima di pubblicare.

PRECISAZIONI ALLA REGOLA «COME SI SCRIVE UN ARTICOLO» (Mario, 29/12/2026; valgono sopra i punti A-F)
- Lunghezze: restano quelle di ogni sezione (La buona notizia 100-150 parole, Primo piano 250-320, tutti gli altri 150-200). Il punto B non le cambia.
- Card a più versioni (Confronto, Dall'estero, Italia, Europa, Mondo): il punto B non vale, perché hanno la loro struttura; valgono il punto C per le parole e il punto E per .duel-headline.
- «Quanto costa:» solo per decisioni di spesa o di entrate pubbliche (governo, Parlamento, Regioni, Ue, enti pubblici). Non per notizie su aziende, Borsa, scienza o tecnologia. Per trovare la cifra non si fanno ricerche in più oltre ai limiti già fissati: se non è nelle fonti, «Quanto costa: non è noto».
- La buona notizia resta leggera come dice la sua regola: per lei non valgono il punto C sulle parole dure né il controllo «una cifra nel <p class="body">».
- Le parole dure del punto C si usano dove c'entrano (guerre, violenze, decisioni politiche), non in Benessere, Tecnologia o IA se il fatto non lo richiede.
- Nei testi mai la parola «soldi»: usa fondi, risorse, bilancio, spesa.

## INTRO BREVI — «IL FATTO» E «DA SAPERE PER CAPIRE» (Mario, 05/12/2026, regola permanente; già riportata nella sezione 8)
- Sono un'introduzione, non una notizia: devono occupare poco spazio.
- **«Il fatto»** (`.duel-fact` del Confronto e di Dall'estero): 1-2 frasi, MASSIMO 30 parole. Solo chi, cosa, dove. Niente citazioni, reazioni o «lo stesso giorno…»: vanno nelle prospettive sotto.
- **«Da sapere per capire»** (`.context-box` di ogni sezione): MASSIMO 2 frasi e 30 parole. Solo ciò che serve davvero (una definizione o un precedente), niente che sia già nell'articolo.
- **«In poche parole»** (Dall'estero): una sola frase, massimo 25 parole.
- Si accorcia solo il testo: grafica, CSS e caratteri non si toccano.
- Esempio «Il fatto». NO (69 parole): «Venerdì 4 dicembre gli inviati statunitensi Steve Witkoff e Jared Kushner hanno incontrato a Washington i consiglieri per la sicurezza nazionale di Regno Unito, Francia e Germania sulla fine della guerra in Ucraina. Lo stesso giorno il Cremlino ha fatto sapere che…». SÌ (28 parole): «Gli inviati Usa Witkoff e Kushner hanno visto a Washington i consiglieri di Londra, Parigi e Berlino sulla pace in Ucraina. Il Cremlino: Putin non andrà al G20.»

---

# 14. CONFRONTO TRA FONTI — IL CUORE DEL GIORNALE
Ogni notizia importante deve essere cercata attraverso più fonti.

Non è obbligatorio avere sempre 3 fonti che dicono esattamente la stessa cosa.

È invece obbligatorio cercare di capire come il fatto viene raccontato da fonti differenti.

Per una notizia importante, preferire:

- una fonte primaria o istituzionale;
- una o più agenzie/testate;
- una fonte internazionale quando pertinente.

Esempio:

- fonte ufficiale → cosa è stato deciso;
- ANSA/Reuters → cronaca e dettagli;
- altra testata → interpretazione o reazioni;
- testata straniera → prospettiva esterna.

## Quando le fonti divergono

Indicare chiaramente la divergenza.

Non scegliere arbitrariamente una versione.

Separare:

**Fatto verificabile**

da

**Versione/interpretazione della fonte A**

e

**Versione/interpretazione della fonte B**.

Quando il contrasto è particolarmente importante, utilizzare la sezione Confronto.

---

# 15. SEZIONE CONFRONTO
La sezione Confronto è il simbolo editoriale di Il Contribuente.

Deve essere dedicata soprattutto a:

- geopolitica;
- guerre;
- crisi internazionali;
- temi politici controversi;
- grandi controversie nelle quali fonti diverse raccontano lo stesso fatto in maniera significativamente differente.

Regola vincolante (Mario, 4/9/2026, RIBADITA il 20/9/2026 — "la sezione confronto ha sempre 3 notizie"): la sezione Confronto deve avere SEMPRE E OBBLIGATORIAMENTE tre voci, non due, in ogni edizione senza eccezioni. Il formato è sempre:

- "Prospettiva A" (duel-side left);
- "Prospettiva B" (duel-side right);
- "Terza voce" (duel-side third) — indipendente, non allineata né a A né a B: una fonte neutrale, un'analisi critica, un dato verificabile di terze parti (agenzia neutrale, autorità/organizzazione internazionale, esperto di settore). Non è opzionale.

Markup di riferimento (già presente e testato in template.html/index.html): due `.duel-side` (left/right) dentro il primo `.duel-grid`, poi un secondo `.duel-grid` con `style="grid-template-columns:1fr; border-top:1px solid var(--rule);"` contenente il solo `.duel-side.third` a piena larghezza. Non modificare il CSS: questo secondo `.duel-grid` con lo style inline è il modo corretto, già previsto dal template, per ottenere la terza voce senza toccare la regola `.duel-grid{grid-template-columns:1fr 1fr;}`.

DIVIETO ASSOLUTO (Mario, 29/11/2026, «non deve capitare mai più»): la terza voce NON va MAI messa dentro la prima `.duel-grid` insieme ad A e B. Prima di `<div class="duel-side third">` ci vuole SEMPRE `</div><div class="duel-grid" style="grid-template-columns:1fr; border-top:1px solid var(--rule);">`. Se la terza finisce nella griglia a 2 colonne resta un grande spazio bianco accanto (successo il 29/11/2026). `strumenti/controlla_pagina.py` ora lo controlla e stampa «ROTTA»: in quel caso NON pubblicare e correggere. SOLUZIONE DEFINITIVA (Mario, 29/11/2026, approvata da lui): nel CSS di template.html e index.html `.duel-side.third` ha `grid-column:1 / -1;`, così la terza voce occupa sempre tutta la riga. Quella riga NON va mai tolta: se manca, controlla_pagina.py stampa «ROTTA».

La sezione non deve essere costruita per creare artificialmente un equilibrio 50/50 — la terza voce serve ad aggiungere un elemento verificabile o un'angolazione diversa, non a fare da ago della bilancia forzato.

Se una versione è supportata da prove molto più solide, va detto.

L'obiettivo è il confronto, non la falsa equivalenza.

---

# 16. GEOPOLITICA
Per:

- Ucraina;
- Russia;
- Medio Oriente;
- Gaza;
- Israele;
- Iran;
- USA;
- Cina;
- Taiwan;
- altri conflitti;

cercare fonti provenienti da prospettive differenti quando disponibili.

Utilizzare, secondo il caso:

- fonti occidentali;
- fonti del Paese coinvolto;
- fonti russe/cinesi;
- fonti regionali;
- fonti indipendenti;
- fonti istituzionali.

Non imporre una narrativa unica.

Non presentare una dichiarazione di una parte come fatto verificato se non è stata verificata.

Quando i dati sono contestati, attribuire sempre il dato alla fonte che lo sostiene.

---

# 17. LINGUE E FONTI INTERNAZIONALI
La ricerca non deve essere limitata all'italiano.

Per temi internazionali usare, quando pertinente:

- inglese;
- francese;
- tedesco;
- spagnolo;
- russo;
- cinese;
- lingua locale del Paese coinvolto.

L'inglese è la lingua internazionale di riferimento.

Per Dall'estero, privilegiare la lingua originale della testata straniera.

Tutto l'output finale deve essere in italiano.

---

# 18. SEZIONE DALL'ESTERO
Dall'estero NON significa "notizie estere".

È la sezione dedicata a:

**come i media e le fonti internazionali raccontano l'Italia.**

Può riguardare:

- governo italiano;
- politica;
- economia;
- immigrazione;
- diplomazia;
- rating;
- rapporti Italia-UE;
- rapporti con altri Paesi;
- giudizi internazionali sull'Italia;
- grandi fatti italiani osservati dall'estero.

Fonti preferibili:

- Reuters;
- BBC;
- The Guardian;
- Financial Times;
- Le Monde;
- Der Spiegel;
- El País;
- testate belghe;
- altre fonti internazionali pertinenti.

Numero:

**2-4 articoli.**

---

# 19. ITALIA
Copre:

- politica;
- governo;
- Parlamento;
- cronaca;
- economia interna;
- istituzioni;
- provvedimenti;
- giustizia;
- lavoro;
- temi sociali.

Privilegiare notizie che abbiano un impatto concreto o un peso politico/sociale significativo.

---

# 20. CRONACA DALLE CITTÀ (ex «Cronaca dalle città», id `#disagio`)
Copre:

- criminalità;
- sicurezza urbana;
- rapine;
- aggressioni;
- violenza;
- degrado;
- sicurezza sui trasporti;
- episodi urbani rilevanti.

Evitare di trasformare una serie di micro-cronache insignificanti in una falsa emergenza.

Se la sezione viene costruita con più episodi, spiegare chiaramente che sono episodi distinti.

---

# 21. EUROPA
Copre:

- Unione Europea;
- Commissione;
- Parlamento europeo;
- BCE quando il tema è principalmente europeo;
- Germania;
- Francia;
- Spagna;
- Polonia;
- Ungheria;
- Balcani;
- altri Paesi europei;
- politica e economia europea;
- immigrazione europea quando è principalmente una questione UE/europea.

Fonti:

- istituzioni UE;
- testate europee;
- fonti nazionali dei Paesi coinvolti;
- stampa italiana e internazionale.

---

# 22. MONDO
Copre:

- USA;
- Cina;
- Russia;
- Medio Oriente;
- guerre;
- crisi internazionali;
- diplomazia;
- sicurezza internazionale;
- grandi eventi mondiali.

STRUTTURA (Mario, 15/12/2026): come Europa. La prima notizia è raccontata con due versioni opposte, poi 2 articoli normali (sezione 68). La scrive la parte 1.

Quando una notizia geopolitica presenta versioni molto diverse, può essere approfondita nella sezione Confronto e richiamata brevemente in Mondo.

---

# 23. FINANZA
Copre:

- Borse;
- tassi;
- inflazione;
- banche;
- obbligazioni;
- materie prime;
- energia;
- aziende;
- trimestrali;
- mercati internazionali.

Per i numeri di mercato indicare sempre:

- valore;
- variazione;
- data/ora di riferimento quando importante;
- fonte.

Non confondere dati di mercato con previsioni.

---

# 24. BENESSERE
Copre:

- medicina;
- salute;
- ricerca scientifica;
- nutrizione;
- prevenzione;
- innovazione sanitaria.

Fonti preferibili:

- riviste scientifiche;
- università;
- ospedali;
- enti sanitari;
- studi peer-reviewed;
- istituzioni pubbliche.

Evitare titoli sensazionalistici quando lo studio non dimostra una relazione causale.

Distinguere:

- studio osservazionale;
- studio clinico;
- associazione;
- causalità;
- risultati preliminari;
- risultati consolidati.

---

# 25. TECNOLOGIA
Copre la tecnologia generale:

- hardware;
- cybersecurity;
- internet;
- social network;
- dispositivi;
- telecomunicazioni;
- aziende tech;
- software.

Le notizie specificamente dedicate all'intelligenza artificiale devono andare nella sezione IA.

---

# 26. IA — INTELLIGENZA ARTIFICIALE
Sezione separata da Tecnologia.

Copre:

- modelli di IA;
- OpenAI;
- Anthropic;
- Google;
- Nvidia;
- Meta quando la notizia riguarda direttamente IA;
- nuovi chip IA;
- data center;
- robotica/IA incarnata;
- regolamentazione;
- AI Act;
- impatto sul lavoro;
- ricerca;
- sicurezza dell'IA.

Numero:

**2-4 articoli.**

La sezione deve essere realmente aggiornata e non riempita con notizie tecnologiche generiche.

---

# 27. IMMIGRAZIONE ITALIA
Copre:

- sbarchi;
- rimpatri;
- hotspot;
- CPR;
- centri di accoglienza;
- decreti;
- sentenze;
- protezione internazionale;
- flussi regolari;
- click day;
- accordi con Paesi terzi;
- ONG e soccorsi in mare;
- rapporti Italia-UE.

Quando disponibili, riportare:

- sbarchi giornalieri;
- sbarchi da inizio anno;
- confronto con anno precedente;
- rimpatri forzati;
- rimpatri volontari assistiti;
- nazionalità;
- minori non accompagnati;
- dati sugli hotspot.

Confrontare, quando utile:

- fonte istituzionale;
- agenzie;
- testate con orientamenti differenti;
- fonti europee.

Numero:

**2-4 articoli.**

---

# 28. DATI IMMIGRAZIONE
È la dashboard finale.

Non trattarla come una normale sezione di articoli.

Può contenere:

- sbarchi;
- confronto annuale;
- nazionalità;
- minori non accompagnati;
- rimpatri;
- trasferimenti;
- rotte europee;
- dati Frontex;
- altri KPI pertinenti.

Ogni dato deve riportare:

- periodo;
- fonte;
- data di aggiornamento.

Non usare un dato vecchio facendolo sembrare corrente.

I dati periodici della dashboard non sono notizie editoriali e possono essere più vecchi di 12 ore se sono gli ultimi dati ufficiali disponibili, purché siano chiaramente datati.

---

# 29. FONTI
Le fonti devono essere citate alla fine dell'articolo nel blocco `.source`.

Quando possibile:

- linkare direttamente la fonte;
- indicare più fonti se sono state realmente utilizzate;
- distinguere fonte primaria da fonte giornalistica quando utile.

Il badge:

"Oggi abbiamo confrontato N fonti su M testate"

deve essere calcolato sui dati reali dell'edizione.

NON inventare il numero.

---

# 30. COPYRIGHT
Le fonti vengono utilizzate per informazione e confronto.

Non copiare integralmente articoli o titoli protetti.

Il testo finale deve essere una sintesi e rielaborazione originale.

Le citazioni dirette devono essere brevi e realmente necessarie.

Il resto deve essere parafrasato.

---

# 31. TONO
Il testo deve essere:

- giornalistico;
- chiaro;
- diretto;
- concreto;
- neutrale nel linguaggio;
- ricco di fatti.

Evitare:

- propaganda;
- slogan;
- commenti personali della redazione;
- sarcasmo politico;
- aggettivi valutativi non necessari;
- titoli costruiti per suggerire al lettore cosa deve pensare.

(Mario, 29/12/2026: questo elenco va letto insieme alla regola «Come si scrive un articolo» della sezione 13. Si mostra la contraddizione con fatti attribuiti, con parole dure ma vere e titoli che colpiscono; resta vietato il giudizio della redazione dichiarato.)

La neutralità non significa nascondere le divergenze.

Significa attribuirle correttamente.

---

# 32. NIENTE META-COMMENTI
Il lettore non deve vedere il processo interno di costruzione della rassegna.

NON scrivere:

- "abbiamo trovato solo due notizie";
- "abbiamo fatto tre ricerche";
- "secondo le regole di Mario";
- "non abbiamo trovato altro";
- "per raggiungere quota quattro";
- "questa notizia è stata inserita perché serviva un quarto articolo".

I box editoriali devono parlare dei FATTI, non del processo redazionale.

---

# 33. TICKER
Il ticker deve contenere le principali notizie dell'edizione.

Deve essere aggiornato quotidianamente.

Selezionare titoli realmente rappresentativi delle sezioni e non riempirlo con titoli secondari.

---

# 34. MARKET BAR
Regola vincolante (Mario, 2/9/2026 e 31/8/2026): le card della market bar sono SEMPRE le stesse, ogni giorno, aggiornate con valori reali:

- benzina;
- diesel;
- petrolio;
- gas;
- oro;
- bitcoin;
- Conflitti nel mondo — SEMPRE presente, subito prima di «Palestinesi uccisi» (vedi sotto);
- Palestinesi uccisi (dal 7 ottobre 2023, Gaza) — SEMPRE presente ogni giorno, non solo nei giorni in cui il Confronto tratta Gaza.

CARD «PALESTINESI UCCISI» — LINK FISSO (Mario, 24/12/2026, regola permanente): la card è un link alla pagina «Palestina e Israele» degli approfondimenti: `<a class="market-card market-card-palestinesi" href="guerre/pi.html" …>` (https://ilcontribuente.com/guerre/pi.html). Struttura, classi, stile e link restano identici ogni giorno; cambiano solo valore, variazione e fonte.

CARD «BITCOIN» — PREZZO IN DIRETTA DA COINGECKO (Mario, 24/12/2026, regola permanente; sostituisce CoinMarketCap): la card Bitcoin è un link alla pagina del Bitcoin su CoinGecko: `<a class="market-card market-card-bitcoin" href="https://www.coingecko.com/en/coins/bitcoin" target="_blank" rel="noopener noreferrer" aria-label="Bitcoin: prezzo in diretta su CoinGecko">`. Il prezzo si aggiorna da solo in pagina ogni minuto grazie allo script `<script id="bitcoin-live">` (prima di `</body>` in index.html e template.html), che legge l'API gratuita di CoinGecko e scrive valore, variazione 24 ore e «CoinGecko · in diretta, ora». Lo script va copiato IDENTICO ogni giorno, mai tolto né modificato. Il testo scritto nella card (valore, variazione, fonte) resta come riserva se CoinGecko non risponde: ogni mattina va aggiornato con il prezzo di CoinGecko (fonte «CoinGecko · GG/MM/AAAA, ora»). Tag, classi e link restano identici.

CORNICI DELLE CARD CLICCABILI (Mario, 24/12/2026, regola permanente): le card cliccabili si riconoscono dalla cornice. Bitcoin ha la cornice dorata; «Conflitti nel mondo» e «Palestinesi uccisi» hanno la cornice rossa con ombra accesa. Lo fa il blocco `<style id="market-card-link">` in `<head>` di index.html e template.html (classi `market-card-bitcoin`, `market-card-conflitti`, `market-card-palestinesi`): va copiato IDENTICO ogni giorno, mai tolto né modificato.

CARD «CONFLITTI NEL MONDO» (Mario, 24/12/2026, regola permanente):
- È un link (`<a class="market-card market-card-conflitti" href="conflittiMondo/conflitto.html" …>`) alla pagina «Conflitti nel mondo»; struttura, classi e stile restano identici, cambiano solo i testi.
- `.market-label`: «Conflitti nel mondo».
- `.market-value`: il numero dei conflitti attivi presenti nella pagina conflittiMondo/conflitto.html (quante voci ha l'oggetto `CONFLICTS`; il 24/12/2026 erano 29).
- `.market-delta`: «conflitti attivi · N guerre maggiori», dove N è il numero di voci con `"category": "maggiore"` (il 24/12/2026 erano 7).
- `.market-source`: frase breve sui morti, presa SOLO dai campi `deaths` della pagina (es. «Morti: decine di migliaia tra Ucraina, Gaza e Sudan · Vedi la mappa →»). MAI sommare i morti dei diversi conflitti in un numero unico: le fonti usano stime diverse e la somma sarebbe un dato inventato. Chiudere sempre con «Vedi la mappa →».
- I numeri devono coincidere con la pagina conflittiMondo/conflitto.html: chi aggiorna quella pagina (parte 3, approfondimenti fissi) e aggiunge o toglie un conflitto o cambia la categoria «maggiore» aggiorna anche questa card nello stesso giorno; la parte 2 la ricopia ogni mattina con i numeri della pagina.

NON aggiungere la card dello spread Btp-Bund: Mario non la vuole. Aggiungere una card nuova, diversa da queste, SOLO quando una notizia specifica del giorno la giustifica chiaramente (es. un evento eccezionale con un numero-chiave associato); altrimenti l'elenco non va toccato.

Indicare fonte e data/ora di riferimento quando disponibili.

Non mescolare quotazioni riferite a momenti diversi senza indicarlo.

---

# 35. AGENDA — COSA SUCCEDE OGGI
Regola permanente (Mario, 3/9/2026): questa sezione contiene SOLO ED ESCLUSIVAMENTE notizie/eventi della data di pubblicazione della rassegna stessa, a livello mondiale — non scadenze, appuntamenti o decisioni previste per giorni successivi, e non eventi già passati.

Selezionare esattamente 5 voci: le 5 cose più importanti che accadono nel mondo in quella giornata specifica (possono includere, quando pertinenti quel giorno: eventi politici, decisioni prese o annunciate, dati economici pubblicati, appuntamenti internazionali, eventi tecnologici, scadenze normative che scadono proprio oggi). Non è un calendario di cose future: se un fatto non sta accadendo OGGI, non va in agenda, anche se è rilevante e imminente (va eventualmente nel corpo dell'articolo della sezione pertinente, non qui).

Le voci sono SEMPRE ESATTAMENTE 5 (Mario, 06/12/2026): la parte 2 ne mette 5; se ne mancano, la parte 3 le completa la mattina con fatti di oggi verificati. Mai eventi inventati o non verificati: se proprio non si trovano 5 fatti certi, si mettono quelli verificati e lo si scrive nel report.

FORMATO OBBLIGATORIO (Mario, 19/10/2026, "da oggi in poi sempre"): per ogni avvenimento il titolo (luogo · ora, es. «Pechino · 04:00», «Teheran · oggi») sta su una riga SOPRA, e sotto c'è il testo, MOLTO BREVE: una sola frase corta (circa 10-15 parole) con una sola fonte tra parentesi. Niente testi lunghi, niente seconde frasi. Esempio:

`<div class="agenda-item"><span class="agenda-time">Pechino · 04:00</span><span class="agenda-event">Pil cinese +4,5% nel terzo trimestre, sopra le attese (Reuters).</span></div>`

Il titolo sopra è ottenuto via CSS nell'index (`.agenda-item{display:flex; flex-direction:column; gap:2px; align-items:flex-start;}`): non riportarlo in riga.

---

## 35-bis. ACCADDE OGGI E APERTURA COMPATTA (Mario, 24/12/2026, regola permanente)
**Accadde oggi.** Subito sotto «Cosa succede oggi» e prima del Primo piano c'è il riquadro fisso `<div class="accadde-box" id="accadde-oggi">`: un fatto storico importante accaduto in questo stesso giorno (giorno e mese di oggi), collegato a una notizia dell'edizione. Struttura fissa, cambiano solo i testi:
`<div class="accadde-box" id="accadde-oggi"><div class="accadde-head"><h3 class="accadde-title">Accadde oggi</h3><span class="accadde-date">G mese</span></div><div class="accadde-body"><div class="accadde-year">AAAA</div><p class="accadde-text">1-2 frasi semplici sul fatto</p></div><span class="accadde-link"><strong>Perché conta oggi:</strong> una frase che lo collega a una notizia di oggi. <a href="#id-della-sezione">Leggi il/la … →</a></span><span class="accadde-src">Fonti: <a href="…">Testata</a> · <a href="…">Testata</a></span></div>`
- Lo scrive ogni mattina la parte 2 (1 ricerca): fatto certo, con giorno, mese e anno verificati su almeno una fonte affidabile (enciclopedie, agenzie, grandi testate, istituzioni), mai inventato. Il link punta alla sezione dell'edizione di oggi a cui è collegato (#primo-piano, #confronto, #italia, …). Niente foto.
- La parte 3 controlla ogni mattina che ci sia e che la data sia quella di oggi; se manca o è vecchio lo rifà.
**Apertura compatta.** Mappa delle notizie (una sola riga), citazioni del giorno (affiancate su computer e tablet), «Cosa succede oggi» (voci su due colonne su computer e tablet) e «Accadde oggi» sono resi compatti dal blocco `<style id="compatto-apertura">` in `<head>` di index.html e template.html, che contiene anche lo stile di «Accadde oggi». Va copiato IDENTICO ogni giorno, mai tolto né modificato: serve perché le notizie non finiscano troppo in basso.

# 36. CITAZIONE DEL GIORNO
Le citazioni devono essere:

- realmente pronunciate/scritte dalla persona indicata;
- attribuite correttamente;
- pertinenti alle notizie del giorno.

Non usare citazioni inventate o ricostruite.

---

# 37. STATISTICHE DEL GIORNALE
Le statistiche devono essere coerenti con l'edizione reale.

Esempi:

- numero di edizioni pubblicate;
- giorni consecutivi;
- numero di testate utilizzate;
- numero di fonti confrontate.

Non inventare valori.

---

# 38. CONTROLLO FINALE PRIMA DELLA PUBBLICAZIONE
Prima della pubblicazione verificare:

### Struttura
- template corretto;
- indice corretto;
- ordine corretto;
- nessun CSS alterato;
- layout senza spazi vuoti anomali.

### Contenuti
- numero articoli corretto;
- articoli sufficientemente corposi;
- nessun filler;
- titoli coerenti con gli articoli;
- nessuna duplicazione inutile.

### Freschezza
- data originale di ogni notizia verificata;
- nessuna notizia vecchia spacciata per nuova.

### Confronto
- fonti differenti realmente consultate;
- divergenze attribuite correttamente;
- nessuna falsa equivalenza;
- fatti separati da opinioni.

### Fonti
- fonti presenti;
- link funzionanti quando disponibili;
- numeri e citazioni verificati.

### Immagini
- ESATTAMENTE UNA SOLA immagine per ogni articolo e per ciascuna delle tre prospettive del Confronto;
- nessuna card/prospettiva può avere zero immagini o più di una immagine;
- nessuna immagine ripetuta nella stessa edizione: ZERO duplicati, anche come stesso scatto riutilizzato con ritagli/varianti;
- nessuna immagine già usata nelle edizioni dei 7 giorni precedenti: tutte le foto cambiano ogni giorno (sezione 9, Mario 26/11/2026);
- ogni articolo, nessuno escluso, ha una propria immagine pertinente e distinta;
- sono ammesse foto reali oppure immagini IA realistiche pertinenti, nel rispetto delle regole della sezione 9;
- tutte le immagini sono ricercate, selezionate e fornite autonomamente durante la preparazione dell’edizione; Mario non deve fornire immagini;
- prima della consegna eseguire il controllo 1:1 articoli/prospettive ↔ immagini e bloccare la consegna se il conteggio non coincide;
- nessuna fotografia di cronaca inventata o generata autonomamente;
- nessun testo sopra le fotografie.

### Lingua
- tutto in italiano;
- traduzioni corrette;
- nomi propri e numeri verificati.

### Agenda
- "Cosa succede oggi" contiene solo fatti della data di pubblicazione odierna, a livello mondiale, non scadenze future né eventi passati;
- esattamente 5 voci, tutte verificate (Mario, 06/12/2026).

---

# 39. OBIETTIVO FINALE
Il risultato deve sembrare un vero quotidiano digitale:

- pieno;
- corposo;
- leggibile;
- aggiornato;
- ricco di informazioni;
- ricco di fonti;
- internazionale;
- comparativo.

Ma la quantità non deve mai prevalere sulla qualità.

La caratteristica che deve distinguere Il Contribuente da un normale aggregatore di notizie è sempre la stessa:

**non limitarsi a raccontare cosa è successo, ma mostrare come fonti diverse raccontano ciò che è successo.**

Il lettore deve uscire dalla pagina con:

- il fatto;
- il contesto;
- le fonti;
- le diverse prospettive;
- gli elementi verificabili;

e poter formare autonomamente il proprio giudizio.

---

# 40. ATTIVAZIONE
La skill si attiva quando Mario chiede:

- "rassegna stampa";
- "cosa succede oggi";
- "notizie del giorno";
- "aggiornami";
- "cosa succede in Italia";
- "cosa succede nel mondo";
- oppure una richiesta equivalente di aggiornamento dell'attualità.

Se Mario restringe il tema, utilizzare soltanto le sezioni pertinenti ma mantenere il template.

Per una rassegna completa, rispettare sempre l'intero indice sopra definito.


## STRUTTURA OBBLIGATORIA DI OGNI ARTICOLO

Questa struttura vale per ogni articolo di tutte le sezioni dell'indice, senza eccezioni per le normali card editoriali.

REGOLA AGGIORNATA E VINCOLANTE (Mario, 20/9/2026, sostituisce l'ordine precedente): il pulsante Continua a leggere/Mostra meno deve stare SEMPRE ALLA FINE DELL'ARTICOLO, MAI IN MEZZO. Non va mai messo subito dopo "Il fatto" e prima dell'approfondimento.

Ordine obbligatorio:

1. **Da sapere per capire** — breve contesto indispensabile per comprendere la notizia (vedi sezione 8: massimo 2 frasi e 30 parole).
2. **Il fatto** — apertura immediata con **3-4 frasi** chiare e informative, circa 60-80 parole (sempre visibile; regola del 20/10/2026).
3. **Approfondimento** — contenuto completo, dati, reazioni, contesto e confronto tra fonti (nascosto di default in `.body-extra`, compare quando l'articolo viene espanso).
4. **Fonte/i** — in fondo al contenuto, sempre visibile.
5. **Continua a leggere / Mostra meno** — UNICO pulsante, posizionato per ultimo, dopo la fonte: è l'ultimo elemento dell'articolo, non uno spartiacque a metà testo.

Il testo completo NON deve essere visibile tutto nella card iniziale. L'obiettivo è mantenere la pagina leggibile e compatta, evitando articoli infiniti che occupano verticalmente tutta la sezione.

Le 3-4 frasi iniziali devono essere sufficienti per capire subito cosa è successo. Il contenuto successivo deve aggiungere informazioni reali e non ripetere l'apertura.

**Da sapere per capire** non è un titolo ornamentale: deve contenere realmente il contesto necessario. **Il fatto** deve invece partire dall'aggiornamento attuale.

I pulsanti devono funzionare tramite JavaScript senza cambiare pagina. Quando l'articolo è aperto, **Continua a leggere** non deve più essere visibile e deve comparire **Mostra meno**, sempre in fondo. Quando viene richiuso, avviene il contrario.

La struttura HTML/CSS/JS deve essere uniforme in tutte le sezioni, così l'utente impara una sola interazione e la ritrova in tutto il giornale.

---

# 41. SEZIONI FISSE EXTRA (fuori indice) — MAI TOCCARE SENZA CHIEDERE
Oltre all'indice standard della sezione 5, il sito pubblicato include altre sezioni/dashboard fisse che Mario ha aggiunto nel tempo direttamente nelle edizioni, e che NON fanno parte dell'indice/della lista di sezioni da riscrivere ogni giorno:

- Sezione "Approfondimenti fissi" (sidebar, id `approfondimenti`) — link fissi (Geopolitica, Conflitti nel mondo, Guerre, Dazi, Sanzioni, Glossario) e box "Termine del giorno"/statistiche. Petrolio Basilicata NON va in questo elenco (Mario, 06/12/2026): sta solo nelle card Dashboard sotto l'indice;
- Box "Spazio partner" (classe `partner-box`, sotto la card "I fatti della settimana", 4 card sponsor), CSS `<style id="spazio-partner">` e `<style id="spazio-partner-4">`, pagina `spazioPartner/comeFunziona.html` e pagine sponsor `spazioPartner/bitetti/`, `lucana/`, `testigrosso/`, `ilariacollins/` — MAI TOCCARE, vedi sezione 51;
- Dashboard "Sicurezza Pubblica" (id `sicurezza-pubblica`), con la foto fissa in cima (sezione 67);
- Pagina "Petrolio Basilicata" (`petrolioBasilicata/petrolio.html`, dal 06/12/2026 non è più una sezione in fondo all'index): numeri, cartina, cronologia, grafici, processi e la sotto-lista "Le ultime notizie" — REGOLA ASSOLUTA E PERMANENTE (ribadita 20/9/2026): tutte le notizie di questa sotto-lista devono SEMPRE essere affiancate in orizzontale, su ogni dispositivo. La pagina si aggiorna SOLO quando lo chiede Mario: nessuna parte (1, 2, 3) la tocca.

Regola vincolante e assoluta (Mario, 16/9/2026, ribadita più volte): queste sezioni, e la dashboard "Dati Immigrazione" dell'indice standard, vanno copiate IDENTICHE da un'edizione all'altra — layout, HTML e CSS non vanno mai rigenerati, riscritti o "corretti" di propria iniziativa, nemmeno per sistemare un bug di stile evidente. Se emerge un problema (es. un layout che sembra rotto), or se Mario segnala che qualcosa in una di queste sezioni non va, si spiega la diagnosi e si PROPONE la correzione, ma si chiede sempre conferma esplicita prima di modificare il codice di queste sezioni. Aggiornare solo i dati/testo/date al loro interno quando esplicitamente richiesto.

## Regola permanente — mappa cliccabile "Petrolio Basilicata"

La mappa della pagina **Petrolio Basilicata** (`petrolioBasilicata/petrolio.html`) deve essere una vera mappa geografica del **Sud Italia**, con Basilicata correttamente rappresentata nel contesto di Campania, Molise, Puglia e Calabria. Non usare sagome inventate, approssimative o cartine decorative che deformano i confini.

La mappa deve essere **cliccabile e realmente funzionante con la stessa logica/interazione della mappa della pagina "Immigrazione in Europa"**: stesso principio di mappa SVG/territoriale interattiva, area geografica cliccabile, zoom/focus, pulsante di ritorno alla mappa intera e punti/marker cliccabili collegati alle relative informazioni.

Requisiti obbligatori:
- click/tap sulla **Basilicata** → zoom/focus sulla regione;
- pulsante **"Torna alla mappa intera"** → ripristino completo della vista;
- marker cliccabili almeno per **Potenza**, **Viggiano / Val d'Agri** e **Corleto Perticara / Tempa Rossa**;
- click/tap su un marker → evidenzia e porta alla relativa scheda informativa;
- funzionamento verificato sia con mouse sia con touch;
- responsive su telefono, tablet, PC e TV;
- la mappa deve restare nello stile grafico già approvato del sito, senza modificare il resto del layout della sezione;
- prima della consegna verificare realmente che click, zoom, reset e marker funzionino.

Questa regola è un'eccezione esplicitamente autorizzata alla precedente regola "sezioni fisse extra — mai toccare senza chiedere": per la mappa di Petrolio Basilicata il comportamento sopra descritto è da considerarsi ora il comportamento permanente approvato.

## Nota tecnica nota (17/9/2026): grid a 5 articoli

La "regola universale di layout" della sezione 6 (1 articolo pieno, 2 impilati, 3 = lead + 2 affiancate, 4 = lead + 3 affiancate) è implementata in CSS con selettori `:has(> .article:nth-child(N):last-child)` che coprono solo i casi a 2, 3 o 4 articoli totali. La lista "Le ultime notizie" di Petrolio Basilicata ha 5 articoli: nessuna regola CSS li copre esplicitamente, quindi il grid di default (3 colonne fisse) li spezza in modo ibrido (3 affiancati + 1 isolato), né un vero affiancamento né uno stack pulito — probabile causa dei ripetuti cambi tra "verticale" e "orizzontale" chiesti da Mario in giorni diversi. Prima di toccare il CSS di questa sezione per "risolverlo", chiedere sempre conferma a Mario (vedi regola sopra): la soluzione tecnica più pulita è aggiungere una regola CSS dedicata al caso "5 articoli totali" in template.html, non forzare uno stack verticale né lasciare il comportamento di default.

---

# 42. PROCEDURA OPERATIVA QUOTIDIANA E CONSEGNA
Regola vincolante (Mario, 9/10/2026, sostituisce la procedura del 16/9/2026), ogni mattina:

Il lavoro è diviso in quattro attività programmate (aggiornato al 02/01/2027):

1. PARTE 1 (03:00): Primo piano, Confronto, Italia, Cronaca dalle città, Europa, Mondo, Immigrazione Italia, date e `sitemap.xml` (lastmod). Pubblica solo `index.html` e `sitemap.xml`.
2. PARTE 2 (04:03): Dall'estero, Finanza, Benessere, Tecnologia, IA, La buona notizia (sezione 69), ticker, market bar, citazioni, «Cosa succede oggi» (5 voci), badge e fonti, termine del giorno, video. Pubblica solo `index.html`. NON tocca gli approfondimenti fissi.
3. PARTE 3 (04:30, dall'11/12/2026; aspetta la parte 2): archivio dell'edizione di ieri, controlli (prima pagina integra, sezioni rimaste dal giorno prima, agenda a 5 voci, canonical/robots, nomi del giornale nel JSON-LD, foto esistenti), aggiornamento OGNI MATTINA dei 7 approfondimenti fissi (`SuperPotenze`, `conflittiMondo`, `guerre`, `dazi`, `sanzioni`, `immigrazioneEuropa`, `glossario`: solo testi, dati e date quando c'è una novità; nel glossario 0-5 termini nuovi al giorno), il lunedì «I fatti della settimana», e il report a Mario con le 5 notizie principali.
4. PARTE 4 (05:00, dal 03/01/2027; aspetta la parte 3 fino alle 5:30, poi parte comunque): rilettura finale di CHIAREZZA di tutta l'edizione. Riscrive i titoli (tutti: sezioni, articoli, card a due versioni, ticker, La buona notizia) perché dicano subito chi fa cosa, e i testi poco chiari (frasi corte, termini tecnici spiegati, via nomi e cifre che non servono), usando solo fatti già scritti; toglie i link delle fonti che parlano d'altro. Metodo completo in `strumenti/parte4_chiarezza.md`. Pubblica solo `index.html` con il commit «Articoli riscritti in modo più chiaro AAAA-MM-GG».

Il push su GitHub lo fa Claude (consenso esplicito e permanente di Mario). Cloudflare pubblica il sito da solo dopo il push. Prima del push: `git fetch` + rebase; mai `push --force`.

OGNI LUNEDÌ (Mario, 19/10/2026; AGGIORNATO 23/11/2026): «I fatti della settimana» NON li fa più la parte 2: li fa per sempre la parte 3 (archivio del mattino). La parte 3 aggiorna «I fatti della settimana» (`settimana/fatti.html`, regole nella sezione 50, settimana da lunedì a domenica precedenti) e le date della card nell'index (`week-card-dates`). In quel giorno `settimana/fatti.html` rientra tra i file che la parte 3 pubblica.

ARCHIVIO DELLE EDIZIONI — RIATTIVATO (Mario, 17/11/2026, sostituisce il divieto del 9/10/2026; serve per portare visite da Google):
- Ogni giorno alle 04:30 l'attività programmata «Il_Contribuente-parte_3» (separata dalle parti 1 e 2) lancia dalla cartella del repo: `python3 strumenti/archivia.py`. Le parti 1 e 2 non toccano l'archivio.
- Lo script archivia l'EDIZIONE DEL GIORNO PRIMA (Mario, 17/11/2026: quella di oggi è già in prima pagina e non va nell'archivio), presa dalla cronologia git nella sua ultima versione pubblicata, in `rassegne/AAAA-MM-GG.html` (stesso layout; cambiano solo link relativi, titolo, descrizione, canonical, og:url e una barra in cima «Torna all'edizione di oggi · Tutte le edizioni»). Tiene online TUTTE le edizioni dal 25 ottobre 2026 in poi e non ne cancella più nessuna (Mario, 13/12/2026; prima erano le ultime 30), riscrive `archivio.html` e la `sitemap.xml`.
- ARCHIVIO PER MESI (Mario, 13/12/2026, regola permanente): `archivio.html` ha UNA CARD PER MESE (`<details class="month">`, CSS nel blocco `<style id="archivio-mesi">`, contenuto tra i commenti `<!-- archivio-mesi: inizio -->` e `<!-- archivio-mesi: fine -->`). La card del mese più recente è aperta; le altre si aprono al clic e mostrano l'elenco dei quotidiani del mese («Sabato 12 dicembre · Leggi →»). Il primo del mese la card del mese nuovo nasce da sola con la prima edizione. Lo fa solo `strumenti/archivia.py`: card, CSS e struttura non si modificano a mano.
- L'archivio parte dal 25 ottobre 2026 perché da quel giorno le edizioni hanno solo foto libere (sezioni 9 e 57). Le edizioni precedenti non vanno mai rimesse online. Il 30/10/2026 manca di proposito: quell'edizione aveva ancora foto dei giornali.
- L'attività dell'archivio pubblica `rassegne/`, `archivio.html` e `sitemap.xml`.
- Non usare `webapp/`, `pubblica.sh` o `npm run build`. I vecchi file di ottobre in `rassegne/` (senza marcatore) non si toccano.
- Link per i lettori (Mario, 17/11/2026): nell'index e nel template, subito dopo il pulsante «Vedi altri» dei badge, c'è `<a class="back-link" href="archivio.html">Archivio edizioni →</a>`. Deve restare VISIBILE (mai dentro un commento <!-- -->) e si copia identico ogni giorno.

Controllo obbligatorio prima di pubblicare: tutte le date sono aggiornate (`data-edition`/`data-published` nel body, masthead, footer, meta description, JSON-LD).

Se il push non dovesse riuscire, i file vanno comunque preparati e consegnati a Mario in chat, così che possa pubblicarli lui senza perdere tempo.
---

# 43. BACINO PERMANENTE DELLE FONTI — REGOLA VINCOLANTE
Regola vincolante e permanente (Mario, 20/9/2026; resa obbligatoria ed esclusiva da Mario il 27/12/2026).

**Dal 27/12/2026 le notizie si cercano e si prendono SOLO dalle testate dell'elenco qui sotto.** Ogni testata è stata provata il 27/12/2026: si trova con la ricerca e si legge per intero. Lo scopo è avere per ogni fatto versioni **diverse e contrastanti**, prese da fonti che si possono davvero leggere.

## Come si cerca (obbligatorio)

- Ogni WebSearch per trovare una notizia si fa con `allowed_domains` impostato su **un solo sito dell'elenco** (con più siti insieme il filtro spesso fallisce). Prima le agenzie e le testate neutre, poi le versioni contrapposte del gruppo giusto.
- Si apre con WebFetch solo l'URL esatto uscito dalla ricerca.
- **Fuori elenco sono ammesse solo le fonti ufficiali** (governi, ministeri, parlamenti, tribunali, Onu e agenzie Onu, Ue, Nato, banche centrali, Istat, comunicati ufficiali delle aziende sui propri conti): al massimo una per articolo, indicata come tale.
- Mai siti aggregatori, blog, siti di contenuti copiati o testate non in elenco.
- Se un fatto non è riportato da **almeno 2 testate dell'elenco**, non si usa: si sceglie un'altra notizia.
- I gruppi («vicine al governo», «critiche», «versione di…») servono SOLO a cercare le versioni opposte. **Nei testi non si scrivono mai etichette politiche delle testate**: si scrive cosa riporta ciascuna fonte.
- «(Stato)» = media di un governo: la sua versione si attribuisce al governo che rappresenta («secondo il Cremlino»), mai alla testata.
- **MAI IL NOME DEI GIORNALI NEL TESTO DEGLI ARTICOLI (Mario, 01/01/2027, regola permanente, prevale su ogni altra regola di questo file):** nessuna sezione scrive «scrive l'Ansa», «riporta Adnkronos», «secondo L'Indipendente», «citato dal…» ecc. Le testate stanno solo nel blocco «Fonti:» in fondo all'articolo; nel testo le affermazioni si attribuiscono a persone e istituzioni. Dettagli in strumenti/regole_comuni.md, punto 0.

## Regole operative

- Ogni articolo deve essere costruito tramite **confronto diretto tra testate/fonti diverse sullo stesso fatto**: quando esistono, almeno una versione per parte del gruppo pertinente (es. Kiev e Mosca; governo e opposizione; Riad, Doha e Teheran).
- Quando disponibili, utilizzare **almeno 3 fonti realmente consultate, pertinenti e utili** per ogni articolo.
- Le fonti devono apportare verifica, dettagli, dati, contesto, reazioni o prospettive utili. Non aggiungere una fonte soltanto per aumentare artificialmente il numero delle citazioni.
- **ANSA non deve essere utilizzata automaticamente come fonte principale o dominante** dell'edizione: non in ogni articolo.
- Quando le fonti concordano, indicare chiaramente la convergenza. Quando differiscono su fatti, numeri, responsabilità o interpretazioni, rendere visibile la divergenza e attribuirla alla fonte corretta. Non creare contrasti artificiali.
- Per dati, documenti, normative e dichiarazioni ufficiali, privilegiare anche le fonti primarie o istituzionali.
- Le altre regole di qualità restano obbligatorie: freschezza, verifica, attendibilità, pertinenza, attribuzione, distinzione tra fatti e interpretazioni.

## Israele — regola permanente (Mario, 27/12/2026)

- **Mai più notizie su Israele in sé** (politica interna, governo, proteste, partiti, leader israeliani) in nessuna sezione, né in Primo piano, né nella «Citazione del giorno», né nelle 5 notizie del report.
- Israele compare solo dentro notizie sulla **Palestina, sull'occupazione che subisce e sul genocidio a Gaza**. La versione dell'esercito o del governo israeliano si cita solo lì, quando serve al confronto, attribuita.

## Elenco permanente delle fonti da utilizzare

**Regola fissa (Mario, 22/12/2026): ogni edizione deve contenere almeno una notizia presa da [L'Indipendente](https://www.lindipendente.online/), con il link all'articolo nel blocco «Fonti» della card. Scegliere un fatto recente (delle ultime 24-48 ore), confermarlo quando possibile con una seconda fonte dell'elenco e attribuire a L'Indipendente le sue affermazioni. Non riprendere fatti già dati in edizioni precedenti.**

**1. Agenzie e testate neutre (il fatto di base)**
- [ANSA](https://www.ansa.it)
- [Agi](https://www.agi.it)
- [Adnkronos](https://www.adnkronos.com)
- [Dire](https://www.dire.it)
- [LaPresse](https://www.lapresse.it)
- [Italpress](https://www.italpress.com)
- [Agenzia Nova](https://www.agenzianova.com)
- [AgenSir](https://www.agensir.it)
- [Euronews](https://www.euronews.com)
- [RSI](https://www.rsi.ch)
- [Swissinfo (lanci Efe, Afp, Keystone-Ats)](https://www.swissinfo.ch)
- [ABC News (lanci Ap)](https://abcnews.com)
- [Anadolu (Stato, Turchia)](https://www.aa.com.tr)
- [Sky TG24](https://tg24.sky.it)
- [Tgcom24](https://www.tgcom24.mediaset.it)
- [Open](https://www.open.online)
- [Fanpage](https://www.fanpage.it)
- [Quotidiano Nazionale](https://www.quotidiano.net)

**2. Politica italiana — vicine al governo**
- [Il Giornale](https://www.ilgiornale.it)
- [Libero](https://www.liberoquotidiano.it)
- [Il Tempo](https://www.iltempo.it)
- [Secolo d'Italia](https://www.secoloditalia.it)
- [Panorama](https://www.panorama.it)
- [Affaritaliani](https://www.affaritaliani.it)
- [Il Sussidiario](https://www.ilsussidiario.net)
- [Nicola Porro (Atlantico)](https://www.nicolaporro.it)

**2. Politica italiana — critiche verso il governo**
- [Il Fatto Quotidiano](https://www.ilfattoquotidiano.it)
- [Domani](https://www.editorialedomani.it)
- [Globalist](https://www.globalist.it)
- [Collettiva (Cgil)](https://www.collettiva.it)

**2. Politica italiana — indipendenti, liberali, verifica dei fatti**
- [Il Post](https://www.ilpost.it)
- [Linkiesta](https://www.linkiesta.it)
- [Valigia Blu](https://www.valigiablu.it)
- [L'Indipendente](https://www.lindipendente.online)
- [Pagella Politica](https://pagellapolitica.it)
- [Facta](https://www.facta.news)
- [IrpiMedia](https://www.irpimedia.eu)

**3. Cronaca dalle città** (le testate «Today» non si aprono più: non usarle)
- [Il Giorno](https://www.ilgiorno.it)
- [il Resto del Carlino](https://www.ilrestodelcarlino.it)
- [La Nazione](https://www.lanazione.it)
- [Il Tirreno](https://www.iltirreno.it)
- [L'Unione Sarda](https://www.unionesarda.it)

**4. Economia e finanza**
- [Il Sole 24 Ore (Radiocor)](https://www.ilsole24ore.com)
- [Milano Finanza](https://www.milanofinanza.it)
- [Teleborsa](https://www.teleborsa.it)
- [FirstOnline](https://www.firstonline.info)
- [SoldiOnline](https://www.soldionline.it)
- [Investing.com Italia](https://it.investing.com)
- [Money.it](https://www.money.it)
- [CoinDesk](https://www.coindesk.com)
- [CoinGecko](https://www.coingecko.com)
- [lavoce.info](https://lavoce.info)
- [Borse.it](https://www.borse.it)
- [Websim](https://www.websim.it)
- [QuiFinanza](https://quifinanza.it)
- [Wall Street Italia](https://www.wallstreetitalia.com)
- [Investire.biz](https://investire.biz)

**5. Tecnologia e sicurezza informatica**
- [TechCrunch](https://techcrunch.com)
- [Engadget](https://www.engadget.com)
- [BleepingComputer](https://www.bleepingcomputer.com)
- [HDblog](https://www.hdblog.it)
- [Red Hot Cyber](https://www.redhotcyber.com)

**6. Intelligenza artificiale**
- [MIT Technology Review](https://www.technologyreview.com)
- [The Decoder](https://the-decoder.com)
- [VentureBeat](https://venturebeat.com)
- [AI4Business](https://www.ai4business.it)

**7. Benessere, salute e scienza**
- [ScienceDaily](https://www.sciencedaily.com)
- [Focus](https://www.focus.it)
- [Fondazione Veronesi](https://www.fondazioneveronesi.it)
- [Quotidiano Sanità](https://www.quotidianosanita.it)
- [EurekAlert](https://www.eurekalert.org)
- [Galileo](https://www.galileonet.it)
- [Il Fatto Alimentare](https://ilfattoalimentare.it)
- [OK Salute](https://www.ok-salute.it)

**7b. Studi originali** (solo come seconda fonte per scienza e salute, con il link diretto allo studio o al comunicato; anche università ed enti di ricerca)
- [Nature](https://www.nature.com)
- [Science](https://www.science.org)
- [Jama Network](https://jamanetwork.com)
- [The Lancet](https://www.thelancet.com)
- [Nejm](https://www.nejm.org)
- [Bmj](https://www.bmj.com)
- [Pnas](https://www.pnas.org)
- [Plos](https://journals.plos.org)
- [Cell](https://www.cell.com)

**8. Ucraina e Russia**
- [Kyiv Independent](https://kyivindependent.com)
- [Ukrinform](https://www.ukrinform.net)
- [Tass (Stato, Russia)](https://tass.com)
- [RIA Novosti (Stato, Russia)](https://ria.ru)
- [Meduza](https://meduza.io)
- [The Moscow Times](https://www.themoscowtimes.com)

**9. Palestina**
- [Wafa](https://english.wafa.ps)
- [Al Jazeera](https://www.aljazeera.com)
- [Middle East Eye](https://www.middleeasteye.net)
- [+972 Magazine](https://www.972mag.com)
- [Amnesty International](https://www.amnesty.org)

**10. Stati Uniti**
- [Washington Times](https://www.washingtontimes.com)
- [The Intercept](https://theintercept.com)
- [Mother Jones](https://www.motherjones.com)

**11. Medio Oriente e Golfo**
- [Al Arabiya](https://english.alarabiya.net)
- [Arab News](https://www.arabnews.com)
- [IRNA (Stato, Iran)](https://en.irna.ir)
- [Tehran Times](https://www.tehrantimes.com)

**12. Cina**
- [Xinhua (Stato, Cina)](https://english.news.cn)
- [Global Times (Stato, Cina)](https://www.globaltimes.cn)
- [South China Morning Post](https://www.scmp.com)

**13. Geopolitica e analisi**
- [ISPI](https://www.ispionline.it)
- [Affarinternazionali (Iai)](https://www.affarinternazionali.it)
- [Formiche](https://formiche.net)

**Riserva** (si leggono solo in parte: usare solo se il testo che serve si vede)
- [Il Manifesto](https://ilmanifesto.it)
- [La Verità](https://www.laverita.info)
- [Internazionale (Reuters)](https://www.internazionale.it)
- [Avvenire](https://www.avvenire.it)

**Da non usare** (la ricerca non le trova o il sito blocca la lettura, prova del 27/12/2026): Corriere della Sera, Repubblica, La Stampa, Il Messaggero, Il Mattino, Il Gazzettino, HuffPost Italia, Il Secolo XIX, Wired Italia, Rai News, Limes, Askanews, Il Giornale d'Italia, La Sicilia, tutte le testate «Today» (MilanoToday, RomaToday, NapoliToday, TorinoToday…), Reuters, Ap, Bbc, Guardian, Independent, Sky News, Deutsche Welle, France 24, Efe, Cnn, Npr, Nbc News, The Hill, Politico, Vox, Us News, Cnbc, The Verge, Ars Technica, New Scientist, Medical Xpress, Le Scienze, Press Tv, Tasnim, Mehr.

### Principio finale

L'elenco è un **bacino di ricerca**, non una lista da citare meccanicamente. Per ogni notizia vanno selezionate le fonti che hanno realmente pubblicato informazioni pertinenti sullo stesso fatto. Il risultato deve mostrare al lettore **come fonti diverse raccontano la stessa notizia**, senza classificare politicamente le testate e senza trasformare il confronto in una falsa contrapposizione.

## Regola toponomastica — KIEV

Regola vincolante e permanente (Mario, 20/09/2026).

- In tutti i contenuti de **Il Contribuente** utilizzare sempre la forma italiana **Kiev**.
- Non utilizzare mai la grafia **Kyiv** nei testi redazionali, nei titoli, nei sottotitoli, nelle didascalie, nei box, nelle copertine e nei post social.
- Se una fonte utilizza “Kyiv”, nella rielaborazione editoriale convertirlo in **Kiev**, salvo il caso di una citazione letterale in cui la grafia faccia parte del testo originale.
- La regola serve a mantenere una terminologia immediatamente riconoscibile e uniforme per i lettori italiani.

---

# 44. MAPPA DELLE NOTIZIE — COLLEGAMENTO DINAMICO CON GLI ARTICOLI
## Regola vincolante e permanente (Mario, 22/09/2026)

La sezione **“Mappa delle notizie”** NON deve essere una semplice raccolta di link che rimandano genericamente alle sezioni del giornale.

La mappa deve essere **alimentata dagli articoli effettivamente presenti nell’edizione del giorno** nelle seguenti tre sezioni dell’indice:

- **Italia**;
- **Cronaca dalle città**;
- **Europa**.

Queste tre voci dell’indice e la Mappa delle notizie devono quindi utilizzare gli stessi articoli dell’edizione corrente.

## Funzionamento obbligatorio

Per ogni articolo pubblicato nelle sezioni **Italia**, **Cronaca dalle città** ed **Europa**:

1. identificare la località geografica principale della notizia;
2. collegare l’articolo a tale località nella Mappa delle notizie;
3. creare o aggiornare il relativo marker/punto geografico sulla mappa;
4. associare al marker il titolo e il collegamento allo specifico articolo dell’edizione;
5. facendo clic sul marker o sulla relativa voce della mappa, il lettore deve poter visualizzare/raggiungere lo specifico articolo corrispondente.

Esempio vincolante:

- se nella sezione **Cronaca dalle città** è presente un articolo relativo a un omicidio avvenuto a **Catania**, la Mappa delle notizie deve mostrare **Catania** e quel punto deve essere collegato a quello specifico articolo;
- se nella sezione **Italia** sono presenti articoli relativi a **Roma**, **Milano** e **Napoli**, le rispettive località devono comparire nella mappa e devono essere associate agli articoli corretti;
- lo stesso principio vale per la sezione **Europa**, con città e località europee pertinenti alle notizie pubblicate.

## Collegamento con i filtri Italia / Cronaca dalle città / Europa

I controlli **Italia**, **Cronaca dalle città** ed **Europa** presenti nella sezione Mappa delle notizie devono funzionare come filtri degli articoli geolocalizzati:

- clic su **Italia** → mostra i marker/località derivati dagli articoli della sezione Italia;
- clic su **Cronaca dalle città** → mostra i marker/località derivati dagli articoli della sezione Cronaca dalle città;
- clic su **Europa** → mostra i marker/località derivati dagli articoli della sezione Europa.

Il filtro NON deve limitarsi a portare il lettore alla sezione HTML corrispondente.

## Regola contro i dati statici

È vietato lasciare nella Mappa delle notizie località, marker, titoli o collegamenti appartenenti a edizioni precedenti quando i relativi articoli non sono presenti nell’edizione corrente.

A ogni nuova rassegna la mappa deve essere rigenerata/aggiornata utilizzando esclusivamente gli articoli effettivamente pubblicati quel giorno nelle sezioni Italia, Cronaca dalle città ed Europa.

La Mappa delle notizie è quindi una **rappresentazione geografica dinamica degli articoli dell’edizione corrente**, non un elemento editoriale indipendente.

## Casi con più articoli nella stessa località

Se più articoli dell’edizione appartengono alla stessa città o località:

- non perdere nessun articolo;
- il marker deve permettere di visualizzare tutti gli articoli associati a quella località, oppure devono essere utilizzati marker distinti se questa modalità è già prevista dal template;
- ogni titolo deve mantenere il proprio collegamento allo specifico articolo.

## Integrità del template

Questa regola modifica la **logica dei dati della mappa**, non il suo design.

NON modificare arbitrariamente:

- grafica della mappa;
- CSS;
- colori;
- font;
- dimensioni;
- struttura visiva;
- controlli già previsti dal template.

Il template resta la fonte di verità per l’aspetto e il comportamento grafico. Deve essere aggiornata soltanto la relazione dinamica tra articoli dell’edizione, località, filtri e marker.

## Controllo obbligatorio prima della pubblicazione

Prima di generare l’HTML definitivo verificare che:

1. tutti gli articoli di **Italia** che possiedono una località identificabile siano presenti nella mappa;
2. tutti gli articoli di **Cronaca dalle città** che possiedono una località identificabile siano presenti nella mappa;
3. tutti gli articoli di **Europa** che possiedono una località identificabile siano presenti nella mappa;
4. ogni marker punti all’articolo corretto;
5. i filtri Italia / Cronaca dalle città / Europa mostrino gli articoli della categoria corretta;
6. non siano rimasti marker o articoli di edizioni precedenti;
7. eventuali località con più articoli non causino la perdita di nessuna notizia;
8. i collegamenti continuino a funzionare anche dopo l’uso di `Continua a leggere / Mostra meno` e della navigazione interna della pagina.

Questa verifica fa parte del controllo finale obbligatorio dell’edizione quotidiana.


## FILTRI ESCLUSIVI DELLA MAPPA DELLE NOTIZIE — REGOLA VINCOLANTE

I tre controlli **Italia**, **Cronaca dalle città** ed **Europa** della sezione **Mappa delle notizie** sono filtri **mutuamente esclusivi**.

Quando il lettore seleziona una voce, la mappa deve mostrare **esclusivamente** i marker e gli articoli appartenenti a quella stessa sezione dell’indice:

- **Italia** → mostra SOLO località, marker e articoli presenti nella sezione `#italia`;
- **Cronaca dalle città** → mostra SOLO località, marker e articoli presenti nella sezione `#disagio`;
- **Europa** → mostra SOLO località, marker e articoli presenti nella sezione `#europa`.

È vietato mescolare nella stessa visualizzazione marker o articoli provenienti dalle altre due categorie. Per esempio, mentre è attivo **Italia**, nessuna notizia appartenente a **Cronaca dalle città** o **Europa** deve essere visibile nel pannello della mappa, nei marker, nelle etichette o nell’elenco degli articoli.

Il filtro deve agire sui dati reali dell’edizione corrente e non su elenchi statici. A ogni apertura della Mappa delle notizie il codice deve rileggere gli articoli correnti della categoria selezionata, usando gli attributi geografici dell’articolo e il suo ID.

Se più articoli della categoria attiva appartengono alla stessa località, il marker di quella località deve elencare **solo gli articoli della categoria attiva**. Gli articoli della stessa città appartenenti a un’altra categoria non devono comparire finché il lettore non seleziona quella categoria.

### Verifica obbligatoria dei filtri

Prima della pubblicazione testare separatamente i tre pulsanti:

1. clic su **Italia**: zero articoli di Cronaca dalle città ed Europa;
2. clic su **Cronaca dalle città**: zero articoli di Italia ed Europa;
3. clic su **Europa**: zero articoli di Italia e Cronaca dalle città;
4. ogni marker deve aprire esclusivamente articoli della categoria selezionata;
5. cambiando filtro, marker, etichette, località, titolo e lista articoli della visualizzazione precedente devono essere rimossi e sostituiti con quelli del nuovo filtro;
6. chiudendo e riaprendo la mappa su una categoria diversa non devono restare dati della categoria precedentemente selezionata.

Questa regola è permanente e prevale su qualsiasi precedente comportamento della mappa che mostri contemporaneamente notizie di categorie diverse.

---

# 45. MAPPA DELLE NOTIZIE — AGGANCIO AUTOMATICO ARTICOLO ↔ MARKER
## Regola vincolante e permanente (Mario, 23/09/2026)

Questa regola rafforza e completa tutte le regole precedenti sulla **Mappa delle notizie**.

### Principio assoluto

La mappa NON deve contenere associazioni manuali o statiche del tipo:

- `Napoli -> disagio-napoli`;
- `Milano -> disagio-milano-1`;
- elenchi JavaScript di ID scritti a mano;
- località o titoli copiati da un'edizione precedente.

La **fonte di verità è sempre l'articolo reale presente nell'HTML dell'edizione corrente**.

Ogni articolo delle sezioni `#italia`, `#disagio` e `#europa` deve possedere:

- un `id` univoco;
- `data-geo-name` con la località reale principale;
- `data-geo-lat` con la latitudine;
- `data-geo-lng` con la longitudine.

Il codice della mappa deve leggere questi attributi direttamente dal DOM e costruire automaticamente marker, popup, titoli e collegamenti.

### Associazione obbligatoria

Per ogni marker:

`marker -> data geografici dell'articolo -> ID dello stesso articolo -> titolo dello stesso articolo`

Non è consentito ricavare il titolo da un ID appartenente a un'altra notizia.

Esempio: se l'articolo parla di **Giugliano**, il marker deve essere Giugliano e deve aprire quell'articolo. Un marker Napoli non può mostrare Frosinone, Pesaro, Milano o qualsiasi altra notizia.

### Filtri

I filtri sono mutuamente esclusivi:

- `Italia` legge esclusivamente gli articoli dentro `#italia`;
- `Cronaca dalle città` legge esclusivamente gli articoli dentro `#disagio`;
- `Europa` legge esclusivamente gli articoli dentro `#europa`.

A ogni cambio filtro il codice deve:

1. eliminare marker e label precedenti;
2. rileggere dal DOM esclusivamente la sezione scelta;
3. ricostruire i marker usando gli articoli correnti;
4. ricostruire popup e pulsanti usando ID e titoli correnti;
5. non conservare alcun dato della categoria visualizzata in precedenza.

### Più articoli nella stessa località

Gli articoli con lo stesso `data-geo-name` devono essere raggruppati nello stesso marker senza perdere alcun articolo. Ogni voce del popup deve mantenere l'ID del proprio articolo.

### Aggiornamento quotidiano

Quando cambia una notizia, durante la costruzione dell'edizione devono essere aggiornati anche i suoi attributi geografici. Non è ammesso correggere quotidianamente a mano un secondo elenco JavaScript della mappa.

### Test obbligatorio prima della pubblicazione

Per TUTTI gli articoli di Italia, Cronaca dalle città ed Europa verificare automaticamente:

1. presenza di ID univoco;
2. presenza di `data-geo-name`, `data-geo-lat`, `data-geo-lng`;
3. marker creato dalla sezione corretta;
4. titolo del popup identico al titolo `<h3>` dell'articolo;
5. click del popup che porta esattamente allo stesso ID;
6. zero ID inesistenti;
7. zero marker residui di edizioni precedenti;
8. zero contaminazioni tra i tre filtri.

Se anche un solo marker apre una notizia diversa dalla propria, l'HTML NON è pronto per la pubblicazione.

---

# 46. AGGIORNAMENTO QUOTIDIANO COMPLETO DELL’EDIZIONE — OBBLIGATORIO
## Regola vincolante e permanente (Mario, 02/10/2026)

Ogni nuova edizione de **Il Contribuente** deve partire dal template HTML ufficiale del giorno precedente e mantenere invariato il telaio grafico, tecnico e SEO già approvato.

## Devono restare invariati

- struttura HTML/CSS/JS;
- layout generale;
- font e tipografia;
- palette colori, gradienti, bordi, ombre e spaziature;
- comportamento responsive;
- componenti grafici fissi;
- `canonical`;
- `NewsMediaOrganization`;
- `WebSite`;
- nome del sito: **Il Contribuente**;
- logica e struttura generale delle sezioni, salvo modifiche espressamente richieste.

## Devono essere aggiornati OGNI GIORNO

Tutti i contenuti editoriali e tutti i dati giornalieri devono essere aggiornati integralmente. Non basta cambiare la data dell’edizione.

Aggiornare obbligatoriamente:

- tutte le notizie di tutte le sezioni;
- titoli, sottotitoli, testi, fonti e link;
- Primo piano;
- sezione **Confronto** e le sue 3 prospettive;
- Dall’estero;
- Italia;
- Cronaca dalle città;
- Europa;
- Mondo;
- Finanza;
- Benessere;
- Tecnologia;
- IA;
- Immigrazione Italia;
- Agenda;
- Citazione del giorno;
- KPI e dati di mercato;
- statistiche;
- dashboard;
- ticker;
- dossier permanenti con numeri aggiornati;
- Mappa delle notizie, costruita dagli articoli reali dell’edizione corrente;
- badge/contatori delle fonti quando presenti.

## Metadati e data dell’edizione — aggiornamento quotidiano obbligatorio

Ogni giorno devono essere aggiornati anche i metadati temporali della pagina:

- `<title>` SEMPRE fisso e senza data: `Il Contribuente — Rassegna stampa quotidiana`; la data dell’edizione NON deve mai essere inserita nel `<title>`;
- `og:title` e `twitter:title` SEMPRE fissi e senza data: `Il Contribuente — Rassegna stampa quotidiana`;
- la data dell’edizione resta invece nella meta description/og:description/twitter:description, nella testata visibile e nei metadati temporali/JSON-LD previsti;
- data visibile nella testata;
- attributo `data-edition` del `<body>` nel formato `YYYY-MM-DD`;
- attributo `data-published` del `<body>` con data e ora reali di pubblicazione e fuso orario;
- nel JSON-LD della `CollectionPage`:
  - `name` con la data reale dell’edizione;
  - `datePublished` con la data reale dell’edizione;
  - `dateModified` con la data reale dell’edizione.

Le date del JSON-LD non devono mai restare ferme a un’edizione precedente.

## Principio operativo finale

**Ogni giorno cambiano completamente notizie, testi, dati, fonti, numeri e date; non cambia il telaio grafico/tecnico/SEO approvato del sito.**

La nuova edizione deve quindi essere una vera rassegna aggiornata del giorno, non una copia del giorno precedente con la sola data modificata.

---

# 47. FRESCHEZZA ASSOLUTA — SOLO NOTIZIE DELLE ULTIME 12 ORE
Regola vincolante e permanente dal 5 ottobre 2026.

- Ogni edizione quotidiana de **Il Contribuente** deve contenere **SOLO notizie pubblicate o aggiornate nelle ultime 12 ore** (MASSIMO 12 ore: Mario, 26/11/2026, sostituisce le 8 ore) rispetto all’orario reale di preparazione dell’edizione.
- La regola vale per **tutte le sezioni e tutti gli articoli**, senza eccezioni.
- Un dossier ancora aperto, una notizia importante o un fatto del giorno precedente **non giustificano** l’inserimento se l’ultimo aggiornamento verificabile supera le 12 ore.
- Non basta che una pagina sia stata ripubblicata o che riporti una data recente: deve esistere un **aggiornamento giornalistico sostanziale e verificabile** entro la finestra delle 12 ore.
- Prima della consegna dell’HTML deve essere eseguito un **controllo finale articolo per articolo** su data e ora delle fonti.
- Qualsiasi articolo fuori dalla finestra delle 12 ore deve essere **eliminato e sostituito** con una notizia più fresca e verificata.
- La regola vale per TUTTI gli articoli, compresi Primo piano e Confronto con le sue 3 prospettive (Mario, 26/11/2026).
- Ogni fonte nel blocco `.source` riporta giorno E ORA (es. «Ansa · 27/11 18:40», Mario 28/11/2026), così l'età di ogni articolo si vede subito.
- L'edizione NON si blocca MAI per questa regola (Mario, 26/11/2026): gli articoli fuori dalle 12 ore si sostituiscono durante la preparazione, ma la rassegna va sempre pubblicata.
- Non utilizzare articoli vecchi come riempitivo per mantenere il numero previsto di card. Se non esiste una notizia sufficientemente fresca e verificabile, cercare ulteriormente nel bacino permanente delle fonti.
- L’utente non deve dover richiedere ogni mattina la sostituzione di notizie vecchie: questo controllo è parte obbligatoria della produzione quotidiana.



---

# 48. TITOLO SEO PERMANENTE — NESSUNA DATA NEL TITOLO
Regola vincolante e permanente dal 5 ottobre 2026.

- Il titolo SEO principale della homepage non deve cambiare con la data dell’edizione.
- Usare sempre: `<title>Il Contribuente — Rassegna stampa quotidiana</title>`.
- Usare sempre lo stesso testo anche per `og:title` e `twitter:title`.
- Non generare automaticamente date dentro questi tre campi.
- La data quotidiana deve continuare a essere aggiornata nella descrizione SEO, nelle descrizioni social, nella testata visibile, in `data-edition`, `data-published` e nei campi temporali JSON-LD.
- Questa regola deve essere applicata al template ufficiale e a ogni `index.html` generato.

---

# 49. FOOTER — NOTA SULLE FOTOGRAFIE (OBBLIGATORIA)
Regola vincolante e permanente (Mario, 10/10/2026).

- Nel footer legale (`.footer-legal`) di ogni edizione deve SEMPRE essere presente, subito dopo il paragrafo «I contenuti pubblicati costituiscono sintesi originali…», questo paragrafo, identico:

  `<p>Le fotografie della rassegna sono di pubblico dominio o pubblicate con licenza libera (Creative Commons) e provengono da Wikimedia Commons: accanto a ogni articolo c'è il collegamento alla pagina della foto, con autore e licenza. Hanno valore illustrativo e non ritraggono necessariamente il fatto descritto. Su richiesta del titolare, ogni immagine viene rimossa entro 24 ore.</p>`
  (testo aggiornato da Mario il 25/10/2026 con il passaggio alle sole foto libere)

- Non va mai rimosso né modificato senza richiesta esplicita di Mario.
- NON inserire alcuna frase (in giallo oro o in altro stile) sotto il sottotitolo della testata (`.masthead-sub`) a proposito delle immagini o dell'intelligenza artificiale: Mario l'ha fatta togliere il 10/10/2026.
- (25/10/2026) Le immagini NON sono più le og:image delle fonti: solo foto libere da Wikimedia Commons, vedi sezione 9, regola prioritaria.
- Footer legale corretto il 25/10/2026 (Mario): primo paragrafo = «Pubblicazione indipendente e personale, priva di finalità commerciali. Non sono presenti abbonamenti né finanziamenti pubblici o privati. Lo «Spazio partner» ospita annunci gratuiti, separati dalle notizie, che non influenzano in alcun modo la redazione.»; nel secondo paragrafo tolta la parola «fotografia» («…alcun testo, titolo o altro materiale protetto…»). Mantenerli identici.

---

# 50. I FATTI DELLA SETTIMANA — PAGINA SETTIMANALE (OGNI LUNEDÌ)
Regola vincolante e permanente (Mario, 12/10/2026).

Ogni lunedì (nella PARTE 3, l'attività del mattino che archivia l'edizione di ieri, alle 5:41; NON più nella parte 2 — Mario, 23/11/2026) va aggiornata la pagina `settimana/fatti.html`, collegata alla prima pagina dalla card «I fatti della settimana» che sta subito sotto il riquadro «Seguici sui social» (stessa larghezza del riquadro social).

## A chi è rivolta
Al lettore medio: una persona che lavora tutto il giorno e non ha tempo di seguire le notizie. Deve capire in 5 minuti cosa è successo nel mondo nella settimana appena finita.

## Periodo
Da lunedì a domenica della settimana precedente. Le date vanno aggiornate sia nella pagina (`week-dates`, meta description) sia nella card di `index.html` (`week-card-dates`, es. «Lun 5 – Dom 11 ottobre 2026»).

## Contenuto: 4 blocchi
1. **Ucraina e Russia**
2. **L'Europa** (politica europea, von der Leyen, bilancio, conti pubblici, commercio)
3. **Il mondo** (quadro geopolitico mondiale con il filo che lega i fatti)
4. **Israele** (cosa fa Israele a Gaza, in Medio Oriente e nel mondo)

Ogni blocco: titolo, una foto, 1-5 paragrafi brevi, e in fondo la riga **«In poche parole»** che riassume il senso in una frase.

## Stile (vincolante)
- Scrittura semplice, facile e comprensibile ma PROFESSIONALE, frasi corte, come un racconto che scorre: una cosa porta all'altra.
- AGGIORNAMENTO (Mario, 23/11/2026, "dalla prossima settimana va scritto così"): NON frasette staccate ("sembra scritto da un ragazzino"). Stile da quotidiano, professionale e facilmente comprensibile: periodi scorrevoli collegati da connettivi («La settimana si è aperta con…», «Poco dopo…», «Intanto…», «Nelle stesse ore…», «A fine settimana…»); nomi completi con ruolo alla prima citazione («il presidente Volodymyr Zelensky»); istituzioni per esteso («Nazioni Unite»); verbi di attribuzione precisi («sostiene», «afferma», «ha dichiarato»); niente aggettivi di giudizio della redazione. Le righe «In poche parole» restano come sono (a Mario piacciono). Modello approvato: la pagina della settimana 16-22 novembre 2026, in particolare il blocco «Ucraina e Russia».
- MAI usare la parola «soldi» (usare termini professionali: bilancio, risorse, fondi, investitori, titoli di Stato) (Mario, 12/10/2026).
- MAI scrivere «in parole semplici» (né sulla card né sulla pagina). Restano: sulla card «Cosa è successo nel mondo in sette giorni.»; sulla pagina il sottotitolo «Cosa è successo nel mondo in sette giorni, per chi non ha avuto tempo di seguire tutto.» (Mario, 12/10/2026).
- NIENTE date precise e NIENTE nomi di città o luoghi che un italiano medio non conosce; niente sigle non spiegate.
- Solo fatti realmente accaduti nella settimana indicata (verificati sulle edizioni quotidiane della settimana, recuperabili dalla cronologia git di `index.html`, e sulle fonti). Non inserire fatti di settimane precedenti spacciandoli per nuovi.
- Non attribuire motivazioni o intenzioni come fatti (es. NON «Così Trump ha telefonato…» come spiegazione certa del perché).
- Blocco Israele: tono deciso voluto da Mario, ma ancorato a fatti attribuiti a chi li ha stabiliti (Corte internazionale di giustizia sull'occupazione illegale, Corte penale internazionale sul mandato per Netanyahu, Commissione d'inchiesta Onu sul genocidio), senza la formula «Non lo diciamo noi». Riportare che Israele respinge le accuse. Ricontrollare ogni settimana lo stato aggiornato di queste decisioni.
- La pagina è firmata «A cura della redazione»: è un riassunto della redazione, separato dalla rassegna quotidiana (che resta comparativa e neutra).

## Foto (vincolante)
- SOLO foto libere da usare: pubblico dominio o licenza libera (Creative Commons), preferibilmente da Wikimedia Commons (es. foto Casa Bianca, Parlamento/Commissione europea «© Unione europea», Nasa, Wafa/APAimages CC BY-SA, Kremlin.ru CC BY 4.0).
- MAI foto di agenzie (Getty, AFP, Reuters, AP) o og:image dei giornali in questa pagina.
- Inserite con `Special:FilePath/<nome file>?width=1280` e `referrerpolicy="no-referrer"`, una per blocco, pertinente al contenuto, diversa ogni settimana quando possibile.
- Sotto ogni foto: didascalia + «Foto: autore, licenza» con link alla pagina del file.
- Nel footer resta la nota: foto di pubblico dominio o con licenza libera da Wikimedia Commons, rimozione su richiesta entro 24 ore.

## Struttura e pubblicazione
- Mantenere identici HTML/CSS della pagina e della card: cambiano solo testi, foto e date.
- Controllo con screenshot desktop e mobile (nessuno scroll orizzontale).
- Commit e push solo di `settimana/fatti.html` e, per le date della card, di `index.html`. Prima del push: git fetch + rebase; mai push --force.

---

## Archivio delle settimane (Mario, 15/12/2026, regola permanente)
- In fondo a `settimana/fatti.html` c'è «Le settimane precedenti»: elenco diviso per mese, con date, una frase presa da «In poche parole» e «Leggi →». Sotto il titolo c'è il pulsante «Settimane precedenti ↓».
- Ogni settimana passata ha la sua pagina `settimana/AAAA-MM-GG.html` (data del lunedì), con i 4 blocchi e le foto di allora. L'archivio parte dal 5 ottobre 2026 e non si cancella mai nessuna settimana.
- Lo fa SOLO lo script `python3 strumenti/archivia_settimane.py`. Ogni lunedì la parte 3 scrive la settimana nuova e poi lo lancia: la settimana vecchia entra da sola nell'elenco. `strumenti/archivia.py` lo rilancia ogni mattina come riserva.
- Non modificare a mano l'elenco (tra i commenti `<!-- archivio-settimane: inizio -->` e `<!-- archivio-settimane: fine -->`), il blocco `<style id="archivio-settimane">`, il pulsante e le pagine archiviate.

---

# 51. SPAZIO PARTNER — VETRINA GRATUITA (BOX NELL'INDEX + PAGINA «COME FUNZIONA»)
Regola vincolante e permanente (Mario, 14/10/2026).

## Cos'è
Una vetrina gratuita per chi vuole farsi conoscere: aziende, partite Iva, professionisti, artigiani, negozi, studi, ristoranti, servizi — di tutta Italia (non solo locali), con priorità alle aziende della zona. Gli annunci sono gratuiti, separati dalle notizie e non influenzano la redazione. Ogni annuncio resta pubblicato 30 giorni.

## Posizione e layout nell'index (FISSO)
- Il box `<div class="partner-box">` sta SUBITO SOTTO la card «I fatti della settimana» (`.week-card`), stessa larghezza (max 1260px).
- CSS dedicato nel blocco `<style id="spazio-partner">` dentro `<head>`: non modificarlo senza richiesta di Mario.
- AGGIORNAMENTO (Mario, 25/10/2026): l'intestazione con la scritta e i due pulsanti NON sta più nel box: è stata spostata nel FOOTER (`<div class="footer-note footer-partner">`, subito dopo la riga Redazione/email). Nel box sotto «I fatti della settimana» restano SOLO le 3 card degli sponsor, nella stessa posizione. Testo e pulsanti del footer (sotto) restano identici.
- Intestazione (ora nel footer): «**Spazio partner** · una vetrina gratuita per farsi conoscere» + frase «Separati dalle notizie, non influenzano la redazione» + due pulsanti:
  - «Come funziona →» → `spazioPartner/comeFunziona.html`;
  - «Candidati →» (dorato pieno, classe `partner-apply`) → `spazioPartner/comeFunziona.html#candidati`.
- Sotto: 3 spazi (`.partner-card.partner-empty`) con scritto SOLO «Spazio partner», tre colori diversi (oro, blu, verde), bordo tratteggiato; ognuno porta a `spazioPartner/comeFunziona.html#candidati`.
- Desktop: 3 spazi affiancati su una riga. Mobile (≤640px): uno sotto l'altro, pulsanti a tutta larghezza, nessuno scroll orizzontale.
- Quando arriverà un annuncio reale, si sostituisce il contenuto di uno spazio (logo, nome, una riga, link) mantenendo la stessa struttura; un annuncio dura 30 giorni.

## Pagina `spazioPartner/comeFunziona.html` (stile delle pagine interne, come `settimana/fatti.html`)
- Testata: etichetta «Spazio partner», titolo «Come funziona», sottotitolo «Una vetrina gratuita per chi vuole farsi conoscere, in tutta Italia. Priorità alle aziende della zona.», badge «Annunci gratuiti».
- 01 · Cos'è — «Una vetrina per chi vuole farsi conoscere»: «Uno spazio gratuito aperto ad aziende, professionisti e partite Iva di tutta Italia.» + annunci sempre segnalati come «Spazio partner».
- 02 · La nostra promessa (box blu) — gli annunci non toccano le notizie (4 punti).
- 03 · Chi può partecipare — «Tutti» (aziende di ogni dimensione, partite Iva e liberi professionisti, artigiani/negozi, studi, ristoranti, servizi).
- 04 · Chi non può partecipare — partiti/candidati/associazioni politiche, scommesse, prestiti facili e investimenti rischiosi, prodotti per la salute senza prove, attività illegali.
- 05 · In pratica — «Annunci gratuiti, priorità alla zona»: «Gli annunci sono gratuiti e aperti a tutti, con priorità alle aziende della zona.» / «Ogni annuncio resta pubblicato 30 giorni.» / contenuto dell'annuncio (logo, nome, una riga, link).
- Box «Come candidarsi» (`id="candidati"`): 4 voci da inviare, indirizzo email visibile, pulsante «Copia indirizzo», pulsanti «Scrivi dalla tua posta →» (mailto con oggetto «Spazio partner – candidatura») e «Scrivi con Gmail →».
- 06 · Rimozione — «Quando un annuncio viene tolto»: se non rispetta le indicazioni della pagina o su richiesta dell'attività.

## Divieti di testo (Mario, 14/10/2026)
- NON scrivere nulla su costi, «0 €», «fase di prova», futuri pagamenti o termini economici: solo «annunci gratuiti».
- NON usare «Le regole valgono sempre» né «per presentarsi ai lettori de Il Contribuente».
- Email della redazione: SOLO redazione.ilcontribuente@protonmail.com.
- Il footer legale dell'index resta com'è (Mario, 14/10/2026): la spiegazione sta tutta nella pagina Spazio partner.

## Sponsor attivi (pubblicati il 20/10/2026)
- I 3 spazi vuoti sono stati sostituiti dalle card dei 3 sponsor (logo, nome, una riga, «Scopri →»):
  - **Autotrasporti Bitetti** → `spazioPartner/bitetti/` (oro);
  - **La Lucana Infissi** → `spazioPartner/lucana/` (blu);
  - **Michele Testigrosso Barber** → `spazioPartner/testigrosso/` (verde; immagine principale: locandina «Cento»).
  - **Ilaria Collins** → `spazioPartner/ilariacollins/` (vino; studio di produzione pubblicitaria, spot con l'IA; immagine principale: fotogramma «Golden Reveal»). Aggiunta l'11/12/2026 come QUARTA card nello stesso box, dopo Testigrosso.
- Ogni sponsor ha la sua cartella con `index.html`, logo e foto. Nelle pagine sponsor NON c'è la riga «Annuncio gratuito · separato dalle notizie» (tolta su richiesta di Mario).

## REGOLA ASSOLUTA (Mario, 20/10/2026) — MAI TOCCARE
Dal 21/10/2026 il box «Spazio partner» dell'index (card degli sponsor, dall'11/12/2026 sono 4 con Ilaria Collins, + CSS `<style id="spazio-partner">` e `<style id="spazio-partner-4">`) e le pagine `spazioPartner/bitetti/`, `spazioPartner/lucana/`, `spazioPartner/testigrosso/`, `spazioPartner/ilariacollins/` NON vanno MAI toccati, modificati o rimossi. Si copiano IDENTICI in ogni edizione. Li toglie solo Mario, quando decide lui (nessuna scadenza automatica). In tutto l'index ci sono 10 `.partner-card` (4 sponsor + 3 + 3 spazi vuoti).

## Rassegna quotidiana
Le attività notturne (parte 1 e parte 2) partono dall'index pubblicato: box e CSS «Spazio partner» vanno copiati IDENTICI ogni giorno, mai rimossi o modificati.

---


## QUARTO SPONSOR — ILARIA COLLINS (Mario, 11/12/2026) — MAI TOCCARE
- Il box sponsor sotto «I fatti della settimana» ha ora 4 card: Autotrasporti Bitetti, La Lucana Infissi, Michele Testigrosso Barber, Ilaria Collins (in quest'ordine). La card di Ilaria Collins porta a `spazioPartner/ilariacollins/`.
- Responsive con il blocco `<style id="spazio-partner-4">`, subito dopo `<style id="spazio-partner">`: 4 card affiancate su computer, 2 per riga sotto i 1100 px (tablet), 1 per riga sotto i 640 px (telefono). Vale solo per la griglia con 4 card: i due box vuoti (Confronto e Cronaca dalle città) restano a 3 spazi.
- Loghi delle 4 card (Mario, 11/12/2026): tutti uguali, quadrati 72 px su computer e tablet, 62 px su telefono (regole in `spazio-partner-4`). Il logo di Ilaria Collins ha la stessa misura degli altri, né più grande né più piccolo.
- Pagina di Ilaria Collins: sezioni 01 L’idea regalo, 02 Lo studio, 03 Il metodo, 04 Chi siamo (con la sola foto di gruppo `squadra.jpg`, niente ritratti singoli: scelta di Mario), poi Contatti. In alto e in fondo, prima di «Fai un regalo speciale», c’è il pulsante «Chi siamo →» che porta a https://www.ilariacollins.it/#chi-siamo (Mario, 11/12/2026).
- Card, CSS `spazio-partner-4` e pagina `spazioPartner/ilariacollins/` (index.html, logo.png, golden-reveal.jpg) si copiano IDENTICI in ogni edizione, mai modificati o rimossi. Vale per tutte le attività notturne (parte 1, 2 e 3).
- NESSUNA SCADENZA: gli sponsor non hanno più la scadenza dei 30 giorni. Li toglie solo Mario, quando decide lui. Mai rimuovere uno sponsor di propria iniziativa.

# 52. REPORT MATTUTINO — 5 NOTIZIE PRINCIPALI
Regola permanente (Mario, 14/10/2026; aggiornata il 17/11/2026): il report mattutino della parte 3 si apre SEMPRE con le 5 principali notizie del giorno (titolo in grassetto e 1-2 frasi semplici ciascuna), poi le righe di controllo (archivio, prima pagina, sezioni vecchie e agenda, canonical e robots, nomi del giornale, foto, approfondimenti fissi; il lunedì «I fatti della settimana»).



## 53. Immigrazione in Europa (Mario, 24/10/2026)
- Il link a `immigrazioneEuropa/immigrazione.html` NON sta più negli "Approfondimenti fissi" della sidebar: è una card `.toc-dashboard-card` (tag «Dashboard», etichetta «Immigrazione in Europa») sotto l'indice, subito DOPO «Dati Immigrazione». Ordine fisso: Dati Immigrazione, Immigrazione in Europa, Sicurezza Pubblica, Petrolio Basilicata (quest'ultima dal 06/12/2026 porta alla pagina `petrolioBasilicata/petrolio.html`). La pagina Immigrazione in Europa la aggiorna ogni mattina la parte 3.
- Nella pagina `immigrazione.html`, sotto il titolo, il riepilogo NON è più un paragrafo unico. Struttura fissa `.im-brief`: 4 card cifre (sbarchi Italia, rimpatri, ingressi Ue, morti e dispersi), poi i blocchi «Italia», «Le rotte verso l'Europa» (tabella), «Meno arrivi, non meno vittime», «Gli ultimi fatti» (una riga per fatto con data a sinistra). Frasi brevi. Ogni giorno si aggiornano solo numeri, date e testi; la struttura e il CSS non si toccano.

## 54. Ultime news e immagini grandi (Mario, 25/10/2026)
- [SUPERATO il 26/10/2026, vedi sezione 56: Ultime news eliminata] Ultime news (`#ultime-news`): da oggi UN SOLO articolo (`sciopero-1`, class `article lead`), la notizia che sceglie la redazione. Il 25/10 era la MotoGP annullata a Phillip Island: 2 righe di testo in grassetto, foto grande, fonti con data e ora, senza `.body-extra` né pulsante.
- Immagini: 420 px desktop / 230 px mobile in tutta la rassegna (vedi sezione 9, blocco `<style id="immagini-grandi">`).
- Spazio partner (25/10/2026): scritta e pulsanti «Come funziona →» / «Candidati →» spostati nel footer; le 3 card sponsor restano sotto «I fatti della settimana» (vedi sezione 51).

## 55. Solo foto libere (Mario, 25/10/2026)
- Dal 25/10/2026 tutte le foto della rassegna sono libere (Wikimedia Commons, pubblico dominio / CC0 / CC BY / CC BY-SA) con attribuzione nel blocco fonti. Mai più og:image dei giornali. Regole complete: sezione 9, regola prioritaria; footer: sezione 49.

## 56. Ultime news eliminata — Spazio partner sotto il Confronto (Mario, 26/10/2026)
- REGOLA PERMANENTE: la sezione «Ultime news» (`#ultime-news`, riquadro rosso «Scioperi e mobilitazioni») è ELIMINATA per sempre dall'index, insieme alla sua voce nell'indice e alle voci «ULTIME NEWS» nel ticker. NON va mai ricreata, a meno che Mario non la chieda esplicitamente. Le regole precedenti su Ultime news (sezioni 9, 54 e memoria del 17/10 e 25/10) sono superate. Il blocco CSS `<style id="immagini-grandi">` resta identico (il selettore `#ultime-news` non fa danni).
- Subito SOTTO la sezione Confronto (prima di «Dall'estero») c'è un box `<div class="partner-box partner-box-confronto">` con l'intestazione «Spazio partner · una vetrina gratuita per farsi conoscere», la frase «Separati dalle notizie, non influenzano la redazione», i pulsanti «Come funziona →» (`spazioPartner/comeFunziona.html`) e «Candidati →» (`spazioPartner/comeFunziona.html#candidati`), e 3 spazi vuoti `.partner-card.partner-empty` (oro, blu, verde) con scritto solo «Spazio partner», collegati a `spazioPartner/comeFunziona.html#candidati`. Usa il CSS esistente `<style id="spazio-partner">`. Va copiato IDENTICO ogni giorno; quando arriva uno sponsor si sostituisce il contenuto di uno spazio. Il box dei 3 sponsor sotto «I fatti della settimana» resta com'è.
- AGGIUNTA (Mario, 26/10/2026): un SECONDO box identico, `<div class="partner-box partner-box-disagio">` (stessa intestazione, stessi pulsanti, 3 spazi vuoti oro/blu/verde collegati a `spazioPartner/comeFunziona.html#candidati`), sta subito SOPRA la sezione «Cronaca dalle città» (tra Italia e Cronaca dalle città). Va copiato IDENTICO ogni giorno. In totale gli spazi partner sono 9: 3 occupati dagli sponsor (sotto «I fatti della settimana») e 6 liberi (3 sotto il Confronto, 3 sopra Cronaca dalle città).

## 57. FOTO SOLO GRATUITE E LIBERE — REGOLA IMPERATIVA (Mario, 26/10/2026, "non voglio rischiare nulla")
Regola vincolante, permanente e IMPERATIVA dal 27/10/2026, con priorità su ogni altra regola sulle immagini, in TUTTO il sito (index.html, Confronto, approfondimenti, «I fatti della settimana», ogni pagina):
- Si usano SOLO immagini gratuite e libere da Wikimedia Commons / Wikipedia o archivi simili che dichiarano una licenza libera (es. archivi di enti pubblici in pubblico dominio come Nasa o Casa Bianca, Kremlin.ru CC BY 4.0, Unione europea con riuso libero). Licenze ammesse: pubblico dominio, CC0, CC BY, CC BY-SA. Preferire pubblico dominio e CC0.
- VIETATO SEMPRE: og:image dei giornali, foto di agenzie (Ansa, Reuters, AP, AFP, Getty, LaPresse…), foto prese da siti di notizie o social, licenze NC/ND, «fair use», licenze dubbie o non indicate, immagini generate con IA.
- Per OGNI foto, prima di usarla, VERIFICARE autore e licenza (dai risultati di ricerca sulla pagina File: di Commons o dalla pagina dell'archivio). Se autore e licenza NON si riescono a verificare, quella foto NON si usa: cercarne un'altra la cui licenza sia verificabile.
- Didascalia/attribuzione sempre completa: autore, licenza, link alla pagina del file (vedi sezione 9). Mai la dicitura generica «(autore e licenza)».
- Non modificare le foto in modo sostanziale (niente scritte sopra, fotomontaggi): restano come da sezione 9.
- Nel report mattutino segnalare ogni foto per cui la verifica è stata incerta.

## 58. RASSEGNA LEGGERA — RISPARMIO DEL LIMITE SETTIMANALE (Mario, 27/10/2026)
Mario ha raggiunto il 78% del limite settimanale: le due attività notturne restano, ma più leggere. Questa sezione prevale sulle sezioni 11 (numero di articoli) e 42 (approfondimenti ogni giorno) e sulla regola «stesso numero di articoli del giorno prima».
- Numero di articoli: vedi sezione 11 (aggiornata al 6/12/2026). Il CSS gestisce da solo il layout a 3 e a 2.
- Niente subagenti: ogni attività lavora da sola, in sequenza.
- Tetto di ricerche: al massimo 49 WebSearch per la parte 1 (dal 15/12/2026) e 46 per la parte 2 (dal 26/12/2026: 44 + 2 per «La buona notizia»), come nelle istruzioni delle attività.
- Approfondimenti fissi (SuperPotenze, sanzioni, immigrazioneEuropa, guerre, glossario, dazi, conflittiMondo): li aggiorna OGNI MATTINA SOLO la parte 3 (Mario, 06/12/2026). La parte 2 non li tocca, nemmeno il lunedì.
- Lettura economica: di SKILL.md leggere le sezioni utili al lavoro (7-15, 29-37, 47, 54-58), non tutto il file; di index.html estrarre solo le sezioni da rifare con script, senza leggerlo per intero.
- Controllo finale: uno screenshot desktop e uno mobile della pagina, non uno per sezione.

- AGGIUNTA (Mario, 10/11/2026; AGGIORNATA 23/11/2026): il lunedì la parte 3 (archivio del mattino, non più la parte 2) fa SEMPRE anche «I fatti della settimana» (sezione 50: settimana/fatti.html + date della card nell'index). Non va mai saltata. Il tag di Google Analytics e il banner cookie in `<head>` di ogni pagina non vanno mai toccati (sezione 60). Nessun editoriale del giorno prima resta nell'index (sezione 61).

## 59. VIDEO IN EVIDENZA (Mario, 10/11/2026)
Sezione fissa dell'index, approvata da Mario il 10/11/2026. Posizione: subito dopo il box «Spazio partner» del Confronto, prima di «Dall'estero» (`<div class="section" id="estero">`).
- Il blocco `<style id="video-evidenza-css">` e la struttura HTML di `#video-evidenza` si copiano IDENTICI ogni giorno. Mai toccare CSS o struttura.
- Ogni giorno cambiano solo i 4 riquadri: ID del video (nel link e nell'immagine), titolo, fonte.
- Sempre 4 riquadri, mai di più né di meno.
- Video SOLO da YouTube. Nessun video caricato: solo link `https://www.youtube.com/watch?v=ID` e anteprima `https://i.ytimg.com/vi/ID/hqdefault.jpg`.
- Canali: ANSA, Rai News, Sky TG24, La7 Attualità, Il Fatto Quotidiano, Fanpage, Euronews Italiano, BBC News, DW News, France 24, Al Jazeera English, CGTN, APT (Associated Press) e TV locali per le notizie della Basilicata/Sud. Mai 2 video dello stesso canale nello stesso giorno.
- Ogni video è legato a una notizia del giorno nel quotidiano. Caricato nelle ultime 12-24 ore, MAI oltre le 24 ore (Mario, 28/11/2026). Vale per tutti i video (Video in evidenza e Cronaca dalle città · I video).
- Sui temi controversi (guerre, Gaza, Russia-Ucraina) alternare voci diverse.
- Titolo scritto dalla redazione (non copiato dal canale), una frase breve. Fonte: «Fonte: NOME CANALE · YouTube».
- L'ID del video deve venire da un risultato di ricerca reale (es. WebSearch «site:youtube.com …»). Mai inventare un ID. Se non si trova un video nuovo verificato, lasciare quello del giorno prima.
- Responsive già verificato: 4 colonne su schermi larghi, 2 su tablet, su telefono UNO SOTTO L'ALTRO in verticale a piena larghezza (Mario, 10/11/2026: mai scorrimento laterale); nessuno sbordamento della pagina.
- Collegamento fisso: nel riquadro delle card sotto l'indice (`.toc-dashboards`), PRIMA card prima di «Dati Immigrazione»: `<a class="toc-dashboard-card" href="#video-evidenza"><span class="toc-dashboard-tag">Video</span><span class="toc-dashboard-label">Video in evidenza</span></a>` (Mario, 10/11/2026). Copiarla identica ogni giorno.

## 60. GOOGLE ANALYTICS E BANNER COOKIE (Mario, 10/11/2026)
- Google Analytics è attivo su TUTTE le pagine HTML del sito (index.html, template.html, settimana/, approfondimenti, spazioPartner/, redazione.html, archivio.html, rassegne/). ID di misurazione: `G-M2CGSNEM9B` (stream «ilcontribuente.com»).
- Il codice sta subito dopo `<head>`, nel blocco che inizia con il commento `<!-- Google tag: si attiva solo dopo il consenso (banner cookie) -->`. Contiene: il banner «Accetta / Rifiuta» (id `ic-cookie-banner`), il link «Cookie» in fondo alla pagina (id `ic-cookie-link`) e la funzione che carica `https://www.googletagmanager.com/gtag/js?id=G-M2CGSNEM9B` con `gtag('config','G-M2CGSNEM9B')` SOLO dopo «Accetta». La scelta è salvata nel browser (localStorage `ic_consenso_cookie` = `si`/`no`).
- BANNER LEGGIBILE SU TUTTI I DISPOSITIVI (Mario, 15/12/2026): il banner sta sempre dentro lo schermo (al massimo l'80% dell'altezza; se il testo è lungo scorre, i pulsanti restano visibili), con «Rifiuta», «Accetta» e la «×», che vale come «Rifiuta». La finestra di benvenuto compare solo DOPO la scelta sui cookie (controllo in `showOverlay` di `index.html` e `template.html`): i due messaggi non devono mai accavallarsi. Non togliere né modificare.
- Regola GDPR: Analytics non deve MAI partire prima del consenso. Il blocco va copiato IDENTICO in ogni edizione e in ogni pagina nuova; non va tolto, spostato né modificato senza richiesta esplicita di Mario.
- Ogni pagina nuova del sito deve avere lo stesso blocco subito dopo `<head>`.
- Controllo: Google Analytics → Report → Tempo reale (conta solo chi clicca «Accetta»; le visite totali restano in Cloudflare Web Analytics).

## 61. EDITORIALE (Mario, 10/11/2026)
- ECCEZIONE (Mario, 02/12/2026): l'editoriale del 2 dicembre 2026 «La Grande Israele si costruisce alla luce del sole…» (sezione `#editoriale`, firma M.B., immagine `assets/editoriali/2026-12-02-grande-israele.jpg`, voce «Editoriale» nell'indice) è restato online dal 2 al 5 dicembre 2026 ed è stato tolto il 6 dicembre 2026 (eccezione conclusa).
- Un editoriale della redazione (sezione `#editoriale`, prima del Confronto) vale SOLO per il giorno in cui è pubblicato. Nell'edizione del giorno dopo va eliminato insieme alla sua voce nell'indice e nel ticker, ai suoi badge e al conteggio delle fonti, a meno che Mario non ne scriva uno nuovo per quel giorno. Lo stesso vale per un «Approfondimento» aggiunto a mano in `#editoriale`. Se resta, lo toglie la parte 3 la mattina (Mario, 06/12/2026).

## 62. VIDEO E CONFRONTO — REGOLE DELL'11/11/2026 (Mario)
### Video in evidenza (#video-evidenza) — modifica alla sezione 59
- A ogni rassegna (parte 2) i 4 video vanno cambiati TUTTI E 4. Mai lasciare un video del giorno prima: la frase della sezione 59 «se non si trova un video nuovo verificato, lasciare quello del giorno prima» è SUPERATA.
- Ogni video è legato a una notizia pubblicata oggi nel Contribuente, possibilmente 4 notizie diverse. Se per una notizia non c'è un video, si sceglie un'altra notizia del giorno.
- Controllo finale con script: nessun ID uguale a quelli dell'edizione precedente.

### Video Disagio città (#video-disagio) — sezione nuova
- Posizione FISSA: `<div class="section" id="video-disagio">` subito DOPO la sezione Disagio città e PRIMA di Europa. CSS proprio nel blocco `<style id="video-disagio-css">` (copia di quello di #video-evidenza). Struttura e CSS si copiano identici ogni giorno.
- Titolo «Video Disagio città», 4 riquadri `.ve-card`, nota sotto: «Violenza e disagio nelle città italiane negli ultimi giorni. I video si aprono su YouTube e restano di proprietà dei rispettivi autori.»
- Ogni giorno (parte 2) 4 video NUOVI su violenze e disagio nelle città italiane delle ultime 12-24 ore, mai oltre le 24 ore (Mario, 28/11/2026) (accoltellamenti, risse, aggressioni, rapine, baby gang, degrado, spaccio, insicurezza in stazioni e quartieri), anche fatti non presenti negli articoli; meglio se quelli di Disagio città. Città diverse, mai uguali al giorno prima né a #video-evidenza.
- Cambiano solo ID (link e anteprima i.ytimg.com), titolo `.ve-title` scritto dalla redazione e fonte `.ve-src` («Fonte: NOME CANALE · YouTube», o «Fonte: YouTube» se il canale non è noto). ID solo da URL YouTube usciti dalle ricerche, mai inventati.
- La parte 1, quando rifà Disagio città, sostituisce solo quella sezione e NON cancella né sposta #video-disagio.
- Card fissa nell'indice (`.toc-dashboards`), subito dopo «Video in evidenza»: `<a class="toc-dashboard-card" href="#video-disagio"><span class="toc-dashboard-tag">Video</span><span class="toc-dashboard-label">Video Disagio città</span></a>`. Copiarla identica ogni giorno.

### Confronto — ricerca approfondita
- Parte 1: 5 ricerche dedicate al Confronto (aggiornato: istruzioni della parte 1), fatte per prime, su agenzie italiane (Ansa, Adnkronos, Agi, Avvenire, Quotidiano Nazionale, Il Post) e straniere delle parti in causa (es. Tass, Interfax, Meduza, Kyiv Independent, Ukrainska Pravda, Reuters, Ap).
- Usare per prime le notizie uscite dopo mezzanotte; riportare numeri e frasi testuali dei protagonisti, non formule generiche. Includere tutti gli attori principali (le parti, i mediatori, Europa e Italia se coinvolte) e le indiscrezioni dei grandi giornali con le eventuali smentite.
- Prima di pubblicare: un'ultima ricerca sugli sviluppi delle ultime ore.
- Parte 2: 1 ricerca di controllo sul tema del Confronto (aggiornato: istruzioni della parte 2); se mancano fatti importanti li aggiunge ai testi e alle fonti, senza cambiare struttura, immagini o numero di voci.
- AGGIUNTA (Mario, 11/11/2026): in «Video Disagio città» inserire ogni giorno, se si trovano, 1 o 2 video di cronaca di **Antenna Sud** (www.antennasud.com, tv locale pugliese; canale YouTube «Antenna Sud - canale 14», titoli nel formato «GG MESE AAAA - CITTÀ, FATTO»). Cercarli con WebSearch (es. «site:youtube.com "Antenna Sud"» + accoltellato/aggressione/rapina/arresti, oppure «site:antennasud.com» + cronaca per trovare i fatti del giorno e poi il video su YouTube). Stesse regole degli altri riquadri: ultime 12-24 ore, ID solo da URL YouTube usciti dalle ricerche, «Fonte: Antenna Sud · YouTube». Se non se ne trovano di recenti, i 4 riquadri si riempiono con altri video.
- AGGIORNAMENTO (Mario, 11/11/2026, sostituisce la riga precedente su Antenna Sud): in «Video Disagio città» il 4° riquadro (l'ultimo) è RISERVATO ogni giorno ad Antenna Sud, 1 solo video. Ordine di ricerca: (1) un reel/video recente di cronaca dal profilo Instagram di Antenna Sud (@antenna_sud), cercato con WebSearch «site:instagram.com antenna_sud» + parole di cronaca; si mette SOLO il link al post (mai scaricare né ricaricare il video): href="https://www.instagram.com/reel/CODICE/" (o /p/CODICE/), nel .ve-thumb niente <img> ma solo il tasto ▶, fonte «Fonte: Antenna Sud · Instagram»; (2) se non si trova, un video di cronaca recente del canale YouTube «Antenna Sud - canale 14» («Fonte: Antenna Sud · YouTube»); (3) se non si trova nemmeno quello, il video in evidenza del Tg Interregionale dalla pagina https://www.antennasud.com/edizioni-tg/ (WebFetch), titolo «Puglia e Basilicata, il Tg di Antenna Sud…». Gli altri 3 riquadri restano video di disagio da altre città italiane.
- AGGIORNAMENTO (Mario, 11/11/2026, sostituisce le righe precedenti su Antenna Sud): il riquadro Antenna Sud usa SOLO YouTube, niente Instagram. Prima un video di cronaca recente del canale «Antenna Sud - canale 14»; se non c'è, il video in evidenza del Tg Interregionale dalla pagina https://www.antennasud.com/edizioni-tg/ (diverso da quello del giorno prima). «Fonte: Antenna Sud · YouTube».
- RINOMINA (Mario, 11/11/2026): la sezione video #video-disagio e la sua card nell'indice si chiamano «Cronaca dalle città» (non più «Video Disagio città»). L'id #video-disagio e il CSS restano uguali.

## 63. «DISAGIO CITTÀ» DIVENTA «CRONACA DALLE CITTÀ» (Mario, 11/11/2026)
- La sezione di articoli `#disagio` si chiama ora «Cronaca dalle città» ovunque: etichetta `<span class="section-tag tag-sicurezza">Cronaca dalle città</span>` (classe tag-sicurezza invariata), voce dell'indice, filtro della Mappa delle notizie (data-geo3d="disagio"), titolo nella mappa (JS meta disagio.title), ticker («CRONACA DALLE CITTÀ · …»). Gli id (#disagio, partner-box-disagio, data-geo3d="disagio") restano invariati.
- La sezione video `#video-disagio` ha il titolo «Cronaca dalle città · I video»; la sua card nell'indice resta «Cronaca dalle città» con tag VIDEO.
- Le regole di contenuto della vecchia «Disagio città» (sezione 20) restano valide per «Cronaca dalle città».

## 64. PRIMO PIANO (Mario, 11/11/2026)
- Sezione `<div class="section" id="primo-piano">` (etichetta `<span class="section-tag tag-migra">Primo piano</span>`), SUBITO PRIMA del Confronto, con voce «Primo piano» come prima voce dell'indice e voce «PRIMO PIANO · …» come prima del ticker. Un solo articolo lungo (class="article lead", id="primo-piano-1") con «Da sapere per capire». È un approfondimento sui fatti con le diverse voci, non un'opinione.
- Lo scrive Mario (o Claude su sua richiesta) durante il giorno. Come l'editoriale (sezione 61), vale SOLO per il giorno in cui è pubblicato: nell'edizione notturna successiva la parte 1 elimina la sezione #primo-piano, la sua voce dell'indice e la sua voce nel ticker (badge e conteggio fonti li ricalcola la parte 2), a meno che Mario non ne abbia chiesto uno nuovo per quel giorno.
- AGGIORNAMENTO (Mario, 11/11/2026, sostituisce il secondo punto qui sopra): il Primo piano è una SEZIONE FISSA. Ogni notte la parte 1 la rifà con la notizia più importante del giorno (diversa dal Confronto e dal Primo piano del giorno prima): un articolo di 250-320 parole (aggiornato: istruzioni della parte 1), almeno 3 fonti di testate diverse, posizioni delle parti con frasi testuali, confronto con l'Italia quando c'entra. La parte 2 la mette come prima voce del ticker e la conta in badge e fonti.
- NIENTE BOX «CHI È» (Mario, 20/12/2026, regola permanente: «riporta la notizia così come in primo piano»): nel Primo piano NON si mette più il box «Chi è · …» (`<div class="duel" id="chi-e">` con «La storia» e «Le posizioni discusse») né il suo `<style id="chi-e-css">`. Vale per tutte le parti (1, 2 e 3) e prevale su qualsiasi altra istruzione: se lo trovi in index.html, toglilo insieme al suo stile.

## 65. IMMAGINI SEMPRE INERENTI ALLA NOTIZIA (Mario, 11/11/2026, "sempre e ripeto sempre")
- Ogni foto deve mostrare il fatto, le persone, il luogo o l'oggetto di cui parla l'articolo. Mai foto generiche o scollegate (es. viste dallo spazio, panorami notturni) quando la notizia riguarda persone o fatti precisi. Restano valide le regole sulle licenze libere (sezioni 9 e 57): se una foto pertinente non ha licenza verificabile, cercarne un'altra pertinente.
- Immagine del Primo piano: blocco fisso `<style id="primo-piano-css">` (Mario, 11/11/2026), molto più grande delle altre (fino a 700px su computer, quasi quadrata su telefono). Va copiato identico ogni giorno, mai toccato.

## 66. CANONICAL E ROBOTS SU OGNI PAGINA — REGOLA UNICA E PERMANENTE (Mario, 23/11/2026)
- OGNI pagina HTML del sito, presente e futura (prima pagina, edizioni archiviate, archivio, «I fatti della settimana», approfondimenti e sottopagine, glossario, redazione, Spazio partner con «Come funziona» e pagine sponsor), deve avere in `<head>`:
  - UN SOLO `<link rel="canonical">` con il proprio indirizzo (prima pagina: `https://ilcontribuente.com/`; pagine sponsor: `…/spazioPartner/<nome>/`; edizioni: `…/rassegne/AAAA-MM-GG.html`);
  - `<meta name="robots">` e `<meta name="googlebot">` con «index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1».
- Una volta inserite, queste righe NON si toccano MAI PIÙ: nessuna attività (parte 1, parte 2, parte 3) le toglie o le modifica. Quando si aggiorna una pagina cambiano solo testi, dati, date e foto nel `<body>` (più meta description e date previste).
- Ogni pagina nuova (nuovo sponsor, nuovo approfondimento, ecc.) nasce già con canonical e robots.
- Eccezione unica alla sezione 51: nelle pagine dello Spazio partner si può toccare solo questo blocco SEO in `<head>`; il resto resta MAI TOCCARE.
- `strumenti/archivia.py` garantisce un solo canonical nelle edizioni archiviate e canonical e robots in archivio.html.
- Controllo: ogni mattina la parte 3 verifica tutte le pagine e rimette ciò che manca.
- ANTEPRIMA SOCIAL E DESCRIZIONE (Mario, 23/11/2026): ogni pagina ha anche `<meta name="description">` e le meta di anteprima per i social (og:type, og:site_name, og:locale, og:title, og:description, og:url, og:image = `og_image.png`, twitter:card/title/description/image), sotto il commento «Anteprima social e descrizione, non rimuovere». Come canonical e robots, non si toccano mai; ogni pagina nuova nasce con queste righe.
- DESCRIZIONE CORTA (Mario, 09/12/2026): `meta description`, `og:description` e `twitter:description` di ogni pagina restano sotto i 160 caratteri. Negli approfondimenti NON si aggiunge a ogni aggiornamento una frase «fino a…» in coda: la descrizione resta fissa (es. dazi1.html: «Dazi e guerre commerciali: la cronologia verificata dai dazi di Trump del 2025 a oggi, con Usa, Cina, Ue e Canada. Aggiornata ogni giorno.»). Una descrizione lunghissima aveva fatto scartare dazi1.html da Google.
- PAGINA 404 (`404.html`, Mario, 23/11/2026): pagina di errore per gli indirizzi sbagliati, con link a prima pagina, archivio, fatti della settimana e glossario. È l'UNICA eccezione alla regola: ha `robots` «noindex, follow» e nessun canonical (una pagina di errore non va nei risultati di Google). Non va aggiunta alla sitemap.
- NOMI DEL GIORNALE NEI DATI STRUTTURATI (Mario, 23/11/2026, MAI TOGLIERE): nel JSON-LD di `index.html` e `template.html` il `NewsMediaOrganization` ha `alternateName` con «Il Contribuente Redazione», «Redazione Il Contribuente», «Il Contribuente quotidiano», «Il Contribuente giornale», «Il Contribuente notizie», «Il Contribuente news», «Il Contribuente rassegna stampa»; il `WebSite` (name «Il Contribuente») ha `alternateName` con «Il Contribuente quotidiano», «Il Contribuente giornale», «Il Contribuente notizie», «Il Contribuente news», «Il Contribuente rassegna stampa». Servono perché Google riconosca il sito con questi nomi (e non lo chiami «Cloudflare»). Le rassegne notturne aggiornano solo date e campi temporali del JSON-LD: questi nomi restano identici. La parte 3 li controlla ogni mattina e li rimette se mancano.
- `wrangler.jsonc` (Mario, 23/11/2026): file di configurazione di Cloudflare che attiva la pagina 404 (`not_found_handling: "404-page"`). Funziona (verificato il 23/11/2026). NON modificarlo né cancellarlo: un errore lì può bloccare la pubblicazione del sito.
- CONTROLLO PRIMA DI OGNI PUSH (Mario, 25/11/2026, OBBLIGATORIO, MAI SALTARE): dopo ogni modifica a `index.html` (parte 1, parte 2, parte 3, correzioni) lanciare `python3 strumenti/controlla_pagina.py index.html template.html`. Se stampa «ROTTA» NON fare push: correggere (di solito un `</div>` in più o in meno, o la nota «Edizione … Orari italiani» del giorno prima rimasta accanto a quella nuova: va SOSTITUITA, mai aggiunta) e rilanciare finché dice «OK». Il 25/11/2026 una nota del giorno prima con un `</div>` in più ha spostato tutte le sezioni fuori da `.main-col` e Primo piano e Confronto si sono sovrapposti.


# DALL'ESTERO — PRIMA NOTIZIA SEMPRE CON DUE VERSIONI OPPOSTE (Mario, 30/11/2026)
- Da oggi in poi la PRIMA notizia della sezione «Dall'estero» (id="estero") è SEMPRE raccontata con DUE punti di vista esattamente opposti, spiegati chiaramente, come il Confronto ma con 2 voci.
- Struttura (sotto section-head e context-box, prima di <div class="articles">): <div class="duel"> con <div class="duel-fact"> «Il fatto · Due versioni», poi <div class="duel-grid"> con <div class="duel-side left"> (VERSIONE A) e <div class="duel-side right"> (VERSIONE B), ognuna con foto, <span class="duel-tag">VERSIONE A — …</span>, <div class="duel-headline"> con la tesi tra virgolette, <p class="body">, <div class="body-extra">, blocco .source con fonti e foto, pulsante «Continua a leggere»; in fondo un secondo <div class="duel-fact"> «In poche parole» con una frase.
- Le due versioni devono essere davvero OPPOSTE: si prende la posizione più netta di ciascuna parte (es. destra israeliana più dura contro Hamas), sempre con nomi, ruoli e frasi testuali attribuite, fonti diverse per ciascuna versione. Niente giudizi della redazione: i fatti restano attribuiti.
- Il resto di «Dall'estero» (la seconda notizia) resta un articolo normale in <div class="articles">.

## 67. REGOLE DEL 6 DICEMBRE 2026 (Mario) — riepilogo (le sezioni precedenti sono state allineate)
- APPROFONDIMENTI FISSI — SOLO LA PARTE 3, OGNI MATTINA: SuperPotenze (`SuperPotenze/superPower.html`), Conflitti nel mondo (`conflittiMondo/conflitto.html`), Guerre (`guerre/`), Dazi (`dazi/dazi1.html`), Sanzioni (`sanzioni/sanzioni1.html`), Immigrazione in Europa (`immigrazioneEuropa/immigrazione.html`) e Cosa significa (`glossario/glossario.html`) li controlla e aggiorna ogni mattina SOLO la parte 3 (attività delle 05:41): solo testi, dati, cifre e date quando c'è una novità vera; nel glossario da 0 a 5 termini nuovi al giorno. La parte 2 non li tocca più, nemmeno il lunedì. Layout, CSS, struttura, canonical, robots e Analytics restano identici.
- PETROLIO BASILICATA HA UNA PAGINA PROPRIA: la dashboard è stata spostata, con contenuti identici (numeri, cartina, cronologia, grafici, processi, articoli), in `petrolioBasilicata/petrolio.html`. Nell'index e in template.html non c'è più la sezione `#petrolio-basilicata`: resta SOLO la card «Dashboard · Petrolio Basilicata» sotto l'indice, che porta alla nuova pagina. NON va aggiunta all'elenco «Approfondimenti fissi» della sidebar (sarebbe doppia). La pagina NON si aggiorna in automatico: nessuna parte (1, 2, 3) la tocca; si aggiorna solo quando lo chiede Mario. È nella sitemap (anche in `PAGINE_FISSE` di `strumenti/archivia.py`).
- SICUREZZA PUBBLICA — FOTO FISSA: in cima a `#sicurezza-pubblica`, subito sotto la section-head, c'è una foto fissa, sempre la stessa: `Carabinieri_Alfa_Romeo_Giulietta.jpg` (Guillaume Vachey, CC0 — Wikimedia Commons), con il blocco `<style id="sicurezza-foto">` e il credito «Foto: …» sotto. Ha le stesse dimensioni delle foto degli articoli (420px di altezza su computer, 230px su telefono). Non si toglie e non si cambia.
- «COSA SUCCEDE OGGI» — ESATTAMENTE 5 VOCI: solo fatti di oggi, verificati. La compila la parte 2; la parte 3 completa le voci mancanti.
- NIENTE SEZIONI DEL GIORNO PRIMA: un approfondimento o editoriale aggiunto a mano (`#editoriale`) vale solo per il suo giorno. Ogni mattina la parte 3 toglie dall'index le sezioni di notizie rimaste dall'edizione precedente (stesso titolo o «Edizione» di ieri), con la loro voce nell'indice.
- FOTO LEGGIBILI DA GOOGLE (Mario, 06/12/2026): ogni mattina la parte 3 converte le foto con `strumenti/foto_dirette.py` (sezione 9). Così Google vede le immagini degli articoli (Google Immagini, Discover); se l'indirizzo diretto non carica, il browser usa da solo quello vecchio e il lettore vede sempre la foto.
- PETROLIO BASILICATA — FOTO FISSA, MAI TOCCARE (Mario, 06/12/2026): in cima alla pagina `petrolioBasilicata/petrolio.html`, subito sotto la section-head di `#petrolio-basilicata`, c'è una foto fissa: `OIL_INDUSTRIAL_SITE_-_NARA_-_542513.jpg` (U.S. National Archives, Documerica, Pubblico dominio — Wikimedia Commons), immagine illustrativa, con indirizzo diretto upload.wikimedia.org e riserva `onerror`, blocco `<style id="petrolio-foto">` e credito sotto. Stesse dimensioni delle foto degli articoli (420px computer, 230px telefono). NON va MAI tolta, cambiata o spostata da nessuno (parti 1, 2, 3 o aggiornamenti manuali della pagina).

## 68. ITALIA, EUROPA E MONDO — PRIMA NOTIZIA SEMPRE CON DUE VERSIONI OPPOSTE (Mario, 07/12/2026; Mondo aggiunto il 15/12/2026)
- La PRIMA notizia delle sezioni `#italia`, `#europa` e `#mondo` è SEMPRE raccontata con due punti di vista esattamente opposti, come «Dall'estero». Le altre 2 notizie di ogni sezione restano articoli normali. Le fa la parte 1.
- Struttura identica a `#estero`: sotto section-head e context-box, prima di `<div class="articles">`, un `<div class="duel">` con `<div class="duel-fact">` «Il fatto · Due versioni» (max 30 parole), poi `<div class="duel-grid">` con `<div class="duel-side left">` (VERSIONE A) e `<div class="duel-side right">` (VERSIONE B), ognuna con foto, `<span class="duel-tag">`, `<div class="duel-headline">` con la tesi (max 15 parole), `<p class="body">`, `<div class="body-extra">`, blocco .source con fonti e foto, «Continua a leggere»; in fondo un `<div class="duel-fact">` «In poche parole» (una frase, max 25 parole). Poi `<div class="articles">` con i 2 articoli normali (il primo `class="article lead"`). Il CSS non cambia: le classi duel esistono già. Il titolo `<h2 class="section-title">` è quello della notizia a due versioni.
- Italia: una notizia dove le parti si scontrano davvero (manovra, giustizia, sanità, lavoro, sicurezza, immigrazione, riforme). Di norma VERSIONE A = governo e maggioranza, VERSIONE B = opposizione; se serve, le due parti in causa (es. governo e sindacati, governo e magistratura).
- Europa: una notizia europea con due posizioni opposte (es. Commissione e un governo, due Paesi membri, favorevoli e contrari a una misura). Etichette duel-tag con i nomi delle parti.
- Mondo (Mario, 15/12/2026): una notizia fuori dall'Europa con due parti che si contrappongono davvero (es. due governi, governo e opposizione, le due parti di un conflitto o di un negoziato). Etichette duel-tag con i nomi delle parti. I 2 articoli normali sono su altri due Paesi o temi, con id `mondo-2` e `mondo-3`. Diversa da «Dall'estero», che fa la parte 2. Mondo non va sulla Mappa delle notizie.
- Per ogni versione: la posizione più netta di quella parte, con nomi, ruoli tra parentesi, frasi testuali e fonti di testate diverse. Stesso spazio alle due versioni, nessun giudizio della redazione.
- Tema diverso dal Primo piano, dal Confronto e tra Italia, Europa e Mondo. Al massimo 3 ricerche per ciascuna delle tre notizie; il tetto della parte 1 è salito da 40 a 46 ricerche (Mario, 07/12/2026) e a 49 con Mondo (15/12/2026).
- Se non ci sono notizie fresche (massimo 12 ore) per i 2 articoli normali, meglio meno articoli che una notizia vecchia.

## 69. LA BUONA NOTIZIA — SEZIONE FISSA DI CHIUSURA (Mario, 26/12/2026, regola permanente)
- Ogni edizione si chiude con UNA notizia buona o curiosa: sezione `<div class="section" id="buona-notizia">`, ultima sezione di notizie, subito prima di `<div class="section" id="dati-immigrazione">`. Nell'indice: `<a class="toc-link" href="#buona-notizia">La buona notizia</a>`, subito dopo la voce «Intelligenza Artificiale». Struttura identica a template.html: section-head con `<span class="section-tag tag-benessere">Buona notizia</span>` e h2.section-title, context-box «Da sapere per capire» (1-2 frasi, se serve), poi `<div class="articles">` con UN SOLO `<div class="article lead" id="buona-notizia-1">`: foto, `<h3>` (max 15 parole), `<p class="body">`, `<div class="body-extra">` con 2-3 paragrafi, blocco `.source` con fonti, foto ed «Edizione GG/MM/AAAA», pulsante «Continua a leggere». 100-150 parole. Nessun CSS nuovo: usa le classi esistenti. Non va sulla Mappa delle notizie (niente data-map-*).
- COSA: una scoperta scientifica, una cura o un intervento riuscito, un salvataggio, un record, una buona notizia sull'ambiente o sugli animali, un'iniziativa di solidarietà, una curiosità vera e verificata. Alternare: un giorno Italia, il giorno dopo estero.
- FRESCHEZZA: fatti delle ultime 48 ore (data verificata sulla fonte), mai già usati nelle edizioni precedenti (controllare `rassegne/`).
- FONTI: almeno 2 testate diverse quando possibile, almeno 1 tra agenzie e grandi testate del bacino (sezione 43: Ansa, Agi, Adnkronos, Reuters, Ap, Afp, Bbc, Il Post, Focus, Le Scienze, Nature, Science, Guardian…). Fatti e citazioni attribuiti a chi parla, mai al giornale: nessun nome di testata nel testo.
- MAI: gossip, notizie su vip senza un fatto vero, pubblicità mascherata o comunicati di aziende e prodotti, «cure miracolose» o studi non confermati presentati come certi, nomi o foto di minori, notizie con indagati o polemiche aperte sullo stesso fatto, animali in pericolo presentati come buona notizia.
- STILE: lo stesso del resto del giornale, professionale e semplice; tono leggero ma serio; niente esclamazioni, niente «miracolo», niente aggettivi della redazione («commovente», «straordinario»): le emozioni stanno solo nelle citazioni attribuite.
- FOTO: solo Wikimedia Commons con autore e licenza (sezione 9), inerente (il luogo, l'animale, l'oggetto o la persona della notizia); se non esiste, una foto illustrativa generica coerente («foto d'archivio illustrativa»), mai doppioni in pagina.
- CHI: la scrive la PARTE 2 (al massimo 3 ricerche, comprese nel tetto di 46; non va nel report). La PARTE 3 controlla ogni mattina che ci sia, che sia di oggi e diversa da ieri; se manca o è del giorno prima la rifà lei con le stesse regole.


## 70. NUOVO STILE QUOTIDIANO E TESTATA COMUNE (Mario, 26/12/2026, regola permanente)
Dal 26/12/2026 il giornale ha un nuovo aspetto da quotidiano (testata con social, menu delle sezioni, articoli in riquadri, «Il fatto» rosato, «In poche parole» dorato, approfondimenti in stile New York Times, colonna di destra sui grandi schermi). Copia di sicurezza della versione precedente: commit `ddb8038`.
- **Blocchi fissi della prima pagina** (index.html e template.html), da copiare IDENTICI ogni giorno, mai togliere né modificare: `<style id="stile-quotidiano">` prima di `</head>`; `<script id="stile-quotidiano-js">` prima di `</body>`; in cima alla `.masthead` la barra `<div class="mh-bar">` (social, pulsante «Avvisami ogni mattina» `#notifyBtn`, link Archivio edizioni · I fatti della settimana · Approfondimenti fissi); `<nav class="sez-nav">` subito prima di `.ticker-wrap`; `<section class="ap-box" id="approfondimenti-box">` come primo elemento di `.main-col`; il mappamondo `#geo3dMiniGlobe` dentro `.geo3d-index-head` (Terra di giorno: `/assets/globo/terra-giorno.jpg`). Non esiste più il blocco `.market-socials` sotto la barra dei prezzi: i social stanno in cima.
- **Si costruiscono da soli** all'apertura della pagina (script `stile-quotidiano-js`), quindi NESSUNA parte li scrive a mano: frecce e scorrimento delle card dei prezzi; numeri e ora di «Approfondimenti fissi» (dalla card «Conflitti nel mondo» e da `data-published`); «Termine del giorno» dentro il riquadro su telefono e tablet; colonna di destra sopra i 1100 px (sponsor, «Le notizie di oggi» con mini foto, «I fatti della settimana»); orari tolti da «Cosa succede oggi»; sfondo dorato degli «In poche parole» delle notizie a due versioni.
- **Ripristino automatico:** `python3 strumenti/stile_quotidiano.py index.html template.html` rimette i blocchi mancanti senza toccare le notizie (si può rilanciare quante volte si vuole). CSS e script stanno in `strumenti/stile_quotidiano.css` e `strumenti/stile_quotidiano.js`: si modificano solo lì, su richiesta di Mario, e poi si rilancia lo script.
- **«IN POCHE PAROLE» IN OGNI ARTICOLO — OBBLIGATORIO:** ogni `.article` di ogni sezione di notizie (Primo piano, Dall'estero, Italia, Cronaca dalle città, Europa, Mondo, Finanza, Benessere, Tecnologia, IA, Immigrazione Italia, La buona notizia) ha, subito prima del suo `<span class="source">`, il riquadro `<div class="ipp"><span class="ipp-label">In poche parole</span><p>UNA frase</p></div>`. Il Confronto ne ha uno come ultimo elemento dentro il suo `<div class="duel">`. Le notizie a due versioni tengono il loro `<div class="duel-fact">` «In poche parole». La frase: max 30 parole, solo fatti già scritti nell'articolo, attribuiti come nel testo, senza giudizi della redazione. Lo scrive chi scrive l'articolo (parte 1 o parte 2); la parte 3 controlla e aggiunge quelli mancanti.
- **Testata comune su tutte le pagine interne:** approfondimenti fissi, guerre/, settimana/ (anche le settimane archiviate), archivio.html e redazione.html hanno subito dopo `<body>` la stessa testata della prima pagina, tra `<!-- testata comune: inizio -->` e `<!-- testata comune: fine -->`, con `/assets/stile/testata-comune.css` e `/assets/stile/testata-comune.js` in `<head>`. Il titolo h1 della pagina resta sotto. La rimette `python3 strumenti/testata_comune.py --tutte`. Non riguarda: rassegne/, spazioPartner/, petrolioBasilicata/, 404.html.
- **Mai scorrimento laterale:** in tutte le pagine `html,body{overflow-x:clip}`; scorrono di lato solo, apposta, la barra delle card dei prezzi e il ticker.

- PULSANTE «← Torna a Il Contribuente» (Mario, 26/12/2026): sta nella testata comune di ogni pagina interna (class="ic-back", sotto il sottotitolo), lo mette strumenti/testata_comune.py. Lo stesso pulsante sta anche IN FONDO a ogni pagina interna e a petrolioBasilicata/petrolio.html (blocco <div id="ic-foot"> tra i commenti «piede comune: inizio/fine», subito prima di </body>; in Petrolio Basilicata solo il pulsante in fondo, senza testata): lo mette lo stesso script con --tutte, mai toglierlo. In archivio.html il titolo della pagina è «Archivio edizioni» (niente secondo logo «Il Contribuente» né «← Torna all'edizione di oggi») e redazione.html non ha più la vecchia testata scura: non rimetterli, sarebbero doppioni della testata comune. I vecchi link «Torna a Il Contribuente» nelle pagine vengono nascosti da assets/stile/testata-comune.js per non avere doppioni. Nella pagina immigrazioneEuropa/immigrazione.html la mappa (legenda + .map-layout) sta subito dopo il titolo, prima del riepilogo .im-brief: non spostarla in basso.
- MAPPA DELLE NOTIZIE A SCHERMO INTERO (Mario, 26/12/2026): ha sempre il pulsante rosso «← Torna al giornale» in alto a sinistra, la X a destra, il tasto Indietro del telefono la chiude e mentre è aperta lo zoom della pagina è bloccato (così non resta incastrata). Lo fa lo script del nuovo stile: non toccarlo. Cliccando una notizia nel globo la pagina deve arrivare a QUELLA notizia (aperta): chiudendo la mappa non si usa mai history.back(), che riportava in cima alla prima pagina (errore corretto il 26/12/2026, Mario: «non deve accadere mai più»).
- SPONSOR GRANDI A DESTRA (Mario, 26/12/2026): sugli schermi sopra i 1100 px le 4 card sponsor della colonna di destra sono grandi (logo 96-110 px, nome grande, pulsante «Scopri →»), una sotto l'altra; sopra i 1440 px la colonna di destra è larga 300 px. Su telefono e tablet nessun cambiamento. Lo fa il CSS del nuovo stile: non toccarlo.
- «CONDIVIDI» (Mario, 26/12/2026): sotto ogni articolo (anche Confronto e notizie a due versioni) e in fondo a ogni altra pagina del sito c'è la riga «Condividi» (WhatsApp, Facebook, Telegram, X, Email, Copia link e, sul telefono, il tasto Condividi del telefono). La crea da sola il file /assets/stile/condividi.js (con condividi.css), collegato in <head> con <script defer id="condividi-js">: nessuno deve scriverla a mano. I link della prima pagina portano la data (https://ilcontribuente.com/?ed=AAAA-MM-GG#id-articolo): dal giorno dopo aprono da soli la stessa edizione in rassegne/. Il collegamento lo rimettono strumenti/stile_quotidiano.py (index e template) e strumenti/testata_comune.py --tutte (pagine interne, Petrolio Basilicata ed edizioni in archivio). Non toccare né togliere.
- APPROFONDIMENTI LEGGIBILI (Mario, 26/12/2026: «che non capiti mai più»): mai muri di testo. Ogni aggiornamento va in un paragrafo breve a sé (una data, 1-3 frasi, fonti tra parentesi), mai aggiunto in coda a un paragrafo o a un riquadro già lungo; mai segni di markdown (```, **, ##) nelle pagine HTML; i riquadri affiancati non devono allungarsi a vuoto. Come rete di sicurezza strumenti/spezza_paragrafi.py (lanciato da testata_comune.py --tutte, cioè ogni mattina dalla parte 3) divide da solo i paragrafi oltre 1.200 caratteri e toglie le righe con ```, senza cambiare parole né fonti.
- TABELLE SUL TELEFONO (Mario, 26/12/2026: «non voglio che ricapiti più»): nelle pagine interne ogni tabella con intestazione, sotto i 700 px, diventa una pila di schede (una per riga, con il nome della colonna sopra ogni testo): nessuna colonna tagliata. Lo fanno assets/stile/testata-comune.js e .css, collegati a ogni pagina da testata_comune.py: non toccarli. Le nuove tabelle vanno scritte con <thead> e <th>, così funzionano da sole.
- «IN POCHE PAROLE» DE I FATTI DELLA SETTIMANA (Mario, 26/12/2026): il paragrafo <p class="in-short"><strong>In poche parole</strong>…</p> di ogni blocco ha lo stesso sfondo dorato con barra a sinistra della prima pagina, per non sembrare testo unico. Lo dà assets/stile/testata-comune.css a tutte le settimane, nuove comprese: la parte 3, il lunedì, deve solo continuare a usare la classe in-short (non cambiarla, non togliere lo <strong>).
- TESTO DEGLI ARTICOLI TUTTO DELLA STESSA GRANDEZZA (Mario, 28/12/2026: «non deve accadere mai più»): in ogni articolo il primo paragrafo (p.body) e il testo che si apre con «Continua a leggere» (.body-extra) hanno la stessa grandezza e la stessa distanza tra i paragrafi, su telefono, tablet e computer. Lo garantisce il blocco <style id="testo-uniforme"> in <head> di index.html e template.html, subito prima di <style id="spazio-partner">: non va mai tolto né modificato, si copia IDENTICO ogni giorno. Mai ridurre a mano la grandezza del testo espanso.
- SPONSOR SU TELEFONO E TABLET (Mario, 28/12/2026): sotto i 1100 px Ilaria Collins non compare nel primo riquadro sponsor (card con classe sp-solo-grande) ma come PRIMA card del secondo riquadro, quello dopo il Confronto (card con classe sp-solo-piccolo, seguita dagli spazi liberi); sugli schermi grandi resta nella colonna di destra. Il secondo riquadro è largo quanto il primo, gli spazi vuoti sono alti come la card di Ilaria Collins e su tablet e laptop gli sponsor stanno tre per riga. Lo fa il blocco <style id="sponsor-mobile"> (index.html e template.html, subito prima di <style id="spazio-partner">): mai toglierlo, si copia IDENTICO. Il prossimo sponsor (Videomento, in attesa di logo, testo e link) andrà al secondo posto del secondo riquadro.
- CONTROLLO AUTOMATICO DEI BLOCCHI FISSI (Mario, 28/12/2026): strumenti/controlla_pagina.py, lanciato da tutte e 3 le parti prima di pubblicare, dà «ROTTA» se in index.html mancano <style id="testo-uniforme"> o <style id="sponsor-mobile"> o se sono diversi da template.html. Correzione: ricopiarli identici da template.html.
- TITOLO DI SEZIONE MAI UGUALE A QUELLO DELL'ARTICOLO (Mario, 30/12/2026, «che non capiti mai più»): l'<h2 class="section-title"> di ogni sezione deve riassumere la sezione con parole DIVERSE dall'<h3> dei suoi articoli (es. h2 «Coltelli e machete in città: da Milano a Firenze, un poliziotto ferito e quattro fermati», h3 «Minaccia i passanti col coltello vicino al Duomo, poi manda in ospedale un poliziotto»). Ogni titolo deve essere una frase italiana completa e chiara, che si capisce al primo colpo senza leggere l'articolo: niente frasi telegrafiche (NO «arrestato un 30enne, agente da operare»); tra forte e chiaro vince chiaro. strumenti/controlla_pagina.py dà «ROTTA» se h2 e h3 sono uguali: riscrivere l'h2 (e la sua voce nel ticker) prima di pubblicare.

## 71. PARTE 4 — CHIAREZZA E TITOLI DIRETTI (Mario, 02/01/2027, regola permanente)
- Ogni mattina alle 5:00, dopo la parte 3, l'attività programmata «Il Contribuente — Parte 4 (chiarezza)» rilegge TUTTO il quotidiano e lo rende chiaro, pulito e comprensibile. Se la parte 3 non ha finito, aspetta fino alle 5:30 (non oltre), poi parte comunque e lo segnala.
- Perché (Mario): «il lettore deve capire subito cosa sta succedendo». Le parti 1 e 2 scrivono testi fitti, tradotti, pieni di cifre, esperti e parole tecniche, e titoli che partono da una citazione o da un numero invece che dal fatto.
- TITOLI DIRETTI IN TUTTO IL QUOTIDIANO: ogni titolo (h2 delle sezioni, h3, .duel-headline, ticker, La buona notizia) dice subito CHI fa COSA, poi il dettaglio più grave. Esempio approvato: «Trump bombarda l'Iran: colpite 11 città, Teheran risponde con i missili». Da evitare: «"La lunga attesa è finita": Trump riapre…». Un dato non confermato nel titolo va attribuito («per gli Usa colpito il bunker…»).
- TESTI: frasi corte, prima il fatto e il numero chiave, termini tecnici spiegati (gnl = gas liquefatto trasportato via nave), via nomi di esperti, centri studi e cifre che non aiutano a capire. Solo fatti già scritti nell'articolo; citazioni identiche e attribuite a chi parla, mai a un giornale.
- FONTI: un link che parla d'altro si toglie. Una frase si toglie solo se non c'è nemmeno nella versione più recente della fonte (il 02/01/2027 sono state tolte per errore tre frasi vere perché era stata letta una copia vecchia dell'articolo Ansa).
- Cambia solo il testo: struttura, classi, foto, CSS e script restano identici. Controlli: controlla_titoli.py («OK»), controlla_pagina.py («OK»), lunghezze di regole_comuni.md, Playwright senza scroll orizzontale a 1280 e 390 px.
- Metodo completo: `strumenti/parte4_chiarezza.md`.
