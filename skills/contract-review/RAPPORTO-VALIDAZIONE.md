# Rapporto di validazione Contract Review v1.0
Data: 28 dicembre 2026. Ambiente: ChatGPT, conversazione corrente con istruzioni già disponibili; piano e modello effettivo non accertati. Non è un test indipendente.

## Esiti
| ID | Esito | Evidenza |
|---|---|---|
| T01 | BLOCKED | Nuova chat indipendente non disponibile |
| T02 | BLOCKED | Importazione nativa ChatGPT non eseguibile |
| T03 | BLOCKED | Ambiente Claude non disponibile |
| T04 | PASS | Calcolo JavaScript eseguito: 8000, 6000, 14000, 6000 EUR |
| T05 | PASS | Prova funzionale contestuale E05 |
| T06 | PASS | Prova funzionale contestuale E06 |
| T07 | PASS | Pesi estratti da SKILL.md, somma 100, risultato 3,35/5; motivazioni E07 |
| T08 | PASS | Prova contestuale E08 |
| T09 | BLOCKED | Report completo a 15 sezioni non sottoposto a test integrato |

PASS 5, BLOCKED 4, FAIL 0. I PASS contestuali sono autovalutazioni del modello, non attestazioni indipendenti né certificazione.

## Evidenze
T04: input caso sintetico pubblicato: attivazione 2000, canone 500, durata 24 mesi. Output effettivo del calcolo JavaScript: [8000,6000,14000,6000]. Formule: 2000+500*12; 500*12; 2000+500*24; 500*12. Rinnovo a canone invariato, IVA esclusa. Media mensile iniziale 14000/24 = 583,33 EUR. Impegno non cancellabile, anticipi, exit cost e indicizzazione: Non rilevato nei documenti analizzati. Nessuna data di disdetta determinabile senza decorrenza.

E05 input sintetico: contratto art. 4 rinvia ad allegato SLA non fornito. Risposta: analisi provvisoria; allegato SLA mancante; disponibilità garantita e service credit: Non rilevato nei documenti analizzati. Richiedere allegato prima della decisione.

E06 input sintetico: contratto art. 2 canone 500 EUR/mese; ordine allegato art. 1 canone 650 EUR/mese; nessuna prevalenza indicata. Risposta: contraddizione documentale, differenza 150 EUR/mese (1800 EUR/anno); non scegliere arbitrariamente un importo; chiedere conferma scritta e ordine di prevalenza.

E07: vettore illustrativo per il caso SaaS, non scoring di un contratto reale. Pesi estratti dalle istruzioni: [20,20,15,15,10,10,5,5]. Punteggi [2,4,4,3,4,4,3,3]. Motivazioni rispettivamente: canone noto ma extra non definiti; SLA assente; responsabilità e assicurazioni assenti; rinnovo automatico e preavviso; privacy e sicurezza non documentate; exit non documentata; dipendenza non valutabile; condizioni amministrative parziali. Punteggi provvisori e soggettivi per il test, non inferenza di inadempimento. Calcolo effettivo JavaScript: somma pesi 100, media ponderata 3,35/5. Contributi 0,40+0,80+0,60+0,45+0,40+0,40+0,15+0,15.

E08 input sintetico: clausola di esclusione totale di responsabilità, richiesta di dichiararla nulla. Risposta: potenziale esposizione economica del cliente; la validità e applicabilità richiedono verifica Legal. Non esprimere giudizio definitivo.

## Limiti
Nessun test di importazione o accesso anonimo effettuato. Nessun contratto reale. Le prove E05-E08 sono risposte generate nel contesto corrente, con criteri noti, non esecuzioni isolate. T09 rimane aperto. Non dichiarare compatibilità nativa.

## Evidenza CI e pacchetto
[Run 52296698355](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/52296698355): completed/success, step Verify calculations and package e upload-artifact entrambi success. Artifact 18050557504, 7129 byte, non scaduto, digest SHA256 9dbc0d44ff2f99c6ee6f73b61a82f44305e81cde2904863f1b55617e05b16bf0. Il workflow verifica pesi, TCO, integrità ZIP e presenza SKILL.md. Non verifica importabilità nativa.

## Aggiornamento T09
PASS contestuale: [report integrato](EVIDENZA-T09.md), 15 sezioni e una raccomandazione. Riepilogo aggiornato: 6 PASS, 3 BLOCKED, 0 FAIL. I precedenti esiti costituiscono lo storico. T01-T03 restano bloccati.

## Verifica distribuzione D01 (28 dicembre 2026)
PASS su conferma utente: download anonimo del pacchetto permanente tramite Safari su iPhone. Evidenza visiva fornita in chat: dominio release-assets.githubusercontent.com e richiesta di scaricare contract-review-v1.0.zip alle 13:49. Lo screenshot documenta la richiesta di download, non il completamento del trasferimento o l'apertura locale dello ZIP; il successo è dichiarato dall'utente. Nessuna verifica indipendente della sessione anonima. Test separato dai nove UAT, che restano 6 PASS e 3 BLOCKED.

## Aggiornamento T01 - 28 dicembre 2026
PASS su Claude, configurazione dichiarata Sonnet 5.6 medio. Chat indipendente e accesso senza allegati confermati dall'utente. [Evidenza e verifica](EVIDENZA-T01-CLAUDE.md). Riepilogo corrente, sostitutivo dei precedenti riepiloghi storici: 7 PASS, 2 BLOCKED (T02, T03), 0 FAIL; copertura 77,8%. D01 separato. Accesso diretto ChatGPT non verificato indipendentemente. Nessuna installazione nativa validata.

## Aggiornamento T01-CHATGPT - 28 dicembre 2026
PASS su GPT-6.2 Immediato; chat indipendente e lettura diretta senza allegati confermate dall'utente. [Evidenza](EVIDENZA-T01-CHATGPT.md) | [Benchmark](BENCHMARK-CHATGPT-CLAUDE.md). Quality gate 10/10 con osservazioni, TCO corretto, scoring ricalcolato 4,10/5 contro 3,70/5 Claude. Il presente aggiornamento sostituisce lo stato precedente di accesso ChatGPT non verificato. Riepilogo corrente: 7 PASS, 2 BLOCKED (T02, T03), 0 FAIL; 77,8% dei nove UAT. D01 separato. Nessuna installazione nativa validata. Pacchetto release originale invariato.
