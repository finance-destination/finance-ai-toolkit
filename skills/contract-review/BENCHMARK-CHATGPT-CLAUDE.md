# Benchmark comparativo Contract Review v1.0.0
28 dicembre 2026. Una prova per piattaforma, stesso caso sintetico SaaS e prompt; condizioni di accesso dichiarate dall'utente. Configurazioni differenti: GPT-6.2 Instant e Claude Sonnet 5.6 medio (denominazioni dichiarate). Nessuna inferenza statistica sulla superiorità dei modelli.
| Indicatore | ChatGPT | Claude |
|---|---|---|
| T01 accesso diretto | PASS | PASS |
| Quality gate | 10/10 con osservazioni | 10/10 con osservazioni |
| Sezioni | 15/15 | 15/15 |
| Primo anno EUR | 8000 | 8000 |
| Regime EUR | 6000 | 6000 |
| TCO 24 mesi EUR | 14000 | 14000 |
| Rinnovo EUR | 6000 | 6000 |
| TCO 36 mesi EUR | 20000 | 20000 |
| Media 24 mesi EUR | 583,33 | 583,33 |
| Media 36 mesi EUR | 555,56 | 555,56 |
| Scoring | 4.10 | 3.70 |
| Raccomandazione | Sospendere in attesa di documenti | Sospendere in attesa di documenti |

## Scoring ricalcolato
| Area | Peso % | ChatGPT | Claude | Delta ponderato |
|---|---:|---:|---:|---:|
| TCO | 20 | 3 | 3 | 0.00 |
| SLA | 20 | 5 | 4 | 0.20 |
| Responsabilità | 15 | 4 | 4 | 0.00 |
| Durata | 15 | 4 | 4 | 0.00 |
| Privacy | 10 | 4 | 4 | 0.00 |
| Exit | 10 | 5 | 4 | 0.10 |
| Dipendenza | 5 | 4 | 3 | 0.05 |
| Amministrazione | 5 | 4 | 3 | 0.05 |
| Totale | 100 | 4,10 | 3,70 | 0,40 |

## Osservazioni qualitative
ChatGPT: maggiore dettaglio operativo, email al fornitore, KPI, responsabilità e formule parametriche; distinzione esplicita tra costo nominale e impegno non cancellabile. Claude: maggiore sintesi e approfondimento Data Act (affermazioni normative non verificate). Entrambi identificano l'allegato mancante e qualificano l'analisi come provvisoria. Le formule statiche non attestano funzionamento dei widget.
## Miglioramenti proposti per v1.1
Rubriche di scoring per area; separare rischio accertato da incertezza documentale; indice di completezza; affidabilità per area; distinzione costo e impegno; modalità sintetica/analitica; formule TCO e scadenze; KPI. Nessuna modifica alla metodologia v1.0.0.
## Evidenze
[Evidenza ChatGPT](EVIDENZA-T01-CHATGPT.md) | [Evidenza Claude](EVIDENZA-T01-CLAUDE.md). Sintesi delle risposte integrali ricevute in chat. T01 esteso a entrambe le piattaforme, non un decimo UAT. Totale 7 PASS, 2 BLOCKED, 0 FAIL. Installazioni native non validate.
