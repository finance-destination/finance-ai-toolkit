# Validazione grafica v1.0

Artifact 18005873012, run 52186359453, commit 44516a6048a2196e6b173c645843b36261c5c6f5.

Ispezionati i due SVG originali dell'artifact tramite conversione CairoSVG in PNG alle dimensioni native (1500x620 e 1200x560). Test unittest ripetuti localmente: 2 test, 3 scenari, OK.

- Acquisti: due lane, XOR, quattro task, due end event. Entrambi i rami raggiungono un esito; nessuna sovrapposizione visibile.
- Collaborazione: pool cliente black box, pool azienda, start message catch, end message throw, associazione dati; flussi inter-pool distinti dalle sequenze. Nessuna sovrapposizione visibile.

Esito: controllo visivo positivo per i due esempi alle dimensioni native. Non costituisce validazione XML, simulazione formale o certificazione OMG. Non verificata leggibilità su tutti i dispositivi né installazione nativa. Per distribuzione PNG preferire larghezza >=2800 px come da quality gate.
