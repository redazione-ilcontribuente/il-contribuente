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

5. Se cambi un `<h2 class="section-title">`, aggiorna con lo stesso testo anche la sua voce nel ticker (se c'è). Cambia SOLO il testo dei titoli: struttura, classi, testi degli articoli, foto e CSS restano identici.

6. Poi rilancia `python3 strumenti/controlla_pagina.py index.html template.html` (deve dire «OK»), controlla con Playwright nessuno scroll orizzontale a 1280 e 390 px e nessun errore JavaScript, e pubblica con un commit a parte "Titoli più incisivi AAAA-MM-GG" (git fetch + rebase, mai push --force). Se non c'è niente da cambiare, nessun commit.

7. Nel report, tra i «Problemi», scrivi solo se hai riscritto più di 5 titoli (quanti e di quale parte, 1 o 2).
