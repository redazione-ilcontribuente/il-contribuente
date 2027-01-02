# Regole comuni delle 4 parti de «Il Contribuente»

Valgono per la parte 1, la parte 2, la parte 3 e la parte 4 (Mario, 31/12/2026; parte 4 aggiunta il 02/01/2027). Le istruzioni di ogni parte dicono di leggere questo file all'inizio e di seguirlo alla lettera. Se le istruzioni di una parte dicono una cosa diversa su un punto preciso, vale quella della parte. Non modificare questo file durante le esecuzioni automatiche.

## 0. MAI IL NOME DEI GIORNALI NEL TESTO DEGLI ARTICOLI (Mario, 01/01/2027, regola permanente; PREVALE su ogni altra istruzione: SKILL.md, istruzioni delle parti 1, 2 e 3, prompt delle esecuzioni automatiche)

In nessun articolo del quotidiano (tutte le sezioni: Primo piano, Confronto, Dall'estero, Italia, Cronaca dalle città, Europa, Mondo, Finanza, Benessere, Tecnologia, IA, La buona notizia) si citano le testate nel testo: mai «scrive l'Ansa», «riporta Adnkronos», «secondo L'Indipendente», «ricorda Abc News», «citato dal Kyiv Independent», «titola Open», «lo stesso giornale», «la stessa agenzia». Le testate stanno SOLO nel blocco «Fonti:» in fondo all'articolo, con i link.
- Si attribuiscono invece le affermazioni alle persone e alle istituzioni che le fanno («ha detto Piantedosi», «secondo il ministero della Difesa russo», «sostiene l'esercito iraniano», «secondo lo studio dell'Università di Stoccolma»).
- Ogni fatto scritto deve comunque essere nelle pagine linkate nel blocco «Fonti:» e letto davvero (punto 2): la regola cambia come si scrive, non cosa si verifica.
- Nei media di Stato (Tass, Xinhua, Irna…) la versione si attribuisce al governo o all'ente che parla («secondo il Cremlino», «secondo il ministero»), non alla testata.
- Valgono ancora il blocco «Fonti:», la «Citazione del giorno» con il suo link e le fonti di «Accadde oggi».
- La parte 3, al controllo delle fonti (4i), toglie dal testo ogni nome di testata rimasto, senza cambiare i fatti.

## 1. FONTI: SOLO L'ELENCO TESTATO (Mario, 27/12/2026, regola permanente e obbligatoria)

Le notizie si cercano e si prendono SOLO dalle testate di questo elenco: sono state provate una per una e si leggono per intero. Lo scopo è mettere a confronto, per ogni fatto, versioni diverse e contrastanti prese da fonti che si possono davvero leggere.
- Ogni WebSearch per una notizia si fa con allowed_domains su UN SOLO sito dell'elenco (con più siti insieme il filtro fallisce). Prima le agenzie e le testate neutre, poi le versioni opposte del gruppo giusto.
- Fuori elenco sono ammesse solo fonti ufficiali (governi, ministeri, parlamenti, tribunali, Onu e agenzie Onu, Ue, Nato, banche centrali, Istat, Mimit, comunicati ufficiali delle aziende sui propri conti), al massimo una per articolo, indicata come tale; per le foto Wikimedia Commons, per i video YouTube. Mai aggregatori, blog, siti copiati o testate non in elenco.
- Se un fatto non è riportato da almeno 2 testate dell'elenco, non si usa: si sceglie un'altra notizia.
- I gruppi servono SOLO a cercare le versioni opposte: nei testi non si scrivono mai etichette politiche delle testate. «(Stato)» = media di un governo: la sua versione si attribuisce al governo che rappresenta (vedi punto 0), mai alla testata nel testo.
- Ansa non va usata in ogni articolo.

ELENCO (dominio da usare in allowed_domains tra parentesi):
1. Agenzie e testate neutre: Ansa (ansa.it), Agi (agi.it), Adnkronos (adnkronos.com), Dire (dire.it), LaPresse (lapresse.it), Italpress (italpress.com), Agenzia Nova (agenzianova.com), AgenSir (agensir.it), Euronews (euronews.com), Rsi (rsi.ch), Swissinfo con lanci Efe/Afp/Keystone-Ats (swissinfo.ch), Abc News con lanci Ap (abcnews.com), Anadolu – Stato, Turchia (aa.com.tr), Sky Tg24 (tg24.sky.it), Tgcom24 (tgcom24.mediaset.it), Open (open.online), Fanpage (fanpage.it), Quotidiano Nazionale (quotidiano.net).
2. Politica italiana — vicine al governo: Il Giornale (ilgiornale.it), Libero (liberoquotidiano.it), Il Tempo (iltempo.it), Secolo d'Italia (secoloditalia.it), Panorama (panorama.it), Affaritaliani (affaritaliani.it), Il Sussidiario (ilsussidiario.net), Nicola Porro (nicolaporro.it). Critiche verso il governo: Il Fatto Quotidiano (ilfattoquotidiano.it), Domani (editorialedomani.it), Globalist (globalist.it), Collettiva – Cgil (collettiva.it). Indipendenti e verifica dei fatti: Il Post (ilpost.it), Linkiesta (linkiesta.it), Valigia Blu (valigiablu.it), L'Indipendente (lindipendente.online), Pagella Politica (pagellapolitica.it), Facta (facta.news), IrpiMedia (irpimedia.eu).
3. Cronaca dalle città: Il Giorno (ilgiorno.it), il Resto del Carlino (ilrestodelcarlino.it), La Nazione (lanazione.it), Il Tirreno (iltirreno.it), L'Unione Sarda (unionesarda.it), più Fanpage, Ansa e Tgcom24. Le testate «Today» (MilanoToday, RomaToday, NapoliToday, TorinoToday…) NON si aprono più: non usarle.
4. Economia e finanza: Il Sole 24 Ore – Radiocor (ilsole24ore.com), Milano Finanza (milanofinanza.it), Teleborsa (teleborsa.it), FirstOnline (firstonline.info), SoldiOnline (soldionline.it), Investing.com Italia (it.investing.com), Money.it (money.it), CoinDesk (coindesk.com), CoinGecko (coingecko.com), lavoce.info (lavoce.info), Borse.it (borse.it), Websim (websim.it), QuiFinanza (quifinanza.it), Wall Street Italia (wallstreetitalia.com), Investire.biz (investire.biz).
5. Tecnologia: TechCrunch (techcrunch.com), Engadget (engadget.com), BleepingComputer (bleepingcomputer.com), HDblog (hdblog.it), Red Hot Cyber (redhotcyber.com).
6. Intelligenza artificiale: MIT Technology Review (technologyreview.com), The Decoder (the-decoder.com), VentureBeat (venturebeat.com), AI4Business (ai4business.it), più gli annunci ufficiali delle aziende.
7. Benessere, salute e scienza: ScienceDaily (sciencedaily.com), Focus (focus.it), Fondazione Veronesi (fondazioneveronesi.it), Quotidiano Sanità (quotidianosanita.it), EurekAlert (eurekalert.org), Galileo (galileonet.it), Il Fatto Alimentare (ilfattoalimentare.it), OK Salute (ok-salute.it). Per scienza e salute la seconda fonte può essere lo studio originale citato dalla testata (rivista scientifica come Nature, Science, Jama, The Lancet, Nejm, Bmj, Pnas, Plos, Cell, oppure l'università o l'ente di ricerca che l'ha pubblicato), con il link diretto allo studio o al comunicato.
8. Ucraina e Russia — versione ucraina: Kyiv Independent (kyivindependent.com), Ukrinform (ukrinform.net); versione russa (Stato): Tass (tass.com), Ria Novosti (ria.ru); russi indipendenti: Meduza (meduza.io), The Moscow Times (themoscowtimes.com).
9. Palestina: Wafa (english.wafa.ps), Al Jazeera (aljazeera.com), Middle East Eye (middleeasteye.net), +972 Magazine (972mag.com), Amnesty International (amnesty.org), più Ocha e Unrwa (fonti ufficiali Onu).
10. Stati Uniti — conservatori: Washington Times (washingtontimes.com); progressisti: The Intercept (theintercept.com), Mother Jones (motherjones.com); generalisti: Abc News (abcnews.com).
11. Medio Oriente e Golfo — versione saudita: Al Arabiya (english.alarabiya.net), Arab News (arabnews.com); versione qatariota: Al Jazeera; versione iraniana (Stato): Irna (en.irna.ir), Tehran Times (tehrantimes.com).
12. Cina — versione cinese (Stato): Xinhua (english.news.cn), Global Times (globaltimes.cn); Hong Kong: South China Morning Post (scmp.com).
13. Geopolitica e analisi: Ispi (ispionline.it), Affarinternazionali (affarinternazionali.it), Formiche (formiche.net).
RISERVA (si leggono solo in parte, usare solo se il testo che serve si vede): Il Manifesto, La Verità, Internazionale (Reuters), Avvenire.
NON USARE (la ricerca non le trova o il sito blocca la lettura): Corriere della Sera, Repubblica, La Stampa, Il Messaggero, Il Mattino, Il Gazzettino, HuffPost Italia, Il Secolo XIX, Wired, Rai News (come testata scritta), Limes, Askanews, Il Giornale d'Italia, La Sicilia, tutte le «Today», Reuters, Ap, Bbc, Guardian, Independent, Sky News, Deutsche Welle, France 24, Efe, Cnn, Npr, Nbc News, The Hill, Politico, Vox, Us News, Cnbc, The Verge, Ars Technica, New Scientist, Medical Xpress, Le Scienze, Press Tv, Tasnim, Mehr, Times of Israel, Jerusalem Post, Ynet.

## 2. APERTURA DELLE PAGINE E ATTRIBUZIONI (Mario, 09/12, 13/12 e 31/12/2026)

- Per leggere un articolo fai PRIMA una WebSearch con allowed_domains sul sito della testata (un solo sito) e il titolo o il tema, poi apri con WebFetch l'URL esatto uscito dai risultati. Mai un URL scritto a mano, mai curl, wget o script Python per leggere pagine web. Se una pagina non si apre, apri un altro articolo della stessa testata sullo stesso fatto uscito dalla ricerca.
- Un fatto si scrive (e la pagina va nel blocco «Fonti:») SOLO se hai letto quella pagina e il fatto c'è davvero. Nel testo il nome della testata non compare mai (punto 0). Se l'hai visto solo nel riassunto di un risultato di ricerca, NON scriverlo. Mai attribuire a una testata un fatto preso da un'altra, mai cifre (manifestanti, vittime, voti) senza una fonte precisa.
- I link nel blocco .source sono quelli degli articoli usati, mai la homepage del giornale.

## 3. ISRAELE (Mario, 27/12/2026, regola permanente)

Mai notizie su Israele in sé (politica interna, governo, proteste, partiti, leader israeliani) in nessuna sezione: né in Primo piano, né nel Confronto, né in Mondo, né nella «Citazione del giorno», né nel ticker, né nei video. Israele compare solo dentro notizie sulla Palestina, sull'occupazione che subisce e sul genocidio a Gaza; la versione dell'esercito o del governo israeliano si cita solo lì, quando serve al confronto, attribuita.

## 4. LUNGHEZZE FISSE (Mario, 05/12 e 31/12/2026)

- Titoli (<h2 class="section-title">, <h3>, .duel-headline) e voci del ticker: massimo 15 parole, una sola frase con un solo fatto (vedi punto 7).
- «Il fatto» (.duel-fact iniziale delle card a più versioni): 1-2 frasi, massimo 30 parole, solo chi, cosa, dove.
- «Da sapere per capire» (.context-box): massimo 40 parole, solo ciò che serve davvero (una definizione o un precedente), niente che sia già nell'articolo.
- «In poche parole» delle card a più versioni (.duel-fact finale): una frase, massimo 25 parole.
- «In poche parole» degli articoli: <div class="ipp"><span class="ipp-label">In poche parole</span><p>UNA frase</p></div> subito prima di <span class="source">, massimo 30 parole, solo fatti già scritti nell'articolo, attribuiti come nel testo.
- Articoli: 150-200 parole; Primo piano 250-320; La buona notizia 100-150.
- Si accorcia solo il testo: grafica e CSS non si toccano.

## 5. IMMAGINI (regola imperativa)

- SOLO immagini libere da Wikimedia Commons (pubblico dominio, CC0, CC BY, CC BY-SA; preferisci pubblico dominio e CC0). MAI og:image dei giornali, foto di agenzie o social, licenze NC/ND o non indicate, immagini IA.
- Ogni foto è inerente alla notizia: il protagonista citato nel titolo, il luogo preciso o l'oggetto del fatto (mai militari o armi per una notizia di politica, mai panorami generici se c'è un soggetto preciso).
- Usa SOLO un nome file comparso come pagina «File:…» nei risultati di una WebSearch con allowed_domains ["commons.wikimedia.org"], copiato lettera per lettera, oppure una foto già pubblicata nelle edizioni in rassegne/. Mai nomi inventati. Preferisci fonti con licenza certa (governo Usa = pubblico dominio, NASA, NIH, Kremlin.ru CC BY 4.0, ufficio del presidente ucraino CC BY 4.0). Se autore e licenza non sono verificabili, non usare la foto.
- src="https://commons.wikimedia.org/wiki/Special:FilePath/<nome codificato>?width=1280" con referrerpolicy="no-referrer". Nel blocco .source, prima di «Edizione GG/MM/AAAA»: Foto: <a href="https://commons.wikimedia.org/wiki/File:<nome>" rel="noopener noreferrer" target="_blank">Autore, Licenza — Wikimedia Commons</a> · (pubblico dominio: «Pubblico dominio — Wikimedia Commons»).
- Una immagine per card, nessun duplicato nella pagina, niente SVG, loghi, mappe, stemmi, bandiere. Non toccare <style id="immagini-grandi">.
- Foto vietata per sempre: A_NASA_computer_server_farm_-a.jpg.

## 6. COME SI SCRIVE UN ARTICOLO (Mario, 29/12/2026, regola permanente)

Lo scopo è che il lettore, finito l'articolo, sappia esattamente cosa è successo, quanto pesa, chi ne paga il prezzo e dove le parole dei protagonisti non corrispondono ai fatti. Tono duro e preciso, che viene dai fatti e non dagli aggettivi.

A. Prima di scrivere rispondi (solo per te) a 6 domande; se la risposta c'è nelle fonti deve finire nell'articolo, se manca e serve scrivi che non si sa: 1) cosa è successo esattamente (chi, dove, quando); 2) quanto (il numero chiave); 3) chi decide e chi paga; 4) cosa dicono le parti (frasi testuali più nette, attribuite); 5) dove non tornano i conti (promesse contro fatti, numeri ufficiali contro altri numeri); 6) perché conta per chi legge.

