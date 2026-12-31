---
license: GPL-3.0-only
name: analisi-scostamenti
description: Analizza scostamenti Actual rispetto a Budget o Forecast con quadrature e commenti direzionali.
---

# Analisi degli scostamenti

Stato: prototipo, non ancora testato sulle piattaforme.

## Input
Actual, Budget o Forecast, periodo, valuta, unità, perimetro, mappatura delle voci e convenzione di segno. Richiedere chiarimenti per input essenziali mancanti.

## Procedura
1. Verificare duplicati, completezza, perimetro e quadratura con i totali fonte.
2. Normalizzare ricavi e costi come importi positivi, distinguendo la natura delle voci.
3. Calcolare delta = Actual - Budget; delta percentuale = delta / valore assoluto del Budget × 100. Se Budget è zero, indicare N/D.
4. Per ricavi, delta positivo è favorevole; per costi, delta positivo è sfavorevole. Per altre voci definire la regola esplicitamente.
5. Calcolare impatto sul risultato: delta ricavi meno delta costi. Riconciliare con la differenza di risultato. Non sommare subtotali e dettagli.
6. Ordinare per materialità assoluta e commentare solo driver documentati; distinguere ipotesi da fatti.

## Output
Sintesi, tabella Actual/Budget/delta/delta percentuale/impatto, quadrature, anomalie, domande aperte e azioni proposte. Non inventare dati. Richiedere revisione professionale.
