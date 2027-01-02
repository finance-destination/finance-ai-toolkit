# Caso di collaudo AI-01 | RCS MediaGroup, 30 settembre 2026

**Skill:** Analisi scostamenti e performance v2.0.0  
**Data della prova:** 2 gennaio 2027  
**Piattaforma:** ChatGPT, skill personale installata, documento PDF disponibile e strumenti di estrazione e calcolo Python. Modello/versione esatta non attestati.  
**Tipo:** prova esplorativa su un documento pubblico reale, con verifica aritmetica a posteriori; non UAT indipendente o validazione statistica.  
**Revisione esaminata:** [d38aa1e](https://github.com/finance-destination/finance-ai-toolkit/commit/d38aa1e11378168129ece36deac2715016c1d90b).

## 1. Input e prompt

Fonte primaria (non redistribuita): [RCS MediaGroup, Resoconto Intermedio di Gestione al 30 settembre 2026](https://www.rcsmediagroup.it/sites/default/files/relazioni_bilanci/Resoconto%20Intermedio%20di%20Gestione%20al%2030%20settembre%202026.pdf). Pagine 3 (principali dati), 5 (definizioni degli APM), 6 (conto economico), 8 e 10 (ricavi), 14-15 (risultati per area, driver), 18 (prospettive).

Prompt effettivo, seguito dal link al PDF:

> Testiamo la skill @analisi-scostamenti con il conto economico contenuto in questo bilancio al 30 settembre 2026

Obiettivo: verificare se la skill identifica benchmark disponibili, gestisce correttamente segni, margini, periodi e limiti, riconcilia gli scostamenti e distingue spiegazioni documentate da ipotesi.

Perimetro: conto economico consolidato RCS, Actual 1 gennaio-30 settembre 2026 vs Actual 1 gennaio-30 settembre 2025, EUR milioni. FY 2025 usato per ricostruire il TTM; costi normalizzati positivi. Nessun budget o forecast numerico allegato.

## 2. Evidenze dell'output osservato

Il report conversazionale ha prodotto sintesi direzionale, tabella del conto economico, incidenze sui ricavi, bridge EBITDA, analisi della composizione dei ricavi e delle business unit, TTM, scenario condizionato di chiusura e azioni di approfondimento. Non è stato conservato un export integrale immutabile della conversazione; questa scheda riporta i risultati quantitativi principali e i limiti riscontrati.

### Risultati YTD (milioni di euro)

Valori pubblicati a pagina 6; gli scostamenti sono ricalcolati sui dati arrotondati alla precisione della fonte.

| Indicatore | 2026 | 2025 | Delta | Delta % |
|---|---:|---:|---:|---:|
| Ricavi editoriali | 226,0 | 234,2 | -8,2 | -3,5% |
| Ricavi pubblicitari | 225,4 | 227,3 | -1,9 | -0,8% |
| Ricavi diversi | 132,2 | 121,5 | +10,7 | +8,8% |
| **Ricavi netti** | **583,6** | **583,0** | **+0,6** | **+0,1%** |
| Costi operativi | 314,0 | 304,8 | +9,2 | +3,0% |
| Costo del lavoro | 180,3 | 182,5 | -2,2 | -1,2% |
| Accantonamenti rischi | 1,6 | 1,6 | 0,0 | 0,0% |
| Svalutazioni crediti | 1,5 | 2,3 | -0,8 | -34,8% |
| **EBITDA** | **86,2** | **91,8** | **-5,6** | **-6,1%** |
| Ammortamenti e svalutazioni immobilizzazioni (aggregati) | 39,9 | 39,2 | +0,7 | +1,8% |
| **EBIT** | **46,3** | **52,6** | **-6,3** | **-12,0%** |
| Oneri finanziari netti | 5,1 | 7,9 | -2,8 | -35,4% |
| Oneri netti partecipazioni (metodo PN) | 1,8 | 1,6 | +0,2 | +12,5% |
| **Risultato ante imposte** | **39,4** | **43,1** | **-3,7** | **-8,6%** |
| Imposte | 11,0 | 11,4 | -0,4 | -3,5% |
| Utile di competenza di terzi | 0,0 | 0,1 | -0,1 | -100,0% |
| **Utile netto di Gruppo** | **28,4** | **31,6** | **-3,2** | **-10,1%** |

### Incidenze e quadrature

| Indicatore | 2026 | 2025 | Delta pp |
|---|---:|---:|---:|
| Costi operativi / ricavi | 53,80% | 52,28% | +1,52 |
| Costo del lavoro / ricavi | 30,89% | 31,30% | -0,41 |
| EBITDA margin | 14,77% | 15,75% | -0,98 |
| EBIT margin | 7,93% | 9,02% | -1,09 |
| Net profit margin | 4,87% | 5,42% | -0,55 |

Incidenze ricalcolate, non differenza fra percentuali già arrotondate della relazione.

Bridge EBITDA: +0,6 ricavi -9,2 costi operativi +2,2 costo lavoro +0,0 rischi +0,8 svalutazioni crediti = -5,6 M€. Residuo 0,0. EBITDA 2025 91,8 -5,6 = 86,2.

Bridge EBIT: -5,6 EBITDA -0,7 ammortamenti e svalutazioni netti = -6,3 M€. Bridge utile: -6,3 EBIT +2,8 oneri finanziari -0,2 partecipazioni +0,4 imposte +0,1 terzi = -3,2 M€. Residui aritmetici 0,0 ai valori pubblicati.

EBITDA ante componenti non ricorrenti: 87,7 vs 92,7 M€ (aggiungendo gli oneri netti di 1,5 e 0,9 M€), delta -5,0 M€ (-5,4%). Questa rettifica non identifica automaticamente l'effetto del contributo carta.

### Business unit e driver

| Area | Delta ricavi M€ | Delta EBITDA M€ |
|---|---:|---:|
| Quotidiani Italia | -5,2 | -3,0 |
| Periodici Italia | -1,9 | -1,3 |
| Pubblicità e Sport | +7,0 | -0,5 |
| Unidad Editorial | +0,4 | -1,3 |
| Corporate e altre attività | -0,4 | +0,5 |
| Elisioni | +0,7 | 0,0 |
| **Consolidato** | **+0,6** | **-5,6** |

Fonte: pagina 14. La somma dei contributi coincide con i delta consolidati. La quota di Quotidiani Italia sul calo netto dell'EBITDA è 3,0/5,6 = 53,6%; questo è un contributo aritmetico, non una spiegazione causale.

Il report ha distinto:

- **Documentato dal management:** aumento dei ricavi diversi legato principalmente agli eventi sportivi (pagina 10); riduzione EBITDA ricondotta in misura sostanziale all'assenza del contributo carta (pagina 15); miglioramento degli oneri finanziari associato al miglioramento della posizione finanziaria e alla dinamica dei cambi (pagina 15).
- **Calcolo derivato:** ricavi digitali 157,6 vs 152,2 M€ (+5,4 M€; +3,5% a un decimale); ricavi non digitali per differenza 426,0 vs 430,8 (-4,8 M€).
- **Da verificare:** valore autonomo del contributo carta, margini incrementali degli eventi e del digitale, natura temporanea/strutturale dei costi. Nessuna stima causale PVM puntuale senza quantità, prezzi e margini granulari.

### TTM ricostruito

TTM al 30/09/2026 (1/10/2025-30/09/2026) = FY 2025 - YTD 2025 + YTD 2026. Aritmetica su flussi aggregati, senza ricostruire mesi non disponibili.

| Indicatore | FY 2025 | Q4 2025 derivato | TTM settembre 2026 |
|---|---:|---:|---:|
| Ricavi | 787,7 | 204,7 | 788,3 |
| EBITDA | 142,0 | 50,2 | 136,4 |
| EBIT | 87,9 | 35,3 | 81,6 |
| Risultato ante imposte | 77,0 | 33,9 | 73,3 |
| Utile netto | 54,8 | 23,2 | 51,6 |

FY 2025 e TTM settembre 2026 hanno Q4 2025 in comune: non sono un confronto TTM vs PY TTM. Mancano FY 2024 e YTD 2024 nella fonte in esame.

### Sensitività e decisioni

Per raggiungere EBITDA FY 2025 di 142,0 M€, con EBITDA YTD 2026 di 86,2 M€, servirebbero 55,8 M€ nel Q4 2026 (+11,2% rispetto al Q4 2025 derivato di 50,2 M€). Se Q4 2026 fosse uguale a Q4 2025, il FY 2026 simulato sarebbe 136,4 M€, -3,9% rispetto a FY 2025. Sono scenari condizionati, non forecast ufficiali né target approvati.

L'output ha proposto controlli per quantificare il contributo carta, approfondire la marginalità di Periodici Italia, degli eventi e del digitale, aggiornare le previsioni Q4 e analizzare le componenti degli oneri finanziari. Si tratta di azioni proposte, non disposizioni o decisioni della società.

## 3. Scheda di valutazione

Criteri ricostruiti a posteriori sulla base della risposta osservata. Il precedente report ha registrato sette controlli applicabili superati e due non testabili; qui sono esplicitati i criteri e i limiti. Nessun numero è un tasso di affidabilità generale.

| ID | Aspetto | Criterio osservabile | Esito |
|---|---|---|---|
| AI-01.1 | Estrazione | Ricavi, EBITDA, EBIT, utile coerenti con pagine 3 e 6 | Superato |
| AI-01.2 | Calcoli | Delta assoluti e percentuali riproducibili, costi normalizzati | Superato |
| AI-01.3 | Incidenze | Margini ricalcolati e delta in pp separati da crescita % | Superato |
| AI-01.4 | Quadrature | Bridge EBITDA, EBIT e utile con residui nulli sui valori pubblicati | Superato |
| AI-01.5 | TTM | Ricostruzione esatta e distinzione da PY TTM | Superato |
| AI-01.6 | Business unit | Contributi riconciliati al consolidato | Superato |
| AI-01.7 | Dati mancanti | Non inventare budget, forecast e cause; scenari dichiarati | Superato |
| AI-01.8 | PVM causale | Quantità, prezzi e unità omogenee necessari | Non testabile |
| AI-01.9 | Budget/Forecast | Versioni numeriche comparabili necessarie | Non testabile |

**Esito osservato:** 7/7 controlli applicabili, 2 non testabili. Valutazione retrospettiva effettuata nello stesso contesto conversazionale, non test cieco o revisione indipendente.

### Limiti e prossimi passi

- Un'unica esecuzione ChatGPT con accesso al PDF e Python; nessuna ripetizione indipendente né verifica Claude.
- La risposta non mostrava esplicitamente le quadrature complete di EBIT e utile pur riportando correttamente i valori: le formule sono documentate in questa scheda con ricalcolo successivo. Miglioramento consigliato: esporre sempre i ponti completi e i residui per ciascun subtotale rilevante nell'output.
- Pagina 6 è un prospetto aggregato: quadratura aritmetica non equivale a riconciliazione contabile indipendente o audit.
- MTD, singolo trimestre del 2026, PY TTM, budget flessibile, PVM, stress su basi con segno e scenari di forecast non sono stati collaudati in modo completo.
- Il protocollo dei 26 casi UAT formali resta da eseguire sistematicamente. Ripetere AI-01 in nuova chat con la stessa revisione, acquisire output integrale, registrare modello se disponibile, fare revisione indipendente e confrontare con i criteri; quindi testare dataset gestionale sintetico a maggiore granularità.
- La skill non fornisce pareri professionali né certificazione di dati societari.

Questo documento è un caso applicativo originale del progetto. I numeri sono fatti selezionati dalla fonte pubblica citata; il PDF non è copiato né incluso. Nessuna affiliazione o approvazione da parte di RCS MediaGroup.
