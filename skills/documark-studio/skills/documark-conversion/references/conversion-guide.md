# Manuale tecnico, DocuMark Studio 1.0.0

## Installazione locale facoltativa

Python 3.10+; non è richiesta una connessione internet per convertire file locali una volta installate le dipendenze. Non viene distribuito codice di MarkItDown. L'engine è scritto per questo plugin e usa parser Python dedicati. Dipendenze opzionali installabili dall'utente in un ambiente virtuale.

```sh
python -m venv .venv
# attivare .venv secondo il proprio sistema operativo
pip install -r requirements.txt
python scripts/convert.py documento.pdf budget.xlsx -o output
```

Per OCR installare separatamente Tesseract e le lingue necessarie. Verificare con `tesseract --list-langs`. Per audio installare `faster-whisper` e fornire una directory modello già presente e compatibile; acquisizione e installazione del modello non sono svolte dallo script. Non usare audio esterno protetto.

## Matrice effettiva

| Formato | Supporto motore | Note |
|---|---|---|
| PDF | pdfplumber, pagine, testo, tabelle | geometria tabelle indicativa; OCR opzionale per pagine senza testo |
| DOCX | python-docx | paragrafi, stili titolo, elenchi, tabelle, link, header/footer prima sezione |
| XLSX/XLSM | openpyxl | schede, indirizzi riga/colonna, formule + cache; macro mai eseguite |
| XLS | xlrd | valori memorizzati, date, non formule |
| PPTX | python-pptx | slide, gruppi, testo, tabelle, note opzionali; grafici segnalati |
| CSV/TSV | csv | delimitatore rilevato o specificato, prima riga intestazione |
| JSON/XML | standard library | mantiene testo originale in blocco di codice; valida sintassi; XML con DTD/ENTITY rifiutato |
| HTML | lxml | titoli, testo, liste, link, tabelle; non esegue script o richiama risorse |
| EPUB | zipfile + lxml | ordine di lettura dal manifest/spine; niente DRM |
| TXT/MD/LOG/RST/SRT/VTT | standard library | testo UTF-8/UTF-16 con BOM/Windows-1252; fallback segnalato |
| ZIP | zipfile | contenuti separati nel Markdown, controllo percorsi e limiti cumulativi, nessuna estrazione su percorsi dell'archivio |
| EML | email | campi principali, corpo, inventario allegati |
| Immagini | Pillow + Tesseract facoltativo | dimensioni, EXIF selezionato, OCR su richiesta; descrizioni da strumenti visivi separati |
| Audio parlato | faster-whisper facoltativo | modello locale richiesto, timestamp, nessun download/servizio cloud dal motore |
| URL, YouTube | workflow assistito | recupero autorizzato via strumenti di navigazione/trascrizioni consentite; engine non effettua richieste remote |
| DOC/PPT/MSG, video | non supportati direttamente | richiedere conversione autorizzata, esportazione o strumenti nativi; non simulare supporto |

## Parametri

- `-o DIR` obbligatorio. Directory output dedicata, nomi numerati univoci.
- `--excel both|formulas|values`: default both, senza ricalcolo. I valori sono cache, non sempre aggiornati.
- `--ocr --ocr-lang ita+eng`: OCR locale. Non applica automaticamente OCR alle immagini incorporate nei documenti che contengono già testo.
- `--no-pdf-tables`: conserva solo il testo PDF se la ricostruzione geometrica è inadatta.
- `--notes`: include note relatore PowerPoint.
- `--csv-header absent`: conserva tutte le righe come dati sotto intestazioni tecniche (default: present).
- `--delimiter ';'`: forza delimitatore CSV.
- `--max-pages N`: limite pagine/slide/EPUB (1–400), troncamento segnalato.
- `--audio-model DIR --audio-language it`: modello locale per parlato, richiede faster-whisper.
- `python scripts/chunk.py FILE.md FILE.quality.json -o chunks.jsonl --max-chars 3500`: segmentazione semplice, senza embedding.

## Output e sicurezza

Per ogni file, output Markdown se estrazione utile e report JSON con fonte, SHA-256 ove leggibile, stato, statistiche e avvisi. Summary JSON per batch. Exit code 2 in presenza di fallimenti o format non supportati; tutte le fonti tentate. Non riscrive output esistenti. Non inviare URL allo script. Limiti: 100 MiB per file, 300 MiB espansi cumulativi per sorgente, 2.500 membri complessivi, 2 livelli ZIP, 250.000 celle, 400 pagine/slide, 50 milioni pixel. Il motore non risolve entità XML o richiama URL, non esegue macro. I limiti sono protezioni di base, non un sandbox di sicurezza completo: in servizi multiutente applicare isolamento, limiti CPU/memoria/tempo e validazione esterna. Non pubblicare documenti convertiti senza autorizzazione. Metadati GPS esclusi. Evitare di renderizzare Markdown non fidato come HTML attivo.

## Profili

Fedele: output primario, nessuna sintesi. Finance audit: verifica agente, confronto numeri e posizioni, annotazioni separate dal contenuto. RAG: segmenti JSONL aggiuntivi, origine verificabile, testo non riscritto. Per file con cifre, formule o layout importanti mantenere in parallelo l'originale: Markdown non è un sostituto dell'Excel/PDF originale.
