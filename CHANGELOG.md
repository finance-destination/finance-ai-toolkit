# Changelog Finance Destination

## Analisi scostamenti e performance v2.0.0 | 2 gennaio 2027

- Nuova specifica CRAFT, con workflow di verifica e decision review per CFO, controller e commercialisti; scenari e periodi indipendenti (incl. YTD, TTM, rolling, FY/EAC, PY, revisioni di forecast, target e standard).
- Regole esplicite per natura delle metriche, confrontabilità dei periodi, basi zero/negative, punti percentuali, materialità, budget flessibile, PVM, FX e residui; fatti separati dalle ipotesi e azioni condizionate alle evidenze.
- Riferimenti, dataset sintetico multibenchmark, 23 test unitari del modulo Python opzionale passati localmente (Python 3.12) e 26 casi UAT specificati, ancora da eseguire sulle piattaforme.
- 2 gennaio 2027: installazione personale verificata su ChatGPT e [collaudo esplorativo AI-01 su RCS MediaGroup](skills/analisi-scostamenti/references/collaudo-ai-01-rcs-2026.md). Sette controlli applicabili superati nel report, due non testabili; revisione a posteriori, singola esecuzione non indipendente. Suite UAT formale ancora da completare.
- [Pre-release v2.0.0](https://github.com/finance-destination/finance-ai-toolkit/releases/tag/analisi-scostamenti-v2.0.0) pubblicata; v1.1.0 e precedenti restano archiviate. Validazione metodologica indipendente, accesso via link, portabilità e affidabilità generalizzata dei modelli da verificare. GPL-3.0-only.

- CI PR #1: 29 test distinti, 348 esecuzioni superate in due workflow su tre versioni Python, packaging riproducibile. Merge 8e885a4874c22179c9219ec78c79f896b1402aa5. Test e packaging ripetuti dal workflow di rilascio. [Review](skills/analisi-scostamenti/references/review-v2.md).

## v1.1.0 | 31 dicembre 2026

Migrazione di licenza, non aggiornamento funzionale. Nuove revisioni originali GPL-3.0-only; concessioni MIT storiche preservate. Branding escluso dalla nuova concessione nei limiti dei diritti detenuti. [Politica licenze](LICENSING.md).

| Skill | Release | ZIP |
|---|---|---|
| analisi-scostamenti | [v1.1.0](https://github.com/finance-destination/finance-ai-toolkit/releases/tag/analisi-scostamenti-v1.1.0) | [Download](https://github.com/finance-destination/finance-ai-toolkit/releases/download/analisi-scostamenti-v1.1.0/analisi-scostamenti-v1.1.0.zip) |
| bpmn-process-studio | [v1.1.0](https://github.com/finance-destination/finance-ai-toolkit/releases/tag/bpmn-process-studio-v1.1.0) | [Download](https://github.com/finance-destination/finance-ai-toolkit/releases/download/bpmn-process-studio-v1.1.0/bpmn-process-studio-v1.1.0.zip) |
| contract-review | [v1.1.0](https://github.com/finance-destination/finance-ai-toolkit/releases/tag/contract-review-v1.1.0) | [Download](https://github.com/finance-destination/finance-ai-toolkit/releases/download/contract-review-v1.1.0/contract-review-v1.1.0.zip) |
| riconciliatore-afc | [v1.1.0](https://github.com/finance-destination/finance-ai-toolkit/releases/tag/riconciliatore-afc-v1.1.0) | [Download](https://github.com/finance-destination/finance-ai-toolkit/releases/download/riconciliatore-afc-v1.1.0/riconciliatore-afc-v1.1.0.zip) |

### Evidenze tecniche

[Workflow 52928140223](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/52928140223) completato con successo. Test renderer BPMN e due esempi strict, due casi riconciliazione, asserzioni TCO e scoring Contract Review, integrità ZIP e inclusione GPL verificati dal workflow. Quattro pre-release create, senza sostituire quelle storiche. Analisi scostamenti resta prototipo. Nessun nuovo test nativo o download anonimo verificato; audit diritti di terzi aperto. Avviso deprecazione Node.js 20 non bloccante.

I pacchetti sono snapshot del commit 3ddd204026d77e9e8f6b8809f39f4e6b6319bb8a; gli aggiornamenti editoriali successivi dei README su main non modificano gli ZIP già pubblicati.
