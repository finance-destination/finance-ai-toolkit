# DocuMark Studio

Conversione fedele di documenti autorizzati in Markdown, con report qualità e segmentazione RAG opzionale. Autore: Pietro Santoro.

## Profili
- Fedele: testo, ordine, tabelle e riferimenti.
- Finance audit: controllo di importi, segni, date, unità, formule e provenienza.
- AI/RAG: Markdown fedele e segmenti JSONL opzionali.

## Stato
Archivio originale v1.0.0 ricevuto, 10 file. SHA-256: `71d886727b7f41c7460f59cafed16c735c21fdb8129cf1514aa7af7debafeb0b`.
Test locale selftest.py eseguito il 31 dicembre 2026: 15 conversioni sintetiche, rifiuto ZIP traversal e DTD XML, segmentazione RAG e conservazione output esistenti superati. OCR e audio non ritestati; installazioni native e accesso diretto da validare.

Pubblicazione del pacchetto in attesa di caricamento dell'archivio originale. La nuova distribuzione dovrà includere GPL-3.0-only e avvisi applicabili, secondo [LICENSING.md](../../LICENSING.md). Il pacchetto originale non contiene un file di licenza. Nessun audit indipendente dei diritti di terzi.

## Caso sintetico
Convertire un XLSX con importi negativi, formule e foglio nascosto in Markdown con profilo Finance audit. Verificare segni, formule originali, cache mancanti e copertura dei fogli; nessun ricalcolo.

## Protocollo di collaudo
Ripetere selftest.py con le dipendenze dichiarate e reportlab; verificare integrità ZIP, download pubblico, accesso alle istruzioni e installazione separata su ChatGPT e Claude. Confrontare output con documenti sintetici rappresentativi. Non dichiarare supporto nativo senza evidenze.