B. Struttura degli articoli normali:
- <p class="body"> (sempre visibile, 2-3 frasi): il fatto con il numero chiave nella prima frase. Mai iniziare con «Secondo…» o con il contesto.
- Primo paragrafo di .body-extra, LE CIFRE: numeri, date, precedenti. Per ogni decisione di spesa o di entrate pubbliche (governo, Parlamento, Regioni, Ue, enti pubblici) c'è SEMPRE una frase che comincia con «Quanto costa:» con la cifra e la fonte, oppure «Quanto costa: non è noto, perché…». Non per aziende, Borsa, scienza o tecnologia. Niente ricerche in più per trovare la cifra.
- Secondo paragrafo, LE VERSIONI: le parti a confronto, ognuna attribuita a chi parla (persona, governo, ente), mai alla testata (punto 0).
- Terzo paragrafo (se serve), LA CONTRADDIZIONE: due fatti verificati messi uno accanto all'altro, senza commento.
- Le card a più versioni (Confronto, Dall'estero, Italia, Europa, Mondo) hanno la loro struttura: per loro il punto B non vale.

C. Parole giuste: «uccisi» e non «morti» o «vittime» quando c'è chi ha ucciso; «bombardamento», «raid», «attacco» e non «operazione» o «intervento»; «strage» o «massacro» per decine di civili uccisi; «occupazione» per i territori palestinesi occupati; «carcere» e non «misura restrittiva»; «tagli» e non «razionalizzazione». Gli eufemismi dei governi solo tra virgolette e attribuiti. Numeri esatti. Verbi concreti (bombarda, taglia, blocca, nega, smentisce, ammette). Le parole dure si usano dove c'entrano (guerre, violenze, decisioni politiche), non in Benessere, Tecnologia, IA o La buona notizia se il fatto non lo richiede.

D. Vietato: fatti, cifre o citazioni che non sono nelle fonti; giudizi della redazione («vergognoso», «ipocrita», «scandaloso», «criminale», insulti, ironia); accuse presentate come fatti (un'accusa resta di chi la fa); nomi di vittime minorenni; colpevolezza di chi non è stato condannato. Nei testi mai la parola «soldi»: usa fondi, risorse, bilancio, spesa. Kiev e non Kyiv.

## 7. TITOLI CHE COLPISCONO (Mario, 29/12 e 31/12/2026, regola permanente)

Il titolo deve fermare il lettore e mostrare responsabilità o contraddizioni, usando solo fatti veri già scritti nell'articolo. Vale per <h2 class="section-title">, <h3>, .duel-headline e voci del ticker.
- Massimo 15 parole; il colpo nelle prime 5 parole; ammessi i due punti; niente punti esclamativi; domande solo se l'articolo ha la risposta.
- Usa almeno una delle 7 tecniche: 1) il numero che pesa in testa («75mila palestinesi uccisi a Gaza: il conto che non si ferma»); 2) il contrasto tra parole e fatti («Lavrov parla di "pace eterna", le bombe russe colpiscono un rifugio»); 3) la frase più dura del protagonista tra virgolette («Trump dopo le bombe su Cuba: "Non abbiamo finito"»); 4) un verbo d'azione (bombarda, caccia, gela, taglia, blocca, smentisce, sfida, cede, crolla, vola); 5) chi paga; 6) il segreto o la cosa non detta; 7) la svolta inattesa.
- Mai cifre gonfiate o conseguenze inventate; «crolla» solo per cali forti, «vola» solo per rialzi netti. Accuse e giudizi pesanti su persone vere solo tra virgolette e attribuiti. Vietati «shock», «choc», «vergogna», «incredibile», «pazzesco», «clamoroso».
- .duel-headline: ogni parte ha il suo titolo forte con la sua tesi più dura, mai «La tesi:», senza che la redazione scelga tra le parti.
- Il <h2 class="section-title"> di una sezione non è mai uguale o quasi uguale all'<h3> di un suo articolo.
- CONTROLLO OBBLIGATORIO PRIMA DEL PUSH: python3 strumenti/controlla_titoli.py index.html. Ogni riga DEBOLE delle tue sezioni va riscritta finché lo script non ne mostra più. Non modificare lo script.

