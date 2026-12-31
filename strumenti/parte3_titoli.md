# Parte 3 — punto 4o: TITOLI CHE COLPISCONO

Regola permanente (Mario, 30/12/2026). È la regola «Come si scrive un articolo», punto E, di SKILL.md, riassunta qui per la parte 3. Si fa ogni mattina, mai saltare, DOPO i punti 4i e 4n e PRIMA del punto 5. Nessuna ricerca web.

1. Con uno script Python stampa, per ogni sezione di notizie di index.html (Primo piano, Confronto, Dall'estero, Italia, Cronaca dalle città, Europa, Mondo, Finanza, Benessere, Tecnologia, Intelligenza Artificiale), il `<h2 class="section-title">`, gli `<h3>` degli articoli, le `.duel-headline` e il numero di parole di ciascuno; stampa anche le voci del ticker.

2. Ogni titolo deve:
   - avere al massimo 15 parole;
   - mettere il pezzo più forte nelle prime 5 parole;
   - usare almeno una di queste 7 tecniche:
     1. il numero che pesa in testa («75mila palestinesi uccisi a Gaza: il conto che non si ferma»);
     2. il contrasto tra parole e fatti («Lavrov parla di "pace eterna", le bombe russe colpiscono un rifugio»);
     3. la frase più dura del protagonista tra virgolette («Trump dopo le bombe su Cuba: "Non abbiamo finito"»);
     4. un verbo d'azione (bombarda, caccia, gela, taglia, blocca, smentisce, ammette, sfida, cede, crolla, vola);
     5. chi paga («Manovra blindata al Senato: le opposizioni non possono cambiare una virgola»);
     6. il segreto o la cosa non detta («Armi all'Ucraina per il 2027: quanto costano è segreto»);
     7. la svolta inattesa («Bombe su Cuba, ma le Borse europee tirano dritto»).
   - Ammessi i due punti. Niente punti esclamativi. Domande solo se l'articolo ha la risposta. Vietati «shock», «choc», «vergogna», «incredibile», «pazzesco», «clamoroso», insulti e giudizi della redazione.

2b. REGOLE PIÙ IMPORTANTI DI TUTTE (Mario, 30/12/2026):
   - Il titolo deve essere una frase italiana completa e chiara, che chiunque capisce al primo colpo senza leggere l'articolo. Niente frasi telegrafiche (NO: «arrestato un 30enne, agente da operare»). Tra forte e chiaro vince chiaro.
   - Il `<h2 class="section-title">` di una sezione NON deve mai essere uguale (né quasi uguale) all'`<h3>` di un suo articolo: deve riassumere la sezione con parole diverse (es. h2 «Coltelli e machete in città: da Milano a Firenze, un poliziotto ferito e quattro fermati», h3 «Minaccia i passanti col coltello vicino al Duomo, poi manda in ospedale un poliziotto»). Se sono uguali, riscrivi l'h2 e la sua voce nel ticker.

3. Le `.duel-headline` (Confronto e card a più versioni) NON cominciano con «La tesi:». Ognuna riporta la tesi più dura della sua parte, tra virgolette se è una citazione (es. «Mosca: "Non acconsentiremo a una tregua permanente"»), senza che la redazione scelga tra le parti.

4. Riscrivi SOLO i titoli deboli: descrittivi, senza verbo forte né numero, con il fatto forte in fondo, oltre 15 parole, o `.duel-headline` che cominciano con «La tesi:». Quelli già buoni restano come sono.
   - Ogni parola del nuovo titolo deve essere vera e già scritta nell'articolo: mai cifre gonfiate, mai conseguenze inventate («guerra totale», «panico»); «crolla» solo per cali forti e «vola» solo per rialzi netti.
   - Accuse e giudizi pesanti su persone vere solo tra virgolette e attribuiti a chi li dice.
   - In Benessere, Tecnologia e Intelligenza Artificiale titoli forti ma senza parole dure se il fatto non lo richiede.
   - «La buona notizia» resta leggera: non toccarla.
   - Mai notizie su Israele in sé (regola ISRAELE).

4b. TEST SEVERO, OBBLIGATORIO PER OGNI TITOLO (Mario, 31/12/2026: «non deve mai più succedere». Quel giorno la parte 3 ha lasciato passare 5 titoli deboli giudicandoli «già buoni» perché corti e con un numero). Il dubbio NON salva il titolo: nel dubbio si riscrive.
   Per ogni `<h2 class="section-title">`, `<h3>` e `.duel-headline` (esclusa «La buona notizia») stampa con lo script una tabella con queste 3 domande e rispondi SÌ/NO a ciascuna:
   a) Nelle prime 5 parole c'è il colpo (numero che pesa, verbo d'azione, citazione dura, nome del responsabile)?
   b) Il titolo usa almeno una delle 7 tecniche in modo evidente (non basta un numero messo in fondo o in mezzo)?
   c) Un lettore che legge solo il titolo capisce cosa è successo E perché dovrebbe leggerlo?
   Se anche una sola risposta è NO, il titolo è DEBOLE e va riscritto. Avere meno di 15 parole o contenere un numero NON basta a renderlo buono.
   Segnali di titolo debole da riscrivere sempre: verbi burocratici o generici in testa («lancia una stretta», «chiedono colloqui», «guadagna», «rivendica», «fissa», «resta», «segue», «annuncia», «prosegue», «registra»); il fatto forte dopo la virgola o i due punti; la sola cronaca di un andamento («X sale del Y%»); duel-headline che ripete la tesi senza la frase più dura della parte.
   Esempi del 31/12/2026 (NO → SÌ):
   - «Piazza Affari guadagna quasi il 15% nel 2026, la metà dell'anno prima» → «Opa per 16 miliardi, quotazioni per 215 milioni: il 2026 di Piazza Affari»
   - «Papua, almeno 62 uccisi negli scontri: i leader locali chiedono colloqui di pace» → «Prabowo inaugura un ospedale, la Papua conta 62 uccisi e 11mila sfollati»
   - «Il Bangladesh lancia una stretta sui sostenitori di Hasina dopo almeno 17 uccisi» → «Almeno 17 uccisi, il Bangladesh schiera esercito e polizia contro il «terrorismo»»
   - «Trump rivendica lo scambio e fissa con Putin un nuovo round a gennaio» → «Trump: «L'accordo che la mia squadra ha negoziato», nuovo round con Putin a gennaio»
   - «Mosca: la tregua resta di 48 ore, lo scambio segue gli accordi di Abu Dhabi» → «Mosca: 350 prigionieri per parte e nessuna tregua oltre i termini fissati»
   SCRIPT OBBLIGATORIO (Mario, 31/12/2026): lancia python3 strumenti/controlla_titoli.py index.html. Ogni riga DEBOLE va riscritta (anche nel ticker, se il titolo c'è). Rilancia lo script finché stampa «OK» come ultima riga: senza «OK» il punto 4o NON è finito e non si passa al punto 5. Non modificare lo script.
   Dopo le riscritture rilancia la tabella: ogni titolo deve avere SÌ a tutte e 3 le domande. Se un titolo, dopo che lo hai riscritto, ha ancora un NO, riscrivilo di nuovo.

5. Se cambi un `<h2 class="section-title">`, aggiorna con lo stesso testo anche la sua voce nel ticker (se c'è). Cambia SOLO il testo dei titoli: struttura, classi, testi degli articoli, foto e CSS restano identici.

6. Poi rilancia `python3 strumenti/controlla_pagina.py index.html template.html` (deve dire «OK»), controlla con Playwright nessuno scroll orizzontale a 1280 e 390 px e nessun errore JavaScript, e pubblica con un commit a parte "Titoli più incisivi AAAA-MM-GG" (git fetch + rebase, mai push --force). Se non c'è niente da cambiare, nessun commit.

7. Nel report, tra i «Problemi», scrivi solo se hai riscritto più di 5 titoli (quanti e di quale parte, 1 o 2), oppure se un titolo debole è rimasto e perché.

8. «DA SAPERE PER CAPIRE» — MASSIMO 40 PAROLE (Mario, 31/12/2026, regola permanente). Nello stesso controllo conta con lo script le parole di ogni riquadro .context-box di index.html. Se uno supera le 40 parole, accorcialo togliendo parole e frasi superflue, senza aggiungere fatti nuovi e senza toccare struttura o CSS. Includi la modifica nel commit "Titoli più incisivi AAAA-MM-GG".
