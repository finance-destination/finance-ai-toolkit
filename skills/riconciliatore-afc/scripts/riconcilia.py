"""Controlli e abbinamenti AFC su un solo perimetro normalizzato. Python 3.10+."""
import argparse
import json
import re
from collections import Counter, defaultdict
from datetime import date, timedelta
from difflib import SequenceMatcher
from pathlib import Path


def check(ok, messaggio):
    if not ok:
        raise ValueError(messaggio)


def stringa(v):
    return isinstance(v, str) and v == v.strip() and bool(v)


def giorno(s):
    check(stringa(s) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", s), f"Data non ISO: {s}")
    return date.fromisoformat(s)


def distanza(x, y, calendario):
    x, y = sorted((x, y))
    if x == y:
        return 0
    if calendario is None:
        return None
    festivi, speciali = calendario
    n = 0
    while x < y and n <= 10:
        x += timedelta(days=1)
        n += int(x in speciali or (x.weekday() < 5 and x not in festivi))
    return n  # 11 indica fuori finestra, non viene esposto come distanza esatta


def prepara(d, lato, aperte, dal, al):
    f = d[lato]
    k = f["fattore"]
    check(stringa(f["nome"]) and type(k) is int and k in (-1, 1), lato + ": nome/fattore")
    check(type(f["fine"]) is int and isinstance(f["righe"], list), lato + ": saldo/righe")
    if aperte:
        check(f.get("inizio") is None, lato + ": apertura incompatibile con partite aperte")
    else:
        check(type(f["inizio"]) is int, lato + ": manca apertura in centesimi")
    rows, pos = [], set()
    for r in f["righe"]:
        p = r["pos"]
        check(stringa(p) and p not in pos, lato + ": posizione fisica mancante o ripetuta")
        pos.add(p)
        key = lato + ":" + p
        check(type(r["cent"]) is int, key + ": importo mancante o non intero")
        check(r.get("valuta", d["valuta"]) == d["valuta"], key + ": valuta diversa")
        check(r.get("perimetro", d["perimetro"]) == d["perimetro"], key + ": perimetro diverso")
        dt = giorno(r["data"])
        check((aperte or dal <= dt) and dt <= al, key + ": data fuori perimetro")
        rr = {a: r.get(a, "") for a in ("id", "rif", "lotto", "testo", "tipo", "parte", "blocco")}
        check(all(v == "" or stringa(v) for v in rr.values()), key + ": testi non normalizzati")
        rr.update(key=key, lato=lato, data=r["data"], dt=dt, v=k*r["cent"], note=[])
        if not rr["tipo"] or not rr["v"] or rr["blocco"]:
            rr["note"].append(rr["blocco"] or "Tipo assente o valore zero")
        rows.append(rr)
    ids = Counter(r["id"] for r in rows if r["id"])
    def firma(r):
        return tuple(r[x] for x in ("data", "v", "tipo", "rif", "lotto", "testo", "parte"))
    copie = Counter(firma(r) for r in rows)
    avvisi = []
    for r in rows:
        if ids[r["id"]] > 1 or copie[firma(r)] > 1:
            r["note"].append("Possibile duplicato o ID ripetuto")
        mancanti = [x for x in ("id", "rif", "testo") if not r[x]]
        if mancanti or r["note"]:
            avvisi.append(dict(riga=r["key"], mancanti=mancanti, anomalie=list(r["note"])))
    ini = None if aperte else k*f["inizio"]
    totale = sum(r["v"] for r in rows)
    calc = totale if aperte else ini + totale
    q = dict(nome=f["nome"], righe=len(rows), inizio=ini, somma=totale,
             volume=sum(abs(r["v"]) for r in rows), calcolato=calc, dichiarato=k*f["fine"],
             errore=calc-k*f["fine"], avvisi=avvisi)
    prefisso = "residui_" if aperte else ""
    q[prefisso+"dare"] = sum(max(0, r["cent"]) for r in f["righe"])
    q[prefisso+"avere"] = sum(max(0, -r["cent"]) for r in f["righe"])
    return rows, q


def riconcilia(d):
    check(d["modo"] in ("banca", "intercompany") and d["base"] in ("flussi", "aperte"),
          "Modo o base sconosciuti")
    banca, aperte = d["modo"] == "banca", d["base"] == "aperte"
    check(not (banca and aperte), "Banca richiede flussi")
    check(stringa(d["perimetro"]) and d["valuta"] == "EUR", "Servono perimetro e valuta EUR")
    al = giorno(d["al"])
    dal = None if aperte else giorno(d["dal"])
    check(aperte or dal <= al, "Periodo invertito")
    cal = None
    if d.get("calendario") is not None:
        c = d["calendario"]
        check(stringa(c["fonte"]), "Calendario senza fonte")
        cal = ({giorno(s) for s in c["festivi"]}, {giorno(s) for s in c.get("aperture", [])})
        check(not cal[0] & cal[1], "Giorno sia festivo sia aperto")
    a, qa = prepara(d, "A", aperte, dal, al)
    b, qb = prepara(d, "B", aperte, dal, al)
    righe = a+b
    delta = qa["dichiarato"] - qb["dichiarato"]
    apertura = None if aperte else qa["inizio"] - qb["inizio"]
    out = dict(perimetro=d["perimetro"], base=d["base"], modo=d["modo"], valuta="EUR",
               al=d["al"], dal=None if aperte else d["dal"], A=qa, B=qb,
               delta_apertura=apertura, delta_dichiarato=delta,
               delta_calcolato=qa["calcolato"]-qb["calcolato"])
    if qa["errore"] or qb["errore"]:
        out.update(stato="BLOCCATO", motivo="Quadratura interna fallita. Nessun matching.")
        return out
    usati, matches, alternative = set(), [], []
    def dist(x, y):
        return distanza(x["dt"], y["dt"], cal) if banca else abs((x["dt"]-y["dt"]).days)
    def indice(rs, campo):
        gruppi = defaultdict(list)
        for r in rs:
            if r[campo] and r["key"] not in usati:
                gruppi[r[campo]].append(r)
        return gruppi
    def crea(xs, ys, livello, punti, criterio, giorni, sim=None):
        def dettagli(rr):
            return [dict(riga=r["key"], id=r["id"], data=r["data"], cent=r["v"], rif=r["rif"]) for r in rr]
        sa, sb = [sum(r["v"] for r in rr) for rr in (xs, ys)]
        return dict(A=dettagli(xs), B=dettagli(ys), somma_A=sa, somma_B=sb, delta=sa-sb,
                    livello=livello, confidenza=f"{punti/100:.2f}", criterio=criterio,
                    giorni_max=giorni, similarita=sim,
                    stato="deterministico" if livello=="L1" else "da approvare")
    def chiavi(m):
        return [r["riga"] for s in "AB" for r in m[s]]
    def registra(m):
        keys = chiavi(m)
        check(len(set(keys)) == len(keys) and usati.isdisjoint(keys), "Riga riutilizzata")
        usati.update(keys)
        m["match"] = f"M-{len(matches)+1:04}"
        matches.append(m)
    ia, ib = indice(a, "rif"), indice(b, "rif")
    candidati = []
    ripetuto = "Riferimento ripetuto, verificare frazionamento o duplicato"
    for rif in sorted(ia.keys() | ib.keys()):
        xs, ys = ia.get(rif, []), ib.get(rif, [])
        if len(xs) > 1 or len(ys) > 1:
            for r in xs+ys:
                r["note"].append(ripetuto)
            continue
        if not xs or not ys:
            continue
        x, y = xs[0], ys[0]
        if x["note"] or y["note"]:
            continue
        gg = dist(x, y)
        if x["tipo"] != y["tipo"] or x["v"]*y["v"] <= 0 or any(
                x[k] and y[k] and x[k] != y[k] for k in ("lotto", "parte")):
            for r in (x,y):
                r["note"].append("Conflitto di tipo, direzione, lotto o soggetto")
        elif gg is None:
            for r in (x,y):
                r["note"].append("Calendario mancante")
        elif x["v"] == y["v"] and (not banca or gg <= 3):
            registra(crea(xs, ys, "L1", 100, "Riferimento univoco, tipo, verso e valore esatti", gg))
        elif gg <= 10 and abs(x["v"]-y["v"]) <= 5:
            candidati.append(crea(xs, ys, "L2", 95 if x["v"] == y["v"] else 85,
                                   "Riferimento comune, ritardo" if x["v"] == y["v"] else
                                   "Riferimento comune, scarto da verificare", gg))
        else:
            for r in (x,y):
                r["note"].append("Riferimento comune ma scarto oltre soglia")
    # Solo lotti attestati nella loro interezza, mai sottoinsiemi scelti per importo.
    la, lb = indice(a, "lotto"), indice(b, "lotto")
    chiusi = {r["lotto"] for r in righe if r["key"] in usati and r["lotto"]}
    for lotto in sorted(la.keys() & lb.keys()):
        xs, ys = la[lotto], lb[lotto]
        gruppo = xs+ys
        if lotto in chiusi or min(len(xs),len(ys)) != 1 or max(len(xs),len(ys)) < 2:
            continue
        if any(r["note"] and r["note"] != [ripetuto] for r in gruppo):
            continue
        if any(any(other["lotto"] != lotto for other in ia.get(ref, []) + ib.get(ref, []))
               for ref in {r["rif"] for r in gruppo if r["rif"]}):
            continue
        if len({(r["tipo"],r["v"]>0) for r in gruppo}) != 1 or len({r["parte"] for r in gruppo if r["parte"]}) > 1:
            continue
        giorni = [dist(x,y) for x in xs for y in ys]
        if None in giorni or max(giorni) > 10:
            continue
        diff = sum(r["v"] for r in xs)-sum(r["v"] for r in ys)
        if abs(diff) <= 5:
            candidati.append(crea(xs,ys,"L2",82 if diff else 92,
                                   "Lotto documentato "+lotto+(" con scarto" if diff else " con somma esatta"),max(giorni)))
    # Ricerca prudenziale senza chiave comune. Limita la dimensione dei blocchi.
    ix = defaultdict(list)
    for y in b:
        if y["key"] not in usati and not y["note"] and y["parte"] and y["testo"] and not y["lotto"]:
            ix[y["parte"],y["tipo"],y["v"]].append(y)
    for x in a:
        if x["key"] in usati or x["note"] or not x["parte"] or not x["testo"] or x["lotto"]:
            continue
        possibili = ix[x["parte"],x["tipo"],x["v"]]
        if len(possibili) > 100:
            x["note"].append("Oltre 100 candidati, restringere il perimetro")
            for y in possibili:
                if not y["note"]:
                    y["note"].append("Blocco troppo ampio")
            continue
        for y in possibili:
            if x["rif"] and y["rif"] or y["note"]:
                continue
            gg = dist(x,y)
            if gg is None or gg > 10:
                continue
            sim = SequenceMatcher(None,x["testo"].casefold(),y["testo"].casefold(),autojunk=False).ratio()
            if sim >= .8:
                candidati.append(crea([x],[y],"L2",75,"Parte, valore esatto e testo simile",gg,round(sim,5)))
    frequenze = Counter(key for m in candidati for key in chiavi(m))
    contesi = set()
    for m in candidati:
        if any(frequenze[k] > 1 for k in chiavi(m)):
            m.update(stato="alternativa non assegnata")
            alternative.append(m)
            contesi.update(chiavi(m))
        else:
            registra(m)
    sospesi = []
    for r in righe:
        if r["key"] in usati:
            continue
        if r["key"] in contesi:
            r["note"].append("Alternative in concorrenza")
        sospesi.append(dict(sospeso=f"S-{len(sospesi)+1:04}", riga=r["key"], id=r["id"], data=r["data"],
                            cent=r["v"], rif=r["rif"], testo=r["testo"], confidenza="0.00",
                            motivo=r["note"] or ["Nessun abbinamento idoneo"]))
    livelli = {k:m["livello"] for m in matches for k in chiavi(m)}
    for side, rows, q in (("A",a,qa),("B",b,qb)):
        q["livelli"] = {}
        for livello in ("L1","L2","L3"):
            vals = [r["v"] for r in rows if livelli.get(r["key"],"L3")==livello]
            q["livelli"][livello] = dict(righe=len(vals), somma=sum(vals), volume=sum(map(abs,vals)))
        for k in ("righe","somma","volume"):
            check(sum(g[k] for g in q["livelli"].values()) == q[k], side+": perdita di righe o valori")
    aperto = qa["livelli"]["L3"]["somma"] - qb["livelli"]["L3"]["somma"]
    scarti = sum(m["delta"] for m in matches)
    ponte = (apertura or 0) + scarti + aperto
    check(ponte == delta and len(usati)+len(sospesi)==len(righe), "Ponte o copertura incoerente")
    eccezioni = [dict(match=m["match"], delta=m["delta"], stato="causa da verificare")
                 for m in matches if m["delta"]]
    out.update(stato="DA REVISIONARE", abbinamenti=matches, alternative=alternative,
               scarti_da_verificare=eccezioni, volume_scarti=sum(abs(v["delta"]) for v in eccezioni),
               proposte_da_approvare=[m["match"] for m in matches if m["livello"]=="L2"],
               sospesi=sospesi, scarti_match=scarti, delta_sospesi=aperto, ponte=ponte)
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    try:
        esito = riconcilia(json.loads(args.input.read_text(encoding="utf-8-sig")))
        with args.output.open("x", encoding="utf-8") as file:
            json.dump(esito, file, ensure_ascii=False, indent=2)
        print(esito["stato"])
        if esito["stato"] == "BLOCCATO":
            raise SystemExit(2)
    except (ValueError, KeyError, TypeError, OSError, AttributeError) as err:
        parser.error(f"Verificare tracciato e percorsi: {err}")
