# BPMN Process Studio v1.0

Skill per modellare procedure aziendali in BPMN descrittivo. Versione v1.0: renderer validato tramite GitHub Actions; installazione nativa sulle piattaforme ancora da verificare.

## Installazione
Scaricare la cartella completa, mantenendo SKILL.md, references, examples e scripts. Per Claude, se la funzione Skills personalizzate è disponibile nel proprio account, caricare uno ZIP contenente la cartella bpmn-process-studio con SKILL.md alla radice della cartella. Per ChatGPT, se l'interfaccia offre importazione di skill, seguire il formato richiesto dall'interfaccia; altrimenti usare SKILL.md come istruzioni di progetto e allegare riferimenti e script. La modalità manuale non equivale a installazione nativa. Disponibilità e compatibilità non verificate sui singoli piani.

## Esecuzione locale
Python 3.9+; Inkscape facoltativo per PNG/PDF.
```sh
python scripts/render_bpmn.py examples/approvazione-acquisto.json --out acquisto.svg --strict
python scripts/render_bpmn.py examples/collaborazione.json --out collaborazione.svg --strict
```

## Caso aziendale sintetico
[Approvazione acquisto](CASO-APPLICATIVO.md). Nessun dato aziendale reale.
## Test
`python -m unittest discover -s tests -v` dalla cartella della skill. I test verificano il renderer, non la conformità completa BPMN né l'installazione su piattaforma.

## Download v1.0

[Pacchetto ZIP (artifact GitHub Actions)](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/52186359453/artifacts/18005873012). Accesso GitHub richiesto; scadenza 27 marzo 2027. Estrarre lo ZIP esterno per ottenere il pacchetto della skill. Include i due SVG generati.

[Test e log](https://github.com/finance-destination/finance-ai-toolkit/actions/runs/52186359453): 2 test unittest superati (3 scenari), due rendering strict senza errori o warning. Verifica visiva dei due esempi completata; test nativi ChatGPT/Claude non eseguiti. Artifact temporaneo, non GitHub Release ufficiale.

## Accettazione

[Validazione grafica](VALIDAZIONE-GRAFICA.md) | [Protocollo test piattaforme](PROTOCOLLO-TEST-PIATTAFORME.md)
