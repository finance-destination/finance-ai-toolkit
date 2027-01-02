# Revisione tecnica e metodologica v2.0.0

Data: 2 gennaio 2027. Revisione iniziale: 564806c9a113b84392672252c1c01bc698591f07. Analisi statica di SKILL.md, metodi, casi sintetici, modulo Python, test e builder. Non equivale a revisione professionale indipendente né a esecuzione UAT.

## Formule
| Controllo | Riscontro |
|---|---|
| Delta e crescita | A-B; percentuale ordinaria con B positivo e A non negativo; basi zero/negative e cambi segno distinti. |
| Margini | Punti percentuali e base aggregata; non media semplice. |
| PVM | 1400 → 1752, volume 280, mix 60, prezzo 12, residuo 0. Ordine sequenziale coerente. |
| FX | 90 → 88, locale +9, traduzione -11. Convenzione EUR/unità locale. |
| Budget flessibile | 700 → 780 → 750, attività +80, residuo vs flex -30; delta costo +50. |
| Consumi | 400 → 550, consumo +40, prezzo +110. |
| EAC | 132 + 15 = 147, vs budget 132: +15. |
| TTM | 143 vs 118, +25 (21,19%). |
| Capitale circolante e cash flow | Formule condizionate a basi coerenti, non implementate nel modulo. |

## Riscontri tecnici e interventi
- Il builder originale cercava le licenze solo nel checkout del repository; aggiunto fallback locale per ricostruire lo ZIP estratto. Corretto collegamento MIT nella politica di licenza impacchettata.
- Input malformati per finestre, EAC e PVM potevano produrre eccezioni non uniformi; aggiunti controlli di tipo e forma.
- Sei test aggiunti: input finestre, shape PVM, EAC ai due estremi, residuo PVM frazionario, denominatore negativo, discontinuità temporale. Totale 29.
- Decimal è soggetto alla precisione del contesto; residui frazionari non devono essere azzerati arbitrariamente. Il modulo non è un motore per precisione illimitata, ETL o calendari parziali.
- CI su Python 3.11/3.12/3.13: compilazione, suite da checkout e da ZIP, confronto licenze, manifest/CRC, ricostruzione byte-identica nello stesso ambiente, rifiuto sovrascrittura. Esito verificato: [CI PR](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/53316034333) e [CI push](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/53316027625) sul commit ad2bcfd4a376d7d21aed15dd33fe28fa38a07f47: 6/6 job, 348/348 esecuzioni dei 29 test, 6 ZIP con SHA-256 interno identico da7e61993e707a911268c131a5ab13e960f905b83d6ab2354518a7dcc00889b3. Hash riferito alle build precedenti agli aggiornamenti editoriali di rilascio; non al nuovo asset. FileExistsError atteso per anti-sovrascrittura; deprecazione Node 20 non bloccante.
- AI-01 RCS: evidenza esplorativa preesistente, non rieseguita né fonte PDF verificata in questa review; i ponti EBIT e utile sono ricostruzioni successive.

## Gate residui
Revisione metodologica umana, UAT formali U01-U26, test link/importazione separati, download anonimo e verifica diritti ancora aperti. Merge autorizzato dall'autore e completato: [PR #1](https://github.com/finance-destination/finance-ai-toolkit/pull/1), commit 8e885a4874c22179c9219ec78c79f896b1402aa5. Pubblicazione autorizzata come pre-release, non come versione integralmente validata. Mantenere v1.1.0 storica. Le verifiche di codice non dimostrano le prestazioni dei modelli.
