# Generatore grafico e modello JSON
Il renderer locale incluso è autonomo (Python 3.9+ con libreria standard), produce SVG deterministico; per PNG/PDF richiede Inkscape CLI. Il renderer è pensato per il sottoinsieme descrittivo: start/intermediate/end, task, subprocess collassato, XOR/OR/AND/event-based, data object/store, annotazione, pool completi e black-box, lane e flussi sequence/message/association/data. Supporta marker message catch/throw e timer nei casi ammessi. Non supporta tutti i tipi di eventi, task marker, subprocess espansi o boundary event. Per questi crea disegno vettoriale fedele con strumenti adeguati, non cambiare arbitrariamente il tipo. Il linter opera su grafi strutturali e coordinate, non simula token, non valida BPMN XML e non certifica OMG.

## Uso
1. Crea un file JSON seguendo `examples/approvazione-acquisto.json`. Usa coordinate in pixel logici e dimensioni generose.
2. Avvia `python scripts/render_bpmn.py modello.json --out processo.svg --png --pdf --width 3200 --strict`. Correggi errori e warnings; se un incrocio è davvero necessario, correggi routing o usa esecuzione non strict e controlla visivamente. Senza Inkscape usa solo SVG e converti con uno strumento verificabile.
3. Ispeziona SVG e PNG, ingrandendo testo e collegamenti. Controlla che la versione raster/PDF coincida con il sorgente SVG. Il JSON è modificabile per successive revisioni.
4. Per correggere una procedura già resa, modifica il JSON e rigenera.

## Proprietà
- `title`, `subtitle` facoltativo, `width`, `height`. Riserva i primi 76 px all'intestazione e gli ultimi 49 px al footer; titolo breve.
- `pools`: lista di `id, name, bounds: [x,y,w,h], lanes`. Una pool black-box ha `black_box:true` e `lanes:[]`. Pool white-box: corsie contigue orizzontali, stessa larghezza; ogni lane inizia a pool.x + 40, termina al margine destro del pool e ha esattamente altezza assegnata.
- `lanes`: `id,name,bounds`. Prima colonna orizzontale da 122 px riservata al nome della lane. Nodi e label_box devono stare nel resto della corsia.
- `nodes`: `id,type,label,lane,bounds`. Task/subprocess/annotation contengono il proprio testo. Altri nodi richiedono `label_box:[x,y,w,h]` distinta dal simbolo, con spazio sufficiente. Tipi: start, intermediate, end, task, subprocess, xor, or, and, event_based, data, store, annotation. Per eventi `marker` facoltativo: message_catch, message_throw, timer. Non usare marker non supportati.
- `edges`: `id,type,source,target,points` (array di punti [x,y] ortogonali, primo e ultimo sulla forma). Tipi: sequence, message, association (senza freccia), data (punta aperta). Etichette con `label,label_box`; `default:true` per sequence default. Endpoints ID node o pool per message. Non passare linee attraverso i nodi.
- `palette`: opzionale `ink,accent,task,gateway` colori esadecimali con contrasto sufficiente. Il significato rimane nella forma e nei marker, non nella cromia.
- Eventi e gateway devono essere quadrati come bounding box; per collegamenti orizzontali/verticali usa i punti cardinali del simbolo. Per riferimenti blackbox usa il bordo pool.
- Percorsi di ritorno riservano corridoi sopra o sotto il flusso principale. Posiziona le etichette a fianco del segmento relativo, escludendo incroci tra testo e linee. Usa spazio vuoto; mantieni un'altezza minima per lane, almeno 8-12 px tra oggetti e uno spazio maggiorato per branch e ritorni. Aumenta la tavola o dividi il processo se necessario.
- Il linter controlla ID, bounds, lane, ancoraggio, sovrapposizioni, etichette, grafo di sequenza e raggiungibilità, condizioni XOR/OR, connessioni inter-pool, alcuni problemi tipici dei gateway e incroci. I testi vengono stimati; né questo né l'assenza di errori garantiscono leggibilità o soundness. Verifica visivamente e simula ogni ramo.
