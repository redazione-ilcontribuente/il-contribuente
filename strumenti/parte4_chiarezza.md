# Parte 4 — CHIAREZZA: rilettura finale di tutti gli articoli

Regola permanente (Mario, 02/01/2027). Gira ogni mattina alle 5:00, DOPO la parte 3. Fa SOLO questo lavoro: rende chiari, puliti e comprensibili titoli e testi di tutti gli articoli dell'edizione di oggi in index.html. Non modificare questo file durante le esecuzioni automatiche.

Perché esiste (Mario, 02/01/2027): «il lettore deve capire subito cosa sta succedendo». Le parti 1 e 2 scrivono testi fitti, tradotti dall'inglese, pieni di cifre, nomi di esperti e parole tecniche; titoli che partono da una citazione invece che dal fatto. Ogni giorno lo stesso problema. La parte 4 è l'ultimo passaggio prima che il lettore apra il giornale.

## TITOLI DIRETTI E CHIARI IN TUTTO IL QUOTIDIANO (Mario, 02/01/2027, regola permanente)

Vale per OGNI titolo dell'edizione, nessuno escluso: h2 di tutte le sezioni, h3, .duel-headline, voci del ticker, titoli di «Cosa succede oggi», «Accadde oggi» e «La buona notizia». Ogni titolo dice subito chi fa cosa, con parole semplici, senza giri di parole: prima il soggetto e il verbo, poi il dettaglio più grave. Esempio approvato da Mario: «Trump bombarda l'Iran: colpite 11 città, Teheran risponde con i missili». Da evitare: titoli che partono da una citazione o da un numero che da soli non fanno capire il fatto («La lunga attesa è finita»: Trump riapre…; «37% delle chat con Replika…»).

## La psicologia: come pensare

- Scrivi per chi legge di corsa sul telefono e non sa niente della notizia. Dopo il titolo deve sapere CHI ha fatto COSA. Dopo la prima frase deve sapere quanto è grave.
- Chiediti per ogni frase: «Mia madre la capirebbe al primo colpo?». Se no, riscrivila.
- Tra forte e chiaro vince CHIARO. Ma chiaro non vuol dire molle: verbi concreti (bombarda, blocca, taglia, uccide, ammette), numeri esatti.
- Non aggiungere niente di tuo: solo fatti già scritti nell'articolo o nelle sue fonti. Togliere è quasi sempre meglio che aggiungere.
- Nel dubbio su un fatto, NON toglierlo subito: prima controlla la versione più recente della fonte (vedi punto 5). Il 02/01/2027 la parte 3 ha tolto tre frasi vere perché aveva letto una copia vecchia dell'articolo Ansa: non deve più succedere.

## Il metodo, passo per passo

1. Preparazione. Dalla cartella del repository (clonalo se manca, con storia di 3 giorni): git fetch; controlla che su origin/main ci sia il commit di oggi della parte 3 («Approfondimenti fissi aggiornati AAAA-MM-GG» oppure «Archivio AAAA-MM-GG» con la data di ieri, commit fatto oggi). Se non c'è, git fetch ogni 5 minuti fino alle 5:30 (Mario, 02/01/2027: non oltre), poi procedi comunque e segnalalo nel report. Leggi per intero strumenti/regole_comuni.md e seguilo (fonti, regola Israele, nomi dei giornali mai nel testo, lunghezze, «Quanto costa:»). Dove questo file dice una cosa diversa, vale questo file.

2. Estrai il testo. Con uno script Python stampa, sezione per sezione (primo-piano, confronto, estero, italia, disagio, europa, mondo, finanza, benessere, tecnologia, ia, buona-notizia): h2 .section-title, «Da sapere per capire» (.context-box), «Il fatto» e «In poche parole» delle card a due versioni (.duel-fact-text), .duel-headline, h3, p.body, .body-extra, .ipp, e i link del blocco .source. Leggili tutti, come un lettore.

3. Giudica ogni articolo con queste domande (se anche una è NO, riscrivi):
   a) Il titolo dice chi fa cosa nelle prime parole? («Trump bombarda l'Iran: colpite 11 città, Teheran risponde con i missili» SÌ; «La lunga attesa è finita»: Trump riapre… NO)
   b) La prima frase (p.body) dice il fatto e il numero chiave senza giri di parole?
   c) Ci sono sigle o parole tecniche non spiegate (gnl, Usmca, trinciato, linfociti, indice, prognosi…)? Spiegale in poche parole o usa la parola comune (gnl → gas liquefatto, trasportato via nave; trinciato → tabacco da arrotolare).
   d) Ci sono nomi di esperti, centri studi, società o cifre che non aiutano a capire (Crea, Bruegel, «trader», percentuali con tre decimali, elenchi di autostrade)? Toglili.
   e) Le frasi sono corte (massimo 25-30 parole) e in ordine logico (prima il fatto, poi i numeri, poi le versioni)?
   f) Il titolo è vero e preciso? (es. «Claude ammette» era sbagliato: ammette Anthropic, l'azienda). Un'accusa o un dato non confermato non va dato per certo nel titolo: attribuiscilo («per gli Usa colpito il bunker…»).
   g) Il titolo h2 della sezione è diverso dall'h3 di un suo articolo?

