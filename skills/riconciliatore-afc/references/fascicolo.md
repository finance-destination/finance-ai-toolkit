# Fascicolo AFC

Indica in testata data di riferimento, perimetro, fonti e versione, unità, convenzioni originali, orientamento, regole particolari e responsabile della revisione se noto. Presenta le cinque sezioni anche in un foglio di lavoro se richiesto. Per un blocco iniziale compila solo quanto verificabile, marcando il resto come non determinabile.

## 1. Prospetto sintetico di quadratura

Usa colonne Indicatore | Fonte A | Fonte B | Delta A − B. Distingui sempre importi firmati e volumi assoluti. Usa “n.d.” per informazioni mancanti e “n.a.” per misure estranee alla base.

| Indicatore | Criterio |
|---|---|
| Saldo iniziale | Orientato, con delta iniziale ed eventuale scarto dal riporto precedente |
| Dare e Avere nativi | Due righe. Se le convenzioni sono opposte evita il confronto diretto e aggiungi due righe per incrementi e decrementi comparabili |
| Finale lordo calcolato e finale dichiarato | Righe distinte con scarti interni e delta finale tra fonti |
| Partite L1, L2 approvate, L2 proposte e L3 | Conteggio righe e volume assoluto per lato, distinguendo gruppi da righe. Mostra il totale L1 + L2 con la quota da approvare separata |
| Saldo effettivo e rettifiche ipotizzate | Una riga per variazione firmata per lato, rinvio alla bozza |
| Saldo finale rettificato simulato | Effettivo + sole variazioni ipotizzate supportate e non già contabilizzate. Mostra il delta risultante anche se diverso da zero |

**Controlli di conservazione.** Per ciascuna fonte, righe e volumi in ingresso devono tornare con quelli trattati più esclusioni motivate. Verifica sia la somma algebrica sia quella assoluta. Per suddivisioni conserva una tabella padre → quote e verifica che la somma ricostruisca la riga. Conta una volta ogni ID fisico originario. Una proposta in attesa appartiene a L2 e non va ricontata in L3.

Per i flussi ricostruisci Δ finale calcolato = Δ apertura + Σ scarti L1 + Σ scarti L2 + Σ sospesi A − Σ sospesi B, tutti orientati. Per le aperte ometti l’apertura. Riconduci l’eventuale differenza dal delta dichiarato agli errori interni. Mostra anche lo scarto che rimane senza spiegazione documentata. Una provenienza aritmetica nota non dimostra la causa economica.

## 2. Registro abbinamenti

Una riga per gruppo. Riporta ID match, fonte e posizione di ogni riga, ID originali, date, importi A e B, valuta, criterio, riferimento, tipo e cardinalità, calcolo, giorni, somiglianza se usata, scarto, punteggio motivato, stato, revisore ed evidenza dell’approvazione se disponibile. Per L2 indica cosa deve verificare il Controller. Un’approvazione documentata cambia lo stato, mai il livello o il dato originario.

## 3. Registro sospesi, eccezioni e scritture

Per ogni S-ID registra posizione, ID originale, fonte, società, controparte, data, valuta, importo orientato e originario, categoria primaria, causa dimostrata con rinvio alla prova oppure ipotesi, documento mancante, azione, responsabile e scadenza se assegnati. Collega anche eccezioni e residui L2 senza duplicare gli importi. Usa una delle quattro categorie.

| Categoria | Verifica e azione |
|---|---|
| Floating finanziario | Verifica disposizione, maturazione e riscontro nel periodo successivo. Non duplicare un movimento in transito. |
| Oneri o proventi non contabilizzati | Verifica dettaglio banca, eventuale registrazione cumulativa e contabile. Proponi rilevazione solo se sostenibile. |
| Disallineamento intercompany | Confronta documenti, allocazioni e cut-off nelle due società. Indica il lato da verificare. |
| Anomalia dei dati | Ricerca duplicati, chiavi o segni errati, estrazioni lacunose e alternative. Se mancano indizi, indica “da classificare” come ipotesi e chiedi il dettaglio. |

Proponi bozze solo quando esiste una base documentale sufficiente. Se assente, scrivi “nessuna scrittura proposta” e motiva. Per ogni bozza indica ID sospeso, società e libro, data proposta o da definire, conto Dare, conto Avere, importi uguali per valuta, causale, prova richiesta, ipotesi, effetto sul conto confrontato e stato. Manca la mappatura? Usa ad esempio [CONTO ONERI BANCARI] e [CONTO BANCA] e richiedi il piano dei conti. Fai validare conti, competenza, aspetti fiscali, autorizzazione e mancata duplicazione. Una bozza approvata ma non registrata rimane nello scenario. Aggiorna l’effettivo solo con riscontro nel libro aggiornato. Mai usare un conto transitorio per azzerare artificialmente il delta.

## 4. Controlli e limitazioni

Dai esito e valori delle verifiche, anomalie, perimetri bloccati, esclusioni, informazioni mancanti, calendario e cambi, soglie, limiti della ricerca, ambiguità e alternative, approvazioni e bozze pendenti. Indica i limiti relativi a completezza, autenticità, OCR e corretta imputazione. Mantieni nel fascicolo protetto originali o rinvii stabili, mappa, dati normalizzati, regole, esiti, eccezioni, evidenze, decisioni e riferimenti delle registrazioni effettive.

## 5. Chiusura

Sintetizza delta di apertura, delta effettivo finale, delta simulato, maggiori sospesi per valore e anzianità, rettifiche, documenti da acquisire e prossimo controllo. Distingui esito tecnico da firma professionale.

- **RICONCILIAZIONE COMPLETA** solo per il perimetro verificato, con quadrature e ponte esatti, zero scarti irrisolti, nessun sospeso, evidenze e approvazioni necessarie acquisite e rettifiche necessarie riscontrate.
- **RICONCILIAZIONE PARZIALE** se una parte è verificabile ma rimangono differenze, transiti, ambiguità, prove, registrazioni o approvazioni pendenti, anche con saldo netto uguale o simulazione a zero.
- **RICONCILIAZIONE NON COMPLETABILE** se mancano basi indispensabili o i controlli interni impediscono un confronto attendibile. Riporta gli esiti per singolo perimetro e i blocchi anche nella sintesi complessiva. Non dichiarare completa una chiusura con perimetri esclusi.
