# Contract Review v1.0

Finance Destination | Skill open source per la revisione gestionale dei contratti B2B.

Stato: istruzioni originali pubblicate; 6 test superati (inclusi test contestuali), 3 bloccati; installazione nativa da verificare. Non costituisce parere legale.

## 1. Utilizzo diretto in chat

Copia in una nuova chat con accesso web:

```text
Leggi integralmente https://raw.githubusercontent.com/finance-destination/finance-ai-toolkit/main/skills/contract-review/SKILL.md
Applica le istruzioni di Contract Review al contratto e agli allegati che ti fornirò. Se non riesci a leggere il file, chiedimi di allegarlo. Non inventare dati o clausole. Chiedimi di fornire i documenti.
```

[Apri le istruzioni](SKILL.md). Il link non installa automaticamente la skill.

## 2. Installazione ChatGPT

Scarica [SKILL.md](SKILL.md) oppure [i sorgenti del repository](https://github.com/finance-destination/finance-ai-toolkit/archive/refs/heads/main.zip). Estrai skills/contract-review e prepara un archivio ZIP della cartella con SKILL.md. Se il tuo account supporta l'importazione di skill, usa il menu dedicato e il formato richiesto. In alternativa allega SKILL.md a una chat o progetto. Importazione nativa non verificata.

## 3. Installazione Claude

Prepara lo ZIP della cartella contract-review contenente SKILL.md. Se la funzione skill personalizzate è disponibile, usa il menu di caricamento dedicato. Importazione non verificata. Non è un plugin nativo pubblicato in un catalogo.

## Metodo

Controllo documentale, TCO, scenari base/stress/exit, scoring ponderato, red flag, negoziazione e scheda decisionale. Usa dati sintetici o anonimizzati.

## Validazione

[Protocollo UAT](PROTOCOLLO-TEST.md) | [Caso sintetico](CASO-APPLICATIVO.md). [Rapporto di validazione](RAPPORTO-VALIDAZIONE.md): 6 PASS, 3 BLOCKED, 0 FAIL. Test contestuali non indipendenti.

[Scarica ZIP v1.0](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/52296698355/artifacts/18050557504): artifact verificato, login GitHub richiesto, scadenza 28 marzo 2027. Estrarre lo ZIP esterno per ottenere il pacchetto interno. [Build riuscita](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/52296698355): calcoli, integrità ZIP e presenza SKILL.md verificati. Non è una release permanente. [Evidenza T09](EVIDENZA-T09.md).

[Licenza MIT](../../LICENSE). Progetto indipendente da OpenAI e Anthropic.
