# Contract Review v1.1.0

Finance Destination | Skill open source per la revisione gestionale dei contratti B2B.

Stato: istruzioni originali pubblicate; 7 test superati (inclusi test contestuali), 2 bloccati; installazione nativa da verificare. Non costituisce parere legale.

## Download permanente

[**Scarica Contract Review v1.1.0 (ZIP)**](https://github.com/finance-destination/finance-ai-toolkit/releases/download/contract-review-v1.1.0/contract-review-v1.1.0.zip) | [Pagina della pre-release](https://github.com/finance-destination/finance-ai-toolkit/releases/tag/contract-review-v1.1.0)

Pacchetto GPLv3 pubblicato il 31 dicembre 2026. Integrità verificata dal workflow; download anonimo e importazione nativa della v1.1.0 non ancora testati. La [release storica MIT v1.0.0](https://github.com/finance-destination/finance-ai-toolkit/releases/tag/contract-review-v1.0.0) resta disponibile; il suo download anonimo era stato confermato dall'utente il 28 dicembre 2026.

## 1. Utilizzo diretto in chat

Copia in una nuova chat con accesso web:

```text
Leggi integralmente https://raw.githubusercontent.com/finance-destination/finance-ai-toolkit/main/skills/contract-review/SKILL.md
Applica le istruzioni di Contract Review al contratto e agli allegati che ti fornirò. Se non riesci a leggere il file, chiedimi di allegarlo. Non inventare dati o clausole. Chiedimi di fornire i documenti.
```

[Apri le istruzioni](SKILL.md). Il link non installa automaticamente la skill.

## 2. Installazione ChatGPT

Scarica il [pacchetto ZIP permanente](https://github.com/finance-destination/finance-ai-toolkit/releases/download/contract-review-v1.1.0/contract-review-v1.1.0.zip). Se il tuo account supporta l'importazione di skill, usa il menu dedicato e il formato richiesto. In alternativa allega [SKILL.md](SKILL.md) a una chat o progetto. Importazione nativa non verificata.

## 3. Installazione Claude

Scarica il [pacchetto ZIP permanente](https://github.com/finance-destination/finance-ai-toolkit/releases/download/contract-review-v1.1.0/contract-review-v1.1.0.zip), contenente la cartella contract-review con SKILL.md. Se la funzione skill personalizzate è disponibile, usa il menu di caricamento dedicato. Importazione non verificata. Non è un plugin nativo pubblicato in un catalogo.

## Metodo

Controllo documentale, TCO, scenari base/stress/exit, scoring ponderato, red flag, negoziazione e scheda decisionale. Usa dati sintetici o anonimizzati.

## Validazione

[Protocollo UAT](PROTOCOLLO-TEST.md) | [Caso sintetico](CASO-APPLICATIVO.md). [Rapporto di validazione](RAPPORTO-VALIDAZIONE.md): 7 PASS, 2 BLOCKED, 0 FAIL. Il riepilogo include prove contestuali e T01 indipendente su entrambe le piattaforme.

[Build di validazione matematica](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/52296698355) | [Esecuzione di pubblicazione riuscita](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/52297701945) | [Evidenza T09](EVIDENZA-T09.md).

La seconda esecuzione di pubblicazione ha restituito un errore di tag duplicato perché la pre-release esisteva già; non ha annullato la prima pubblicazione.

[Licenza MIT storica](../../LICENSES/MIT.txt). Progetto indipendente da OpenAI e Anthropic.

## Test indipendente tramite link

T01 PASS su Claude (configurazione dichiarata: Sonnet 5.6 medio), 28 dicembre 2026. Lettura senza allegati e chat indipendente confermate dall'utente. [Evidenza e osservazioni](EVIDENZA-T01-CLAUDE.md). T01 PASS anche su ChatGPT GPT-6.2 Immediato, con chat indipendente e lettura senza allegati confermate dall'utente. [Evidenza ChatGPT](EVIDENZA-T01-CHATGPT.md) | [Benchmark comparativo](BENCHMARK-CHATGPT-CLAUDE.md). Installazioni native T02 e T03 ancora bloccate.

## Licenza corrente

GPL-3.0-only per le nuove revisioni originali. I pacchetti storici mantengono le condizioni MIT originarie. Vedi [LICENSING.md](../../LICENSING.md). [Licenza GPLv3](../../LICENSE). [Changelog](../../CHANGELOG.md).

## Build GPLv3 v1.1.0

[Workflow riuscito](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/52928140223). Integrità ZIP e controlli tecnici previsti superati. Nessun nuovo test nativo o download anonimo verificato. Migrazione di licenza, non aggiornamento funzionale.
