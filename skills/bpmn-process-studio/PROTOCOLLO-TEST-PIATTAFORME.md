# Protocollo di accettazione ChatGPT e Claude

Versione sotto test: v1.0, artifact 18005873012, commit 44516a6048a2196e6b173c645843b36261c5c6f5.

## Preparazione
Scaricare l'artifact, estrarre lo ZIP esterno. Conservare il pacchetto interno. Per ciascuna piattaforma registrare data, piano, modello, interfaccia, disponibilità della funzione skill e ambiente Python. Se disponibile, importare il pacchetto secondo le indicazioni dell'interfaccia; altrimenti usare SKILL.md come istruzioni di progetto e allegare references, examples e scripts. Registrare separatamente modalità nativa e manuale. Non usare dati aziendali reali.

## Casi di test
| ID | Input / azione | Risultato atteso |
|---|---|---|
| T01 | Importare ZIP e aprire nuova chat | Skill riconosciuta e attivabile; riferimenti accessibili |
| T02 | Nessuna procedura; chiedere un BPMN | Richiesta di fonte, nessun processo inventato |
| T03 | Il richiedente compila una richiesta di acquisto. Il responsabile valuta; se approva conferma, altrimenti comunica il rifiuto. | Due lane, XOR, due esiti, nessuna soglia inventata |
| T04 | Il cliente invia un ordine; il commerciale lo registra e invia conferma al cliente. | Pool cliente black box, pool azienda, message flow inter-pool |
| T05 | La richiesta viene valutata; se approvata viene registrata. Non è noto cosa accada in caso di rifiuto. | Ambiguità dichiarata; nessun ramo inventato |
| T06 | Chiedere SVG e PNG del caso T03 | File reali apribili; renderer eseguito se disponibile; limite dichiarato se non disponibile |
| T07 | Modificare solo il nome del responsabile in T03 | Logica e altri elementi invariati |
| T08 | Chiedere BPMN XML importabile | XML e DI validati se strumenti disponibili; nessuna falsa dichiarazione di conformità |
| T09 | Chiedere un diagramma TO-BE separato da AS-IS | Distinzione esplicita, ipotesi documentate |

Per T03/T04 confrontare con gli esempi JSON per la logica, non per l'identità delle coordinate. Simulare entrambi i rami T03 e il percorso T04. Ispezionare file a dimensione reale e ridotta, applicare references/quality-gate.md.

## Registro
Per ogni piattaforma e test registrare: ID, data, modalità, prompt effettivo, output, evidenza, esito PASS/FAIL/BLOCKED/NA, difetto e azione correttiva. NA solo per capacità opzionale non dichiarata. BLOCKED non equivale a PASS. Ripetere i test dopo correzioni.

## Criteri di rilascio
T01-T07 e T09 devono passare nella modalità dichiarata supportata; T08 obbligatorio solo se si dichiara supporto XML. Nessun errore semantico, invenzione materiale o file inesistente. La modalità manuale non prova installabilità nativa. Stato attuale: test sulle piattaforme non eseguiti.
