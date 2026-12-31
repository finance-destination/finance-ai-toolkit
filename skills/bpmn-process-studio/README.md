# BPMN Process Studio v1.1.0

**Finance Destination | Skill open source per la modellazione dei processi aziendali**

Trasforma procedure, checklist e descrizioni operative in modelli BPMN descrittivi. Adatta a CFO, controller, commercialisti e responsabili di processo.

[Prova in chat](#1-utilizzo-diretto-in-chat) · [ChatGPT](#2-installazione-su-chatgpt) · [Claude](#3-installazione-su-claude) · [Stato della validazione](#stato-della-validazione)

## 1. Utilizzo diretto in chat

Non richiede installazione nativa. Copia il seguente prompt in una nuova chat AI con accesso al web:

```text
Utilizza BPMN Process Studio di Finance Destination.
Leggi integralmente le istruzioni:
https://raw.githubusercontent.com/finance-destination/finance-ai-toolkit/main/skills/bpmn-process-studio/SKILL.md
Consulta anche i riferimenti e lo script nella cartella:
https://github.com/finance-destination/finance-ai-toolkit/tree/main/skills/bpmn-process-studio
Verifica quali file riesci effettivamente a leggere. Se non puoi accedere
a una risorsa, chiedimi di allegarla. Non inventare passaggi o responsabilità.
Applica la metodologia alla procedura che ti fornirò. Usa il renderer Python
se disponibile; dichiara eventuali limiti di esecuzione e validazione.
Chiedimi ora di fornire la procedura.
```

[Apri SKILL.md](SKILL.md). Se l'accesso web non funziona, scarica i sorgenti e allega istruzioni, riferimenti e script oppure incolla le istruzioni. Il link non installa né attiva automaticamente una skill. Modalità da testare in una chat indipendente.

## Download del pacchetto

[Scarica ZIP v1.1.0 GPLv3](https://github.com/finance-destination/finance-ai-toolkit/releases/download/bpmn-process-studio-v1.1.0/bpmn-process-studio-v1.1.0.zip) | [Pre-release](https://github.com/finance-destination/finance-ai-toolkit/releases/tag/bpmn-process-studio-v1.1.0). Pacchetto permanente con i due SVG generati dal workflow; download anonimo e importazione nativa non verificati.

[Artifact storico v1.0 MIT](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/52186359453/artifacts/18005873012), soggetto a scadenza e login.

Alternativa pubblica: [scarica i sorgenti del repository](https://github.com/finance-destination/finance-ai-toolkit/archive/refs/heads/main.zip), estrai la cartella skills/bpmn-process-studio e comprimila mantenendo bpmn-process-studio/SKILL.md. Questo archivio segue main, non è la build immutabile testata. Controlla il codice prima di installarlo.

## 2. Installazione su ChatGPT

Secondo la [guida ufficiale OpenAI](https://help.openai.com/it-it/articles/20001066-skills-in-chatgpt), le skill native sono disponibili per utenti idonei Business, Enterprise, Healthcare ed Edu, secondo configurazione e disponibilità.

1. Scarica il pacchetto.
2. Apri Plugin > Skills (o Competenze) > Aggiungi > Carica dal computer.
3. Seleziona il pacchetto nel formato accettato dall'interfaccia e attendi la scansione.
4. Se l'importazione riesce, apri una nuova chat e chiedi di applicare BPMN Process Studio.

Se il menu non è disponibile, usa la modalità 1 o le istruzioni di un progetto con i file allegati. Non equivale a installazione nativa. Importazione di questo specifico pacchetto non ancora verificata.

## 3. Installazione su Claude

Secondo la [guida ufficiale Anthropic](https://support.claude.com/en/articles/12512180-use-skills-in-claude), abilita l'esecuzione di codice e la creazione di file, se disponibili.

1. Scarica lo ZIP v1.1.0 della skill.
2. Apri Plugin > Add > Upload plugin (oppure Customize > Skills > Create skill > Upload a skill, se presente).
3. Carica lo ZIP contenente la cartella bpmn-process-studio con SKILL.md e risorse.
4. Abilita la skill e apri una nuova chat.

Disponibilità soggetta a piano e impostazioni. Importazione di questo specifico pacchetto non ancora verificata.

## Primo esempio

Il richiedente compila una richiesta di acquisto. Il responsabile la valuta. Se approva, conferma l'approvazione; altrimenti comunica il rifiuto. Genera un diagramma BPMN con due corsie, un gateway XOR e due esiti. Non introdurre soglie non dichiarate.

[Approfondisci il caso](CASO-APPLICATIVO.md) · [Modello JSON](examples/approvazione-acquisto.json).

## Stato della validazione

| Funzionalità | Stato |
|---|---|
| Renderer Python | Testato: 2 unittest, 3 scenari superati |
| Due esempi SVG | Rendering strict senza errori o warning |
| Verifica visiva esempi | Da confermare con evidenze visive indipendenti |
| Utilizzo tramite link in chat indipendente | Da testare |
| Installazione nativa ChatGPT | Da testare |
| Installazione nativa Claude | Da testare |
| BPMN XML importabile | Non validato |
| Release ZIP permanente | v1.1.0 pubblicata |

[Test e log](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/52186359453) · [Validazione grafica](VALIDAZIONE-GRAFICA.md) · [Protocollo UAT](PROTOCOLLO-TEST-PIATTAFORME.md).

## Esecuzione locale

Python 3.9+; Inkscape facoltativo per PNG/PDF. Dalla cartella della skill:

```sh
python scripts/render_bpmn.py examples/approvazione-acquisto.json --out acquisto.svg --strict
python scripts/render_bpmn.py examples/collaborazione.json --out collaborazione.svg --strict
python -m unittest discover -s tests -v
```

BPMN descrittivo, non certificazione OMG. Usa dati sintetici o anonimizzati. [Licenza MIT storica](../../LICENSES/MIT.txt). Progetto indipendente da OpenAI e Anthropic.

## Licenza corrente

GPL-3.0-only per le nuove revisioni originali. I pacchetti storici mantengono le condizioni MIT originarie. Vedi [LICENSING.md](../../LICENSING.md). [Licenza GPLv3](../../LICENSE). [Changelog](../../CHANGELOG.md).

## Build GPLv3 v1.1.0

[Workflow riuscito](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/52928140223). Integrità ZIP e controlli tecnici previsti superati. Nessun nuovo test nativo o download anonimo verificato. Migrazione di licenza, non aggiornamento funzionale.
