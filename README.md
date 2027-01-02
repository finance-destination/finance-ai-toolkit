<p align="center"><img src="branding/github/copertina.svg" alt="Finance Destination: AI per il Finance" width="100%"></p>

# Finance Destination

L'intelligenza artificiale al servizio della funzione Finance delle PMI italiane.

Finance Destination è un progetto open source indipendente rivolto a CFO, controller, commercialisti e consulenti aziendali. L'obiettivo è condividere metodologie e strumenti AI riutilizzabili, documentati e verificabili.

## Catalogo

28 risorse in 11 aree tematiche: 5 pubblicate come pre-release GPL-3.0-only e 23 pianificate. Le categorie sono editoriali; le funzionalità delle risorse pianificate saranno confermate dopo l'acquisizione delle istruzioni originali.

[Roadmap di pubblicazione](ROADMAP.md) | [Changelog](CHANGELOG.md) | [Tutte le release](https://github.com/finance-destination/finance-ai-toolkit/releases)

### Download GPLv3

| Skill | ZIP | Stato |
|---|---|---|
| [Analisi scostamenti e performance](skills/analisi-scostamenti/README.md) | [v2.0.0](https://github.com/finance-destination/finance-ai-toolkit/releases/download/analisi-scostamenti-v2.0.0/analisi-scostamenti-v2.0.0.zip) / [v1.1.0 storico](https://github.com/finance-destination/finance-ai-toolkit/releases/download/analisi-scostamenti-v1.1.0/analisi-scostamenti-v1.1.0.zip) | Pre-release v2.0.0; 29 test unitari CI; UAT aperti |
| [BPMN Process Studio](skills/bpmn-process-studio/README.md) | [v1.1.0](https://github.com/finance-destination/finance-ai-toolkit/releases/download/bpmn-process-studio-v1.1.0/bpmn-process-studio-v1.1.0.zip) | Renderer testato |
| [Contract Review](skills/contract-review/README.md) | [v1.1.0](https://github.com/finance-destination/finance-ai-toolkit/releases/download/contract-review-v1.1.0/contract-review-v1.1.0.zip) | Test contestuali e link storici |
| [Riconciliatore AFC](skills/riconciliatore-afc/README.md) | [v1.1.0](https://github.com/finance-destination/finance-ai-toolkit/releases/download/riconciliatore-afc-v1.1.0/riconciliatore-afc-v1.1.0.zip) | Due esempi motore verificati |
| [DocuMark Studio](skills/documark-studio/README.md) | [v1.0.0](https://github.com/finance-destination/finance-ai-toolkit/releases/download/documark-studio-v1.0.0/documark-studio-v1.0.0-gpl.zip) | Motore testato |

Per le quattro skill v1.1.0: migrazione di licenza, non aggiornamento funzionale. Download anonimo dei nuovi ZIP e installazioni native da verificare.

### Tesoreria, Working Capital & Financial Risk

| Risorsa | Stato |
|---|---|
| [Riconciliatore AFC](skills/riconciliatore-afc/README.md) | v1.1.0; due esempi motore verificati; UAT da eseguire |
| Working Capital Advisor | Pianificata |
| Gestione Rischio Cambi | Pianificata |

### Credit Management & Counterparty Risk

| Risorsa | Stato |
|---|---|
| Credit Due Diligence | Pianificata |
| Export Risk Screening Clienti | Pianificata |

### Corporate Finance, M&A & Strategia

| Risorsa | Stato |
|---|---|
| Valutazione d'Azienda PMI | Pianificata |
| Due Diligence Acquisizioni M&A | Pianificata |
| Business Model Canvas | Pianificata |

### Controlling & Performance Management

| Risorsa | Stato |
|---|---|
| Advisor Controller Industriale | Pianificata |
| Dashboard Finanziaria | Pianificata |
| [Analisi scostamenti e performance](skills/analisi-scostamenti/README.md) | v2.0.0 pre-release; 29 test unitari CI; [primo collaudo esplorativo AI-01 (RCS)](skills/analisi-scostamenti/references/collaudo-ai-01-rcs-2026.md); UAT formale da completare |

### Business Intelligence, ERP & Data Analytics

| Risorsa | Stato |
|---|---|
| Consulente Excel | Pianificata |
| Assistente Dynamics 365 Business Central | Pianificata |
| Consulente Interattivo Power BI (DAX) | Pianificata |
| BI UX Optimizer | Pianificata |

### Management Reporting & Data Communication

| Risorsa | Stato |
|---|---|
| Consulente Data Storytelling | Pianificata |
| Presentazioni IBCS | Pianificata |

### Governance, Processi & Compliance

| Risorsa | Stato |
|---|---|
| Procedure Aziendali (SOP) | Pianificata |
| [Contract Review](skills/contract-review/README.md) | v1.1.0; link ChatGPT e Claude validati su conferma utente; importazione nativa da verificare |
| Privacy Expert GDPR | Pianificata |
| [BPMN Process Studio](skills/bpmn-process-studio/README.md) | v1.1.0; renderer testato; portabilità da verificare |

### International Trade & Customs Compliance

| Risorsa | Stato |
|---|---|
| Advisor Dogana & Classificazione | Pianificata |
| Consulente CBAM | Pianificata |

### Sustainability & Finanza Agevolata

| Risorsa | Stato |
|---|---|
| Consulente PPWR | Pianificata |
| Advisor Finanza Agevolata | Pianificata |

### AI Productivity & Knowledge Management

| Risorsa | Stato |
|---|---|
| [DocuMark Studio](skills/documark-studio/README.md) | v1.0.0; motore testato; UAT da eseguire |
| Fact-checker Pro | Pianificata |

### Fiscalità d'impresa

| Risorsa | Stato |
|---|---|
| Consulente Fiscale CFO Italia | Pianificata; sorgente da acquisire |

### Backlog storico da consolidare

Le seguenti quattro proposte del catalogo precedente restano da valutare, fuori dal conteggio delle 28 risorse, per evitare duplicazioni:

- Analisi di bilancio e riclassificazione
- Cash flow forecast a 13 settimane
- Marginalità e reporting direzionale
- Capitale circolante e adeguati assetti

## Come iniziare

Consulta la [guida all'utilizzo](documentazione/guida-utilizzo.md) e il [caso dimostrativo](esempi/analisi-scostamenti.md). Le skill sono istruzioni strutturate; consultare lo stato di compatibilità di ciascuna risorsa. Contract Review è stato testato tramite link su entrambe le piattaforme; l'installazione nativa resta da validare. Non sono ancora disponibili plugin installabili.

## Metodo e qualità

Ogni strumento deve documentare input, formule, convenzioni di segno, quadrature, limiti e controlli. Consulta gli [standard metodologici](documentazione/standard-metodologici.md).

Usare dati sintetici, adeguatamente anonimizzati o dati pubblici documentati, senza redistribuire materiali non autorizzati. Gli output richiedono revisione professionale prima dell'uso decisionale.

## Contribuire

Leggi [CONTRIBUTING.md](CONTRIBUTING.md). Il progetto è in fase iniziale.

## Licenza e indipendenza

[GPL-3.0-only](LICENSE) per le nuove revisioni. Le versioni storiche MIT conservano i diritti originari. [Politica delle licenze](LICENSING.md). Progetto indipendente, non affiliato a OpenAI o Anthropic.

## Identità visiva

Consulta il [Brand Kit v1.1](branding/README.md) per logo, palette e risorse GitHub e LinkedIn.

## Autore e contatti

Pietro Santoro, Finance & Controlling Manager, è il fondatore e maintainer di Finance Destination, progetto ideato e sviluppato con il supporto dell'intelligenza artificiale. Il progetto è dedicato all'applicazione dell'AI al controllo di gestione e ai processi amministrativi e finanziari delle PMI italiane.

[Pietro Santoro su LinkedIn](https://www.linkedin.com/in/pisantoro/) per aggiornamenti sul progetto, nuove skill e approfondimenti dedicati alla funzione Finance.
