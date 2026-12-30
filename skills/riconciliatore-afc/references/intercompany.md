# Percorso intercompany

## Perimetro reciproco

Costruisci una matrice per società A, controparte B, società B, controparte A, rapporto, valuta e data. Verifica i codici legali e la tabella di raccordo dei conti. Una ragione sociale simile non dimostra l’identità. Separa i due versi commerciali, i finanziamenti, gli interessi e gli altri rapporti. Non compensare crediti e debiti distinti, società diverse o valute diverse. Un totale di gruppo a zero può celare scarti opposti.

Per esempio, per **debiti della controllante verso la controllata** confronta il fornitore controllata nel libro della controllante con il cliente controllante nel libro della controllata. Esprimi positivo il debito di A e il credito di B. Una fattura aumenta entrambi (A Avere, B Dare), pagamento e nota di credito li riducono (A Dare, B Avere). Per crediti della controllante e debiti della controllata inverti il raccordo. Non dedurre il ruolo dal controllo societario. Mantieni l’eventuale saldo anomalo di segno opposto.

## Scegli la base

| Dati | Verifica consentita |
|---|---|
| Movimenti completi | Apertura, flussi, chiusura e confronto dei progressivi. Isola il delta di apertura e ricercalo nella chiusura precedente. |
| Partite aperte alla stessa data | Usa solo il residuo ancora dovuto alla data di riferimento, incluse partite di anni precedenti e anticipi con segno. Verifica la somma contro il saldo del partitario, poi il raccordo con il mastro se disponibile. Indica i flussi come non applicabili. |
| Solo saldi | Confronta saldo per conto e coppia con il reciproco orientato. Nessuna deduzione sulle singole partite. Per una riconciliazione analitica chiedi i due partitari, esito non completabile. |

Non sommare saldi iniziali e partite aperte preesistenti. Se una fonte è a movimenti e l’altra a residui, ricostruisci la stessa base solo con apertura analitica, allocazioni, storni e incassi/pagamenti documentati fino al cut-off. Altrimenti ferma il confronto analitico.

## Documenti e cause

- L1 richiede reciprocità, tipo coerente, valuta e importo esatti, chiave documentale comune univoca. Preferisci ID SDI o ID condiviso verificato. Per numeri fattura o nota usa emittente, tipo, esercizio o anno documento, serie e numero integrale. Usa il riferimento del fornitore, non il protocollo interno dell’acquirente. Per regolamenti usa il documento di pagamento comune. Distingui la data documento dalle date di registrazione. Non applicare il limite bancario di 3 giorni al L1 documentale.
- L2 su scadenze frazionate, pagamenti cumulativi e allocazioni parziali richiede evidenza della relazione. Conserva documento padre, rata, originario, applicato e residuo. Non riusare l’intera fattura per ogni rata. Con residui diversi sullo stesso documento, mostra il ponte fattura → note → incassi → residuo sui due lati. Non chiudere per il solo fatto che il numero coincide. Un eventuale abbinamento parziale deve lasciare una quota aperta per la differenza.
- Cerca documenti emessi e ricevuti a cavallo del periodo, note di credito, pagamenti in viaggio, anticipi, errata società, sezionale, cambio o imputazione. Verifica con originale, esito SDI, partitario successivo, distinta, avviso di accredito o conferma reciproca. Distingui rettifica del singolo libro da eliminazione di consolidamento. Non generare automaticamente scritture speculari in entrambe le società.

## Caso di controllo fittizio

In [intercompany.json](intercompany.json) un debito di 900,00 € della controllante coincide col credito della controllata. Le righe di fattura e nota di credito si abbinano. Due fatture diverse di 100,00 € restano aperte, una per lato. Delta netto zero, esposizione da indagare 100,00 € per parte, esito parziale. Chiedi le due fatture e le registrazioni reciproche.