## 8. NUOVO STILE — NON TOCCARE MAI (Mario, 26/12/2026)

<style id="stile-quotidiano"> in <head>, <script id="stile-quotidiano-js"> prima di </body>, la barra <div class="mh-bar"> in cima alla .masthead, <nav class="sez-nav"> sotto la testata, <section class="ap-box" id="approfondimenti-box"> in cima a .main-col, il mappamondo dentro la card «Mappa delle notizie» e window.__GEO3D_DAY. Copiali identici. Se un blocco manca, rimettilo con python3 strumenti/stile_quotidiano.py index.html (non modificare lo script). L'indice <div class="toc-links"> è nascosto ma va aggiornato come sempre. Mai toccare: Petrolio Basilicata, la dashboard Sicurezza Pubblica e la sua foto fissa, la dashboard Dati immigrazione (la aggiorna Mario la domenica), il footer legale, i tre box Spazio partner (10 card .partner-card: 4 sponsor e 3+3 spazi vuoti), Analytics. Ultime news è eliminata per sempre.

## 9. CHIAREZZA E TITOLI DIRETTI — PARTE 4 (Mario, 02/01/2027, regola permanente)

Il lettore deve capire subito cosa sta succedendo. Vale per tutte le parti mentre scrivono, e alle 5:00 la parte 4 rilegge tutto il quotidiano (metodo completo in strumenti/parte4_chiarezza.md):
- Ogni titolo, in tutto il quotidiano (h2, h3, .duel-headline, ticker, La buona notizia), dice subito CHI fa COSA, poi il dettaglio più grave. Esempio: «Trump bombarda l'Iran: colpite 11 città, Teheran risponde con i missili». Non partire da una citazione o da un numero che da soli non fanno capire il fatto. Tra forte e chiaro vince chiaro.
- Testi: frasi corte, prima il fatto e il numero chiave, termini tecnici spiegati con parole comuni, niente nomi di esperti, centri studi o cifre che non aiutano a capire.
