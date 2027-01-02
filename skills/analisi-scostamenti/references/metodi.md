# Metodi di calcolo e interpretazione | v2.0.0

Usare solo il metodo supportato da dati e decisione. A = osservato, B = riferimento; i suffissi 1/0 identificano rispettivamente A/B. Conservare segni, basi e unità, snapshot delle fonti e versione del mapping.

## Contratto dati minimo esemplificativo

Una riga potrebbe contenere scenario, versione, period_start, period_end, entity_id, metric_id, account_id, dimensional_keys, unit, currency, amount, nature, source_id. Per rapporti includere numerator e denominator, per driver quantity, unit_price, standard, FX e identificatori stabili. La chiave dipende dalla granularità: non presumere unicità prima di definirla. Le fonti possono essere tabelle larghe, serie mensili, fogli o documenti, non è obbligatorio adottare questo schema. Separare metadati (calendario fiscale, unità, granularità, criteri di consolidamento, mapping e aggregazione, direzione KPI, soglie, cutoff, cambi e relative date/versioni). Non confondere snapshot progressivi e flussi elementari.

## Finestre temporali e aggregazioni

Sulla base di mesi interi chiusi, con esempio fine novembre 2026 ed esercizio solare:

| Finestra A | Finestra comparabile PY | Periodi |
|---|---|---:|
| MTD mensile chiuso: nov 2026 | nov 2025 | 1 |
| QTD: ott-nov 2026 | ott-nov 2025 | 2 |
| YTD: gen-nov 2026 | gen-nov 2025 | 11 |
| TTM: dic 2025-nov 2026 | dic 2024-nov 2025 | 12 |
| Rolling 3: set-nov 2026 | set-nov 2025 | 3 |
| FY: gen-dic 2026 (Actual soltanto se chiuso, altrimenti EAC/Forecast) | gen-dic 2025 | 12 |

Il QTD segue i trimestri fiscali (non necessariamente civili). Con esercizio luglio-giugno, YTD a novembre = luglio-novembre. Per confronto rolling rispetto alla finestra immediatamente precedente distinguere spostamento di un mese da blocco di N mesi senza sovrapposizione. Per calendari 4-4-5, 53 settimane, anni bisestili o periodi parziali, concordare mapping esplicito, date e numero di giorni. Per MTD parziale, se il cutoff A è al 15, confrontare con cutoff comparabile, verificare disponibilità e giorni lavorativi, non con tutto il mese. TTM completo richiede dodici mesi distinti. Non sommare YTD mensili; ricostruire flussi per differenza tra snapshot dello stesso esercizio/versione solo se coerenti e gestendo il reset fiscale.

Flussi: sommare importi elementari; se periodo non presente, mancante non zero. Saldi: valore alla data finale o media definita (es. media giornaliera o media apertura/chiusura dichiarata). Rapporti: rapporto fra basi coerenti, non media semplice dei ratio. Per tassi di occupazione, saturazione, qualità e altri KPI verificare pesi e regole; metriche come utenti unici, numero clienti attivi e mediane richiedono ricalcolo dal dettaglio, non somme. Per ricavi-credito e debiti-acquisti distinguere IVA e condizioni. Un confronto di tassi dei cambi si interpreta nella convenzione definita.

## Scomposizione ricavi prezzo-volume-mix (PVM)

Per un gruppo omogeneo di SKU, con volumi non negativi e unità comuni, prezzi netti comparabili, quantità totali Q0 e Q1 > 0, quote s0_i = q0_i/Q0, s1_i = q1_i/Q1 e prezzi p0_i, p1_i:

- Volume = (Q1-Q0) × Σ(s0_i × p0_i).
- Mix = Q1 × Σ((s1_i-s0_i) × p0_i).
- Prezzo = Σ(q1_i × (p1_i-p0_i)).
- Totale = Σ(q1_i × p1_i) - Σ(q0_i × p0_i).

È un'allocazione sequenziale volume → mix → prezzo; attribuzioni alternative possono differire. Il prezzo incorpora l'interazione con i volumi effettivi. Per prezzo specifico calcola ricavi coerenti al netto di sconti/resi; resi, volumi negativi e altre anomalie richiedono trattamento separato. Per SKU entrati/usciti, separare ricavi nuovi (+A) e cessati (-B) nel ponte, applicando PVM al solo perimetro comune con basi utilizzabili. Per SKU con quantità pari a zero il prezzo medio osservato è indeterminato; non imputarlo senza fonte o scenario dichiarato. Se le quantità non sono omogenee (kg e pezzi, ore e contratti), applica il metodo per gruppi omogenei o mostra solo un bridge alternativo documentato. Non sommare due decomposizioni dello stesso totale.

Esempio sintetico (pezzi, EUR): A/B indicano scenari, SKU X: q0=60 p0=10, q1=66 p1=11; SKU Y: q0=40 p0=20, q1=54 p1=19. B=1400, A=1752, delta=352; volume=280, mix=60, prezzo=12, residuo=0.

## FX, perimetro, calendario e componenti non ricorrenti

Per importo in valuta locale L e fattore r espresso come EUR per unità locale (convertito se necessario), traduzione L×r. Dato un confronto omogeneo a cambi costanti del riferimento:

- Effetto variazione locale a cambio B = (L1-L0)×r0.
- Effetto traduzione FX = L1×(r1-r0).
- Somma = L1×r1-L0×r0.

