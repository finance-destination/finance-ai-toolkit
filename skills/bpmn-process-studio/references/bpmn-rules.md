# Reference: BPMN 2.0.2
Fonte primaria: OMG, Business Process Model and Notation 2.0.2, formal/2013-12-09, dicembre 2013, https://www.omg.org/spec/BPMN/2.0.2/ . Riferimenti principali: Cap. 7 (overview e tabelle di notazione), 8 (elementi comuni), 9 (collaborazione), 10 (processo), 12 (BPMN DI). Queste sono istruzioni operative originali derivate dalla specifica, non una riproduzione integrale né una certificazione.

| Elemento | Notazione | Uso |
|---|---|---|
| Start event | cerchio bordo sottile | evento che avvia il processo; nessun sequence flow in entrata |
| Intermediate event | cerchio doppio bordo sottile | evento lungo il flusso; catch o throw indicati dal marker |
| End event | cerchio bordo spesso | esito di un percorso; nessun sequence flow in uscita |
| Task | rettangolo con angoli arrotondati | attività atomica; nome verbo + oggetto |
| Subprocess collassato | attività arrotondata con più in un quadratino al centro in basso | dettaglio in un diagramma separato; non confondere con call activity, bordo spesso |
| Gateway esclusivo | rombo con X (marker facoltativo nello standard; qui sempre esplicito) | un ramo condizionale; convergenza di alternative |
| Gateway inclusivo | rombo con cerchio | uno o più rami secondo condizioni; sincronizzazione inclusiva dei rami attivati |
| Gateway parallelo | rombo con + | tutti i rami partono; join attende i flussi in ingresso; non apporre condizioni |
| Event-based gateway | rombo con doppio cerchio e pentagono | scelta in base al primo evento ricevuto; destinazioni ammesse (eventi intermedi catch o receive task); verificare requisiti §10.6 |
| Boundary event | cerchio doppio bordo attaccato all'attività | eccezione di evento, interrupting (contorno continuo) o non-interrupting (tratteggiato) quando consentito; non trattare come normale gateway |
| Pool | area rettangolare con partecipante | processo di un partecipante; white box (dettagli) o black box (nessun dettaglio) |
| Lane | partizione di pool | organizza responsabilità all'interno di un partecipante |
| Sequence flow | linea continua, punta piena | flusso di controllo tra flow nodes nello stesso processo; può cambiare lane ma non passare tra pool/scope di subprocess |
| Message flow | linea tratteggiata, piccolo cerchio vuoto alla sorgente, punta aperta al target | comunicazione tra partecipanti/pool distinti; da/verso pool o oggetti consentiti; non gateway, non lane, non nello stesso pool |
| Association | linea tratteggiata a punti | collega artefatti/annotazioni, non indica ordine di esecuzione |
| Data association | linea a punti con punta aperta | input/output, non flusso di controllo; con dati e attività/eventi consentiti |
| Data object | documento con angolo ripiegato | dati/documenti prodotti o utilizzati, non attività |
| Data store | cilindro | informazione persistente oltre l'istanza del processo |
| Text annotation | parentesi quadra aperta verso destra | chiarimento, fonte, ipotesi; non altera il flusso |

## Scelte logiche
- Se tutte le alternative sono obbligatorie usa AND, altrimenti valuta XOR o OR. Una verifica con rami conforme/non conforme è tipicamente XOR, non decisione parallela.
- Distingui un gateway di apertura e uno di chiusura quando serve esplicitare la ricomposizione. Non chiudere XOR con AND. Non introdurre join in grado di attendere un token che non può arrivare. Un percorso parallelo può avere end distinti se coerente con la semantica di processo. Un OR join non equivale a un semplice merge.
- Nomina le condizioni in uscite XOR/OR. Se presente, un solo default flow per sorgente, con marker diagonale, attivato quando non si applicano le altre condizioni; non inventare un default. Valida esaustività e mutua esclusività XOR in base ai dati disponibili, segnalando ciò che non è verificabile.
- Non confondere approvazione (task) con esito approvato? (gateway). Per esito negativo, mostra correzione/reinvio, rifiuto finale o escalation soltanto se documentata.
- Una scadenza reale può essere un timer; un dato mancante non equivale automaticamente a timeout. Messaggio catch (busta vuota), throw (busta piena). Gli start event ordinari non hanno entrate sequence, gli end non hanno uscite sequence; eventi boundary fanno eccezione alla raggiungibilità diretta tramite sequence perché agganciati al task.
- Evita di modellare un software passivo come partecipante. Se esegue attività autonome, scegli task service nel pool/lane appropriato. Un invio o ricezione tra reparti della stessa azienda è normalmente sequence flow tra lane e non message flow; se rappresenti partecipanti/processi autonomi distinti, usa pool separati.
- Artefatti e documenti non possono sostituire i flow nodes. Mantieni i documenti vicino alle attività, collegati con association o data association.
- Per modellazione eseguibile o costrutti avanzati verifica la specifica formale e il validatore BPMN per il sottoinsieme usato; un disegno corretto visivamente non è automaticamente eseguibile.
