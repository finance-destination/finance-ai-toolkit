# Analisi scostamenti e performance v2.0.0

Skill Finance Destination per CFO, controller, commercialisti e consulenti. Revisione v2.0.0 integrata in main tramite PR #1, pubblicata in pre-release GPL-3.0-only. Il modulo matematico opzionale ha 29 test unitari sintetici superati su Python 3.11, 3.12 e 3.13, da sorgenti e ZIP estratto. Installazione personale ChatGPT verificata in un singolo ambiente; primo collaudo esplorativo AI documentato, UAT formale e revisione indipendente ancora da completare.

[Istruzioni CRAFT](SKILL.md) | [Metodi e formule](references/metodi.md) | [Caso dimostrativo](references/caso-applicativo.md) | [Protocollo UAT](references/casi-test.md) | [Collaudo AI-01 RCS](references/collaudo-ai-01-rcs-2026.md) | [Modulo Python](scripts/variance_core.py) | [Test automatici](tests/test_variance_core.py)

## Cosa cambia

La skill tratta scenari e periodi come dimensioni indipendenti. Copre Actual/Budget/Forecast/Target/Standard, confronti temporali (MTD, QTD, YTD, FY, MoM, QoQ, YoY, TTM/LTM, rolling N), revisioni di scenario, benchmark tra entità e riferimenti personalizzati, purché comparabili. Analizza flussi, saldi, rapporti, margini, KPI e, se supportati dai dati, effetti prezzo-volume-mix, valuta, budget flessibile, consumi e cassa. Distingue qualità dei dati, aritmetica, causa e decisione. Conserva residui, assunzioni e limiti.

Non genera automaticamente tutte le analisi da qualsiasi file. Per calendario parziale o non standard, driver granulari, consolidato, riconciliazioni contabili e fiscalità occorrono i dati e i criteri appropriati. Nessun target o driver viene inventato.

## Come usarla

1. Aprire [SKILL.md](SKILL.md) e fornire le istruzioni integralmente alla piattaforma scelta. Con modalità link usare i sorgenti della revisione esatta; se i file non sono leggibili, allegarli o incollarli. Per le analisi avanzate fornire anche i riferimenti necessari.
2. Fornire dati sintetici, adeguatamente anonimizzati o pubblici documentati e indicare obiettivo, benchmark, periodo, scenario/versione, valuta, unità e perimetro. Quando possibile fornire totali fonte, definizioni KPI, dettaglio prezzi/quantità, soglie e mapping.
3. Verificare quadrature, ipotesi, perimetri e output prima di ogni uso professionale.

Prompt essenziale (CRAFT): "Leggi e applica integralmente la skill Analisi scostamenti e performance ai dati allegati. Confronta [A] con [B] per [periodo e perimetro], verifica dati, calcoli e driver documentati, poi restituisci sintesi e azioni o controlli necessari per [destinatario], senza inventare dati."

Esempio: "Analizza Actual novembre 2026 vs novembre 2025 e Budget, YTD vs PY YTD, TTM vs PY TTM e EAC FY vs Budget; separa margini in punti percentuali, verifica finestre e riconciliazioni, identifica soltanto driver dimostrabili."

## Evidenza del comportamento AI

[AI-01 | RCS MediaGroup, 30 settembre 2026](references/collaudo-ai-01-rcs-2026.md), eseguito il 2 gennaio 2027 su ChatGPT: 7 controlli applicabili superati, 2 non testabili. Report esplorativo su dati pubblici, con fonte, formule, risultati, valutazione retrospettiva e limiti. Nessuna validazione generalizzata o indipendente; i 26 casi UAT formali restano da eseguire sistematicamente.

## Test locali (opzionali)

[Workflow CI dedicato](../../.github/workflows/analisi-scostamenti-ci.yml): Python 3.11, 3.12 e 3.13, test da sorgenti e ZIP estratto, ricostruzione e protezione da sovrascrittura. [CI Pull Request](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/53316034333) e [CI Push](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/53316027625) superate sulla revisione tecnica ad2bcfd. [Revisione tecnica e metodologica](references/review-v2.md).

Dalla directory della skill, Python 3.11+ (standard library):

```bash
python -m unittest discover -s tests -v
```

Questo testa le funzioni aritmetiche in [variance_core.py](scripts/variance_core.py), non la skill su ChatGPT/Claude. Il modulo non importa file né esegue analisi complete; opera su valori già validati e mesi interi. Per dataset complessi occorrono strumenti deterministici e controlli sorgente. Vedi [casi UAT](references/casi-test.md).

## Preparare uno ZIP dal repository (opzionale)

Dopo aver scaricato/clonato il repository e verificato i test, dalla directory della skill eseguire:

```bash
python scripts/build_package.py --out analisi-scostamenti-v2.0.0.zip
```

Lo script raccoglie i sorgenti, gli esempi, i test e gli avvisi di licenza, controlla il contenuto e rifiuta di sovrascrivere un archivio esistente. Non pubblica release né prova l'importazione nativa.

## Licenza e versioni

[Scarica ZIP v2.0.0](https://github.com/finance-destination/finance-ai-toolkit/releases/download/analisi-scostamenti-v2.0.0/analisi-scostamenti-v2.0.0.zip).

[Pagina pre-release v2.0.0](https://github.com/finance-destination/finance-ai-toolkit/releases/tag/analisi-scostamenti-v2.0.0). [Verifica tecnica CI](references/review-v2.md).

GPL-3.0-only per la revisione originale; concessioni MIT storiche preservate. [Politica licenze](../../LICENSING.md) | [Changelog](../../CHANGELOG.md). La nuova versione non deve sovrascrivere la release v1.1.0.

Archivio storico: [ZIP v1.1.0 (non v2.0.0)](https://github.com/finance-destination/finance-ai-toolkit/releases/download/analisi-scostamenti-v1.1.0/analisi-scostamenti-v1.1.0.zip) | [Pre-release v1.1.0](https://github.com/finance-destination/finance-ai-toolkit/releases/tag/analisi-scostamenti-v1.1.0). La v2.0.0 necessita ancora di revisione indipendente, completamento UAT, verifica del download pubblico e verifica di accesso/portabilità su altre piattaforme.