Calcolare per valuta e periodo con cambi appropriati alle voci (flussi vs saldi); verificare tassi, data e convenzione. Per cambio USD/EUR espresso diversamente convertire esplicitamente, non invertire alla cieca. Non confondere effetto traduzione, transazionale ed economico. Per PVM + FX, eseguire il ponte operativo in valuta locale e convertire i driver al tasso B, poi FX al valore A; verificare totale. Per perimetro, identificare inclusioni/esclusioni documentate, ad esempio nuovo business, acquisito/ceduto, fuori perimetro; mostrare reported, base like-for-like e riconciliazione. Evitare doppi conteggi con mix, FX e componenti non ricorrenti. Separare calendario (numero di giorni comparabili e produttività per giorno) solo con base applicabile. Non normalizzare una tantum senza evidenze; mostra ponte tra risultato riportato e normalizzato per entrambe le basi.

## Costi e budget flessibile

Per singolo driver omogeneo con costo fisso pianificato F0, tasso variabile standard v0, attività pianificata Q0 e realizzata Q1, costo effettivo C1:

- Budget statico B = F0 + v0×Q0.
- Budget flessibile BF = F0 + v0×Q1 (entro fascia di capacità e standard applicabili).
- Effetto attività = BF-B.
- Residuo vs flessibile = C1-BF (varianza non spiegata ulteriormente, non automaticamente inefficienza).
- Totale C1-B = attività + residuo. Se i costi sono positivi, impatto sul risultato = -(C1-B).

Esempio: F0=300, v0=4, Q0=100, Q1=120, C1=750. B=700, BF=780, attività=80, residuo=-30, delta=50. Maggiore costo rispetto al piano, costo inferiore al flessibile; indagare tariffe, consumo e fissi prima di dire efficienza. Modelli a scaglioni, costi misti, capacity step, stagionalità e cambi standard richiedono funzioni coerenti.

Con attività effettiva, quantità standard consentita SQ, quantità effettiva utilizzata AQ, prezzo standard SP e prezzo effettivo AP:

- Efficienza/consumo = (AQ-SQ)×SP.
- Prezzo = AQ×(AP-SP).
- Totale = AQ×AP-SQ×SP.
- Se si parte da quantità consentita a budget BQ, aggiungere attività = (SQ-BQ)×SP.

Prezzo qui è riferito al consumato; lo scostamento su acquisti usa quantità acquistata e non è direttamente equivalente. Distinguere scarti, resa, ore e assorbimento overhead (capacità, base di allocazione e costi effettivi). Se non si hanno dati di inventario, non forzare la riconciliazione tra costo acquistato, consumato e COGS.

## Margine e KPI, patrimonio e cash flow

Con ricavi R e costo C positivi, risultato M=R-C, delta M=delta R-delta C. Margine percentuale = M/R solo se base sensata e non nulla. Per R0,R1 positivi, ponte del margine monetario con m0=M0/R0, m1=M1/R1: effetto scala=(R1-R0)×m0; effetto tasso=R1×(m1-m0). Somma = M1-M0; è una decomposizione aritmetica, non prova del driver. Usare categorie di costo omogenee e ponte P&L separato.

Nelle gerarchie finanziarie definizioni interne di EBITDA/EBIT e cash flow devono essere esplicite; subtotali mai sommati ai componenti. Cassa finale = apertura + flussi netti (operativi, investimenti, finanziamenti, FX/altri effetti di riconciliazione, secondo il rendiconto); confronta separatamente delta saldi e delta flussi, e ricostruisci eventuale differenza di apertura.

Se disponibili dati coerenti, DSO = crediti commerciali medi / vendite a credito × giorni, DIO = magazzino medio / COGS × giorni, DPO = debiti commerciali medi / acquisti a credito × giorni. Coerenza IVA, valuta, date e denominatori; eventuale proxy è dichiarata. CCC = DSO+DIO-DPO. Effetto teorico di riduzione giorni = flusso annuo pertinente/giorni annui × giorni, condizionato e non equivalente a utile o cassa sicuramente incassata. Valori ratio negativi/senza base plausibile non sono interpretabili come indicatori ordinari.

## EAC e affidabilità

EAC FY = consuntivo periodi chiusi + Forecast restanti periodi del medesimo esercizio, indipendentemente da data di emissione; controllare sovrapposizioni e copertura. Delta vs Budget FY = delta Actual YTD vs Budget YTD + delta Forecast residuo vs Budget residuo, per flussi e basi omogenee. Per FY forecast revisioni, distinguere nuove informazioni realizzate da previsione residua modificata; bloccare se le versioni non sono disponibili. Non annualizzare delta temporanei. Non sommare EAC con TTM; sono oggetti diversi.

Dichiarare ipotesi e scenari, distinguere recuperi attesi da realizzati. Per decisioni materiali identificare controevidenze, trade-off, sostenibilità, orizzonte, sensitività, owner proposto e checkpoint. Per misura di accuratezza forecast usare snapshot precedenti alla realizzazione e stessi periodi; errore = Actual-Forecast; bias medio con segno, MAE = media |errore|; WAPE = Σ|errore|/Σ|Actual| solo se denominatore >0. Dichiarare campione, orizzonte e coverage; evitare MAPE con zeri; non attribuire probabilità senza dati.
