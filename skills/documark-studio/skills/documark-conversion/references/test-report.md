# Verifica iniziale 1.0.0

Test con documenti sintetici creati appositamente, senza dati aziendali. Il test eseguibile `scripts/selftest.py` richiede i parser di requirements.txt e reportlab come dipendenza di test.

- 15 conversioni: PDF multipagina, DOCX, XLSX (formula e cache mancante, foglio nascosto), PPTX, CSV, TSV, JSON, XML, HTML (script escluso), Markdown, VTT, EML, PNG, ZIP, EPUB.
- ZIP con path traversal rifiutato, XML con DTD/entità esterna rifiutato.
- Segmentazione JSONL verificata tramite ricomposizione delle righe, provenienza e hash.
- Output già esistenti non sovrascritti.
- Test aggiuntivi: OCR Tesseract in inglese su PNG, testo riconosciuto "TEST 12345"; tabella PDF sintetica con saldo negativo.
- Nessun test audio svolto: modello faster-whisper non installato. XLS legacy, XLSM, altre estensioni immagine/audio/testo, PDF scansionati multipagina e OCR italiano non verificati in questa esecuzione. Le funzionalità web e descrizione immagini dipendono dagli strumenti del client e non sono state collaudate come integrazioni autonome.

I test verificano il comportamento atteso su dati sintetici, non garantiscono fedeltà su tutti i file reali. Eseguire il collaudo con documentazione rappresentativa prima di usare gli output per decisioni operative.