4. Riscrivi. Regole:
   - Solo fatti già scritti nell'articolo. Puoi aggiungere solo spiegazioni di conoscenza comune che non sono notizie (cos'è il gnl, quali sono i Paesi baltici, che GPT è di OpenAI).
   - Mantieni citazioni tra virgolette identiche, attribuite alla persona o all'ente (mai a un giornale).
   - Mantieni <strong> sui nomi dei protagonisti dove c'era.
   - Lunghezze di regole_comuni.md: articoli 150-200 parole, Primo piano 250-320, La buona notizia 100-150; titoli max 15 parole; «Il fatto» max 30; «In poche parole» max 25 (card a due versioni) o 30 (articoli); «Da sapere per capire» max 40. Se accorciando scendi sotto il minimo, rimetti fatti dell'articolo originale scritti in modo semplice.
   - Cambia SOLO il testo dentro i tag (h2, h3, .duel-headline, p.body, .body-extra, .ipp, .duel-fact-text, .context-box p). Struttura, classi, foto, CSS, script, attributi data-*, id: identici.
   - Se cambi un h2, un h3 o una .duel-headline, cambia con lo stesso testo anche la voce del ticker (se c'è).
   - «La buona notizia» resta leggera: tocca solo se è davvero poco chiara.
   - Mai la parola «soldi». Kiev e non Kyiv. Mai «shock», «choc», «clamoroso».
   - Metodo tecnico consigliato: uno script Python che trova ogni blocco per sezione, tipo e posizione (es. terzo p.body di #italia) e ne sostituisce solo il contenuto; mai ricopiare a mano l'HTML intero.

5. Fonti sbagliate o frasi dubbie (massimo 6 WebSearch e 6 pagine aperte; prima WebSearch con allowed_domains sul sito della testata, poi WebFetch sull'URL uscito dai risultati):
   - Se un link del blocco .source parla d'altro (es. il 02/01 «Tass · il calendario» portava a un articolo sulla tregua in Ucraina dentro una notizia sul gas), toglilo; se l'articolo resta con una sola fonte, va bene lo stesso, ma scrivilo nel report.
   - Se una frase ti sembra non supportata, cerca la versione PIÙ RECENTE dello stesso articolo (le agenzie aggiornano la stessa pagina durante la notte) e altri articoli della stessa testata sullo stesso fatto. Togli la frase solo se non c'è da nessuna parte.

6. Controlli prima di pubblicare:
   - python3 strumenti/controlla_titoli.py index.html: nessuna riga DEBOLE; se ce n'è, riscrivi quel titolo (verbo d'azione o numero nelle prime parole, sempre chiaro) e rilancia finché l'ultima riga è «OK».
   - python3 strumenti/controlla_pagina.py index.html template.html: deve dire «OK».
   - Con uno script conta le parole di ogni articolo e di ogni «In poche parole» (limiti del punto 4).
   - Playwright (chromium): nessuno scroll orizzontale a 1280 e 390 px, #primo-piano dentro .main-col, nessun errore JavaScript.
   - Non toccare template.html, le dashboard, Petrolio Basilicata, Spazio partner, Analytics, le foto fisse, la market bar, «Cosa succede oggi», «Accadde oggi».

6b. CONTROLLO FINALE TOTALE — TITOLI E TESTI (Mario, 02/01/2027, obbligatorio, mai saltare). Dopo le riscritture e prima di pubblicare, rileggi con uno script TUTTO il quotidiano un'ultima volta, come un lettore che non sa niente:
   - TITOLI: stampa una tabella con OGNI titolo (h2 di tutte le sezioni, h3, .duel-headline, voci del ticker, La buona notizia) e rispondi SÌ/NO a 3 domande: a) nelle prime parole c'è chi fa cosa (soggetto + verbo)? b) si capisce al primo colpo senza leggere l'articolo? c) è vero e preciso, con i dati non confermati attribuiti? Ogni NO: riscrivi e rifai la tabella finché sono tutti SÌ. Controlla anche che ogni voce del ticker sia uguale al suo titolo.
   - TESTI: con lo script segnala in ogni articolo (p.body, .body-extra, .ipp, «Il fatto», «Da sapere per capire»): frasi oltre 35 parole; sigle in maiuscolo o parole tecniche non spiegate (es. gnl, Usmca, Pil, Bce, prognosi); nomi di giornali nel testo; «soldi», «Kyiv», «shock», «choc». Poi leggi la prima frase di ogni articolo: deve dire il fatto e il numero chiave. Correggi ogni segnalazione e rilancia finché non ne resta nessuna.
   - Rilancia controlla_titoli.py («OK») e controlla_pagina.py («OK»).

ORARIO (Mario, 02/01/2027): tutto deve essere pubblicato ENTRO LE 6:00 (ora di Roma). Se alle 5:50 non hai finito, pubblica subito quello che hai già corretto (dopo controlla_pagina.py «OK») e scrivi nel report cosa è rimasto da fare.

7. Pubblica: un solo commit "Articoli riscritti in modo più chiaro AAAA-MM-GG" solo con index.html; git fetch + rebase, mai push --force (se il push è rifiutato, rifai fetch + rebase, massimo 3 volte). Se non c'è nulla da cambiare, nessun commit.

8. Report (stesso testo con SendUserMessage e PushNotification, in italiano semplice, massimo 80 parole):
   - «Parte 4: riscritti N articoli e M titoli.»
   - 3 esempi di titoli prima → dopo, un rigo ciascuno.
   - «Problemi»: solo cose che Mario deve sapere (parte 3 mancante, fonte sbagliata tolta, frase tolta perché non c'era in nessuna fonte, controllo fallito). Se nessuno: «Nessun problema.»
