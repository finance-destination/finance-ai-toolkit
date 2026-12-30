# Motore di controllo locale

Usa Python 3.10+ senza dipendenze esterne. Dalla directory della skill esegui, con un percorso di uscita nuovo e autorizzato per ciascun perimetro, il comando seguente.

```text
python -B scripts/riconcilia.py input-normalizzato.json esito.json
```

Per prove ripetibili sostituisci l’input con [banca.json](banca.json) o [intercompany.json](intercompany.json). Sono esempi fittizi completi del tracciato. Il motore non importa i file gestionali. Costruisci tu il JSON dalle fonti e conserva a parte la mappa agli originali. Verifica prima di eseguirlo che ogni riga appartenga al perimetro, che i riferimenti siano compatibili, che i saldi di controllo provengano dai documenti e che il verso sia corretto. Il motore accetta EUR in centesimi. Per altre valute, calendari non standard, soglie personalizzate o allocazioni complesse esegui un calcolo dedicato verificabile, applicando le stesse invarianti.

## Tracciato JSON

- Radice con `modo` banca o intercompany, `base` flussi o aperte (quest’ultima solo intercompany), `perimetro` univoco descrittivo, `valuta` EUR, `dal` per flussi e `al` per entrambe le basi. Date ISO AAAA-MM-GG. Includi per la banca `calendario` con `fonte`, `festivi` come lista anche se vuota confermata ed eventuali `aperture` straordinarie. Settimana di base lun–ven. Senza calendario sono confrontabili in banca solo date identiche.
- Oggetti `A` e `B` con `nome`, `fattore` 1 o −1, `inizio` per flussi, `fine` e `righe`. Esprimi **tutti** i saldi e gli importi in centesimi interi secondo Dare positivo, Avere negativo nel libro nativo. Il fattore moltiplica questi valori per ottenere il verso comune. Per un estratto che stampa disponibilità positiva ma usa Avere per gli accrediti converti il saldo positivo in saldo nativo negativo prima di applicare −1. Per le aperte ometti inizio. Le righe rappresentano residui, non importi facciali.
- Ogni riga richiede `pos` (posizione fisica univoca come Foglio!42), `data` di registrazione o data documentale per aperte, `cent`, `tipo` economico comune, ad esempio FT, NC, INCASSO. Mantieni `id` originario, `rif` comune forte normalizzato con prefisso tipo, `testo` causale normalizzata, `parte` codice verificato comune, `lotto` solo se una distinta o un documento padre collega realmente le righe. Lascia vuoti i testi mancanti. Per un lotto con beneficiari diversi usa il riferimento della distinta e controlla i beneficiari nel dettaglio. Evita riferimenti generici, troncati e generati. Per una chiave non affidabile lascia vuoto rif, preserva l’originale nella mappa.
- Se coesistono più riferimenti, controlla tutti quelli confrontabili. Seleziona il più discriminante condiviso. Inserisci il motivo in `blocco` per quarantena della riga in caso di conflitto, duplicato sospetto, evidenza incerta o anomalia. Conserva la riga nei totali. Valuta e perimetro di riga, se omessi, devono essere stati controllati prima e sono ereditati dalla radice. Per importi, date o saldi illeggibili ferma il perimetro.
- Il risultato in centesimi contiene quadrature, avvisi, registro match, alternative escluse, sospesi e ponte. Codice 2 per input non valido, output già esistente o quadratura fallita. In quest’ultimo caso il file riporta il blocco e gli scarti. Non riutilizzare esiti di esecuzioni precedenti. Il codice 0 indica calcolo eseguito. Completa con revisione documentale, classificazione, azioni, eventuali bozze e fascicolo. Non presentare il JSON come rapporto finale.

Per le aperte, `residui_dare` e `residui_avere` rappresentano esclusivamente la composizione del saldo alla data di riferimento. Non sono i movimenti del periodo. Controlla sempre `proposte_da_approvare` e `scarti_da_verificare` anche con `sospesi` vuoto. Riporta ogni scarto in sezione 3 col suo ID match. `volume_scarti` misura gli scarti in valore assoluto, `scarti_match` la loro somma algebrica già inclusa nel ponte.

## Criteri L2

Soglie operative predefinite, modificabili se l’utente lo richiede. Per la banca usa giorni lavorativi, per L2 intercompany giorni di calendario salvo policy diversa. Per il documento esatto L1 intercompany la distanza è informativa. Per i gruppi considera il massimo scarto fra riga singola e componenti. Oltre 10 giorni lascia aperto e ricerca conferma. Non azzerare differenze entro soglia.

| Evidenza compatibile e non contesa | Punteggio | Motivazione |
|---|---:|---|
| Riferimento univoco, importo esatto, ritardo bancario 4–10 | 0,95 | Chiave e valore coincidono, serve spiegare il ritardo |
| Lotto attestato N:1 o 1:N, somma esatta | 0,92 | La distinta collega le righe, serve verificare la composizione |
| Riferimento univoco, scarto da 0,01 a 0,05 € | 0,85 | Possibile arrotondamento da dimostrare |
| Lotto attestato con stesso scarto massimo | 0,82 | Composizione e differenza da provare |
| Parte verificata, stesso tipo e valore, almeno un riferimento assente, testo simile almeno all’80% | 0,75 | Indizi indiretti, richiedere documento o contabile |

Il motore usa il rapporto lessicale di SequenceMatcher sui testi senza distinzione di maiuscole. È un filtro per candidati. Verifica separatamente che il significato di causale o ragione sociale sia coerente. Se usi una metrica semantica autorizzata documenta metodo e punteggio almeno 80%. Non attribuire una percentuale semantica inventata. Elimina dai candidati quelli generici o contraddittori e ricalcola con blocco motivato. Non basta la somiglianza da sola.

Il motore cerca solo lotti interi identificati, non N:M né combinazioni libere. Per chiavi ripetute o più di 100 controparti candidate per riga nella ricerca testuale, esamina gli avvisi, i gruppi e gli eventuali abbinamenti alternativi. Se un lotto è parzialmente assorbito in L1 verifica manualmente la distinta residua. Se manca un ID lotto cerca una distinta con evidenza documentale, delimita per controparte, data, valuta e verso, documenta le somme e confronta le combinazioni concorrenti prima di formulare eventuali proposte. Non inventare un lotto da una somma coincidente. Riconcilia i totali dopo ogni modifica.
