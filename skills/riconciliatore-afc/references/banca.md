# Percorso banca

Associa uno specifico conto bancario e valuta al mastro della società. Identifica banca, intestatario e conto con chiave mascherata. Verifica inizio e fine estratto, progressivi, saldi contabili, eventuali movimenti prenotati e continuità con la chiusura precedente. Non mescolare saldo disponibile, contabile e per valuta.

Usa come prospettiva la liquidità dell’impresa. Un incasso accresce il saldo, un pagamento lo riduce. Con convenzione bancaria classica un accredito in Avere dell’estratto corrisponde al Dare del mastro banca. Molti export espongono già segni aziendali. Riconduci ciascun export al verso verificato una volta sola. Interpreta separatamente il segno del saldo stampato, anche in caso di scoperto.

## Date e abbinamenti

- Usa data contabile su entrambi i lati salvo istruzione documentata. Conserva anche data operazione e valuta. Non sostituire la data per recuperare un match. Usa il calendario applicabile all’operazione, inclusi Paese, chiusure e giorni eccezionali. Conta i lavorativi dopo la data anteriore fino alla successiva inclusa. Stessa data = 0. Se manca il calendario non certificare intervalli diversi da zero. Chiedi quello applicabile e lascia aperte le coppie che ne dipendono.
- L1 richiede importo identico nella medesima valuta, verso economico coerente dopo verifica della specularità, TRN, CRO o ID comune affidabile identico per tipo e valore, unicità e distanza entro 3 lavorativi. ID interni di sistemi diversi non sono una chiave comune. Se più riferimenti confliggono, sospendi.
- L2 può comprendere un ritardo di 4–10 lavorativi, un riferimento incompleto con ulteriori prove o una distinta. Controlla distinta stipendi, flusso POS, lotto bonifici o incassi cumulativi. Se POS è al netto di commissioni, separa lordo, storni e costi solo quando il rendiconto li dimostra. Non nascondere la commissione nella tolleranza.
- Per transiti a cavallo di mese cerca il riscontro nell’estratto successivo. Usalo come evidenza senza includerlo nei movimenti del periodo. Un bonifico in transito già registrato non richiede una seconda contabilizzazione.

## Caso di controllo fittizio

In [banca.json](banca.json) l’estratto ha Dare nativo di 75.000,00 € e Avere di 100.430,50 €. Il mastro mostra Dare 100.430,50 € e Avere 74.985,00 €. Nella prospettiva dell’impresa, su 100.000,00 € iniziali, i saldi sono 125.430,50 € e 125.445,50 €. L1 copre 154.985,00 € di volume per lato. Due accrediti di 12.000,00 € e 8.430,50 € formano la proposta L2 di 20.430,50 €. L3 è un addebito di 15,00 €. Il delta lordo è −15,00 €. Solo nello scenario di una bozza Dare [CONTO ONERI BANCARI] / Avere [CONTO BANCA] per 15,00 € il delta diventa zero. Richiedi la contabile, le verifiche di competenza, la mappatura e l’approvazione della distinta. Esito attuale parziale.
