#!/usr/bin/env python3
"""Deterministic SVG renderer/linter for descriptive BPMN 2.0.2 diagrams.
Uses Python standard library. Inkscape optional for PNG and PDF.
Geometric and structural checks cover the supported subset, not formal BPMN conformance.
"""
from __future__ import annotations
import argparse, html, json, math, pathlib, shutil, subprocess, sys, textwrap
from collections import defaultdict, deque

TYPES = {"start","intermediate","end","task","subprocess","xor","or","and","event_based","data","store","annotation"}
FLOW_NODES = TYPES - {"data","store","annotation"}
GATEWAYS = {"xor","or","and","event_based"}
EVENTS = {"start","intermediate","end"}
ACTIVITIES = {"task","subprocess"}
EDGE_TYPES = {"sequence","message","association","data"}
EPS = 1.5

def esc(s): return html.escape(str(s), quote=True)
def n(v): return f"{v:.2f}".rstrip("0").rstrip(".")
def inside(a,b, margin=0):
    x,y,w,h=a; X,Y,W,H=b
    return X+margin-EPS<=x and Y+margin-EPS<=y and x+w<=X+W-margin+EPS and y+h<=Y+H-margin+EPS

def overlap(a,b,pad=0):
    x,y,w,h=a; X,Y,W,H=b
    return x+w+pad>X+EPS and X+W+pad>x+EPS and y+h+pad>Y+EPS and Y+H+pad>y+EPS

def center(b): x,y,w,h=b; return (x+w/2,y+h/2)
def rect(obj): return obj["bounds"]
def on_border(p,b,kind=None):
    x,y=p; X,Y,W,H=b; cx,cy=center(b)
    if kind in EVENTS: return abs(((x-cx)/(W/2))**2+((y-cy)/(H/2))**2-1)<0.14
    if kind in GATEWAYS: return abs(abs(x-cx)/(W/2)+abs(y-cy)/(H/2)-1)<0.08
    return ((abs(x-X)<EPS or abs(x-X-W)<EPS) and Y-EPS<=y<=Y+H+EPS) or ((abs(y-Y)<EPS or abs(y-Y-H)<EPS) and X-EPS<=x<=X+W+EPS)

def seg_intersects(a,b,r):
    x,y,w,h=r
    if abs(a[0]-b[0])<EPS:
        return x+EPS<a[0]<x+w-EPS and max(min(a[1],b[1]),y+EPS)<min(max(a[1],b[1]),y+h-EPS)
    if abs(a[1]-b[1])<EPS:
        return y+EPS<a[1]<y+h-EPS and max(min(a[0],b[0]),x+EPS)<min(max(a[0],b[0]),x+w-EPS)
    return False

def line_cross(a,b,c,d):
    av=abs(a[0]-b[0])<EPS; cv=abs(c[0]-d[0])<EPS
    if av==cv:
        co=0 if av else 1; axis=1-co
        return abs(a[co]-c[co])<EPS and max(min(a[axis],b[axis]),min(c[axis],d[axis]))<min(max(a[axis],b[axis]),max(c[axis],d[axis]))-EPS
    if not av: a,b,c,d=c,d,a,b
    return min(a[1],b[1])+EPS<c[1]<max(a[1],b[1])-EPS and min(c[0],d[0])+EPS<a[0]<max(c[0],d[0])-EPS

def walk(start, links):
    seen=set(start); q=deque(start)
    while q:
        for i in links[q.popleft()]:
            if i not in seen: seen.add(i); q.append(i)
    return seen

def label_lines(s, width, size):
    # Approximation; conservative character budget. Final visual inspection is mandatory.
    maxchars=max(4,int(width/(size*.60)))
    return [ln for para in str(s).splitlines() for ln in textwrap.wrap(para,width=maxchars,break_long_words=False,break_on_hyphens=False)] or [""]

def label_fits(s, box, size):
    lines=label_lines(s,box[2],size)
    return all(len(l)*size*.60 <= box[2]+2 for l in lines) and len(lines)*size*1.22<=box[3]+2

def validate(m):
    errors=[]; warns=[]
    def err(s): errors.append(s)
    def warn(s): warns.append(s)
    if not isinstance(m.get("title"),str) or not m.get("title","").strip(): err("Titolo mancante")
    if len(m.get("title",""))>100: warn("Titolo lungo, controllare che non esca dalla tavola")
    W,H=m["width"],m["height"]; canvas=(0,76,W,H-125)
    if W<500 or H<300: err("Tavola troppo piccola")
    pools={}; lanes={}; nodes={}; obj={}; owner={}; seqout=defaultdict(list); seqin=defaultdict(list)
    def add(o, typ, reference_bounds):
        i=o["id"]; b=rect(o)
        if i in obj: err(f"ID duplicato {i}")
        obj[i]=o
        if len(b)!=4 or b[2]<=0 or b[3]<=0 or not inside(b,reference_bounds): err(f"{i}: bounds fuori area")
    for p in m["pools"]:
        add(p,"pool",canvas); pools[p["id"]]=p; owner[p["id"]]=p["id"]
        px,py,pw,ph=rect(p); ls=p.get("lanes",[])
        if not p.get("black_box") and len(p["name"])*14*.60>ph-10: err(f'{p["id"]}: nome pool troppo lungo per altezza')
        if p.get("black_box") and not label_fits(p["name"],[px+50,py+5,pw-60,ph-10],16): err(f'{p["id"]}: nome pool troppo lungo')
        if p.get("black_box") and ls: err(f'{p["id"]}: black box con lane')
        if not p.get("black_box") and not ls: err(f'{p["id"]}: white box senza lane')
        ys=py
        for l in sorted(ls,key=lambda l:rect(l)[1]):
            add(l,"lane",rect(p)); lanes[l["id"]]=l; owner[l["id"]]=p["id"]
            x,y,w,h=rect(l)
            if abs(x-(px+40))>EPS or abs(x+w-(px+pw))>EPS or abs(y-ys)>EPS: err(f'{l["id"]}: lane non copre correttamente il pool')
            if not label_fits(l["name"],[x+8,y+5,112,h-10],14): err(f'{l["id"]}: testo lane troppo lungo')
            ys=y+h
        if ls and abs(ys-py-ph)>EPS: err(f'{p["id"]}: lane non coprono intera altezza')
    for i,p in enumerate(m["pools"]):
        for q in m["pools"][i+1:]:
            if overlap(rect(p),rect(q),12): err(f'{p["id"]}, {q["id"]}: pool sovrapposti o troppo vicini')
    if not pools: err("Almeno un pool è richiesto")
    labels=[]
    for o in m["nodes"]:
        i=o["id"]; k=o["type"]; lane=o["lane"]
        if lane not in lanes: err(f"{i}: lane sconosciuta"); continue
        L=rect(lanes[lane]); add(o,"node",(L[0]+122,L[1],L[2]-122,L[3])); nodes[i]=o; owner[i]=owner[lane]
        if k not in TYPES: err(f"{i}: tipo non supportato {k}"); continue
        b=rect(o); x,y,w,h=b
        if k in EVENTS | GATEWAYS and abs(w-h)>EPS: err(f"{i}: evento o gateway non quadrato")
        if k in EVENTS and w<28: err(f"{i}: evento troppo piccolo")
        if k in GATEWAYS and w<44: err(f"{i}: gateway troppo piccolo")
        if k in ACTIVITIES:
            if w<115 or h<50: err(f"{i}: attività troppo piccola")
            if not label_fits(o["label"],(x+10,y+6,w-20,h-12-(14 if k=="subprocess" else 0)),15): err(f"{i}: testo attività non entra")
        elif k=="annotation":
            if not label_fits(o["label"],(x+12,y+5,w-18,h-10),13): err(f"{i}: annotazione troppo lunga")
        else:
            if "label_box" not in o: err(f"{i}: label_box mancante")
            else:
                lb=o["label_box"]
                if not inside(lb,(L[0]+122,L[1],L[2]-122,L[3])): err(f"{i}: label_box fuori lane")
                if not label_fits(o["label"],lb,13): err(f"{i}: label_box troppo piccola")
                labels.append((i,lb))
        if "marker" in o:
            marker=o["marker"]
            if k not in EVENTS or marker not in {"message_catch","message_throw","timer"}: err(f"{i}: marker non supportato")
            if k=="start" and marker=="message_throw" or k=="end" and marker in {"message_catch","timer"}: err(f"{i}: marker incompatibile con tipo evento")
    for i,o in enumerate(list(nodes.values())):
        for q in list(nodes.values())[i+1:]:
            if overlap(rect(o),rect(q),6): err(f'{o["id"]}, {q["id"]}: nodi sovrapposti o troppo vicini')
    ids=set(); segs=[]; seq=defaultdict(list); rev=defaultdict(list); defaults=set()
    for e in m["edges"]:
        i=e["id"]; typ=e["type"]; a=e["source"]; b=e["target"]
        if i in ids or i in obj: err(f"{i}: ID duplicato")
        ids.add(i)
        if typ not in EDGE_TYPES: err(f"{i}: tipo collegamento sconosciuto"); continue
        if a not in nodes|pools or b not in nodes|pools: err(f"{i}: endpoint sconosciuto o lane"); continue
        if a==b: err(f"{i}: autoconnessione diretta non supportata")
        A,B=obj[a],obj[b]; ak,bk=A.get("type"),B.get("type")
        same=owner[a]==owner[b]
        if typ=="sequence":
            if not same or ak not in FLOW_NODES or bk not in FLOW_NODES: err(f"{i}: sequence flow deve collegare flow nodes nello stesso pool")
            if ak=="end" or bk=="start": err(f"{i}: sequence flow incompatibile con start/end")
            seqout[a].append(e); seqin[b].append(e); seq[a].append(b); rev[b].append(a)
            if e.get("default"):
                if a in defaults or ak not in ACTIVITIES|{"xor","or"}: err(f"{i}: default flow non valido")
                defaults.add(a)
        elif typ=="message":
            if same or (a not in pools and ak not in ACTIVITIES|EVENTS) or (b not in pools and bk not in ACTIVITIES|EVENTS): err(f"{i}: message flow richiede pool distinti ed endpoint ammessi")
            if ak=="start" or bk=="end": err(f"{i}: direzione messaggio incompatibile con start/end")
            if ak in EVENTS and A.get("marker")!="message_throw": err(f"{i}: evento sorgente deve essere message throw")
            if bk in EVENTS and B.get("marker")!="message_catch": err(f"{i}: evento destinazione deve essere message catch")
        elif typ=="data":
            if not same or not ((ak in {"data","store"} and bk in ACTIVITIES|EVENTS) or (bk in {"data","store"} and ak in ACTIVITIES|EVENTS)): err(f"{i}: data association richiede elemento dati e attività/evento nello stesso pool")
        pts=e["points"]
        if len(pts)<2 or not on_border(pts[0],rect(A),ak) or not on_border(pts[-1],rect(B),bk): err(f"{i}: punti iniziale/finale non ancorati al bordo")
        if e.get("label"):
            lb=e.get("label_box")
            if not lb or not inside(lb,canvas) or not label_fits(e["label"],lb,12): err(f"{i}: posizione o dimensione etichetta non valida")
            else: labels.append((i,lb))
        for u,v in zip(pts,pts[1:]):
            if not inside((u[0],u[1],0,0),canvas) or not inside((v[0],v[1],0,0),canvas): err(f"{i}: connettore fuori tavola")
            if math.dist(u,v)<EPS: err(f"{i}: segmento nullo")
            if abs(u[0]-v[0])>EPS and abs(u[1]-v[1])>EPS: err(f"{i}: connettore non ortogonale")
            for j,o in nodes.items():
                if seg_intersects(u,v,rect(o)): err(f"{i}: attraversa il nodo {j}")
            if typ=="sequence":
                P=rect(pools.get(owner[a],A))
                if not inside((min(u[0],v[0]),min(u[1],v[1]),abs(u[0]-v[0]),abs(u[1]-v[1])),P): err(f"{i}: sequence flow esce dal pool")
            segs.append((i,u,v))
    for i,o in nodes.items():
        k=o["type"]; ins=seqin[i]; outs=seqout[i]
        if k in FLOW_NODES:
            if k!="start" and not ins: err(f"{i}: manca sequence flow in entrata")
            if k!="end" and not outs: err(f"{i}: manca sequence flow in uscita")
        if k in {"xor","or"} and len(outs)>1:
            for e in outs:
                if not e.get("label") and not e.get("default"): err(f'{e["id"]}: ramo {k} senza condizione esplicita')
        if k=="and" and any(e.get("label") or e.get("default") for e in outs): err(f"{i}: gateway parallelo con condizioni/default")
        if k=="event_based":
            for e in outs:
                t=nodes.get(e["target"],{})
                if t.get("type")!="intermediate" or t.get("marker") not in {"message_catch","timer"}: err(f'{e["id"]}: target event-based non gestito dal sottoinsieme; serve evento catch')
            if len(outs)<2: err(f"{i}: event-based con meno di due alternative")
        if k in GATEWAYS and len(ins)==len(outs)==1: warn(f"{i}: gateway con una sola entrata e uscita, verificare utilità")
    for p in pools:
        group={i for i in nodes if owner[i]==p and nodes[i]["type"] in FLOW_NODES}
        if not group:
            if not pools[p].get("black_box"): err(f"{p}: white box senza flow nodes")
            continue
        st={i for i in group if nodes[i]["type"]=="start"}; en={i for i in group if nodes[i]["type"]=="end"}
        for i in group-walk(st,seq): err(f"{i}: non raggiungibile da start")
        for i in group-walk(en,rev): err(f"{i}: nessun end raggiungibile")
    for index,(i,l) in enumerate(labels):
        for j,o in nodes.items():
            if overlap(l,rect(o),2): err(f"{i}: etichetta sovrapposta al nodo {j}")
        for j,L in labels[index+1:]:
            if overlap(l,L,2): err(f"{i}, {j}: etichette sovrapposte")
        for j,u,v in segs:
            if seg_intersects(u,v,l): err(f"{i}: etichetta sovrapposta al collegamento {j}")
    for ix,(i,a,b) in enumerate(segs):
        for j,c,d in segs[ix+1:]:
            if i!=j and line_cross(a,b,c,d): warn(f"{i}, {j}: incrocio o tratto condiviso da controllare")
    return list(dict.fromkeys(errors)),list(dict.fromkeys(warns))

def render(m, out):
    W,H=m["width"],m["height"]; col=m.get("palette",{})
    ink=col.get("ink","#18354b"); accent=col.get("accent","#187d82"); rule="#9daebd"; taskfill=col.get("task","#edf5f8"); gwfill=col.get("gateway","#fff6da")
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans,Arial,sans-serif">']
    def r(b,fill="none",stroke=ink,sw=1,rx=0): x,y,w,h=b; s.append(f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def c(x,y,rad,fill="white",stroke=ink,sw=2): s.append(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(rad)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def path(d,stroke=ink,sw=2,fill="none",dash=""):
        s.append(f'<path d="{d}" stroke="{stroke}" stroke-width="{sw}" fill="{fill}" stroke-linejoin="round" stroke-linecap="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def txt(text,box,size=14,color=ink,bold=False,align="middle"):
        x,y,w,h=box; lines=label_lines(text,w,size); height=len(lines)*size*1.22; X=x+w/2 if align=="middle" else x; Y=y+(h-height)/2+size
        s.append(f'<text x="{n(X)}" y="{n(Y)}" font-size="{size}" fill="{color}" font-weight="{700 if bold else 400}" text-anchor="{align}">')
        for j,l in enumerate(lines): s.append(f'<tspan x="{n(X)}" dy="{0 if j==0 else n(size*1.22)}">{esc(l)}</tspan>')
        s.append('</text>')
    r((0,0,W,H),"#ffffff","none"); r((0,0,W,7),accent,"none")
    txt(m["title"],(24,16,W-48,39),25,ink,True,"start")
    if m.get("subtitle"): txt(m["subtitle"],(24,53,W-48,21),13,"#526678",False,"start")
    for p in m["pools"]:
        x,y,w,h=rect(p)
        r((x,y,w,h),"#f9fbfc",ink,1.5); r((x,y,40,h),ink,ink,1)
        if p.get("black_box"):
            txt(p["name"],(x+50,y+5,w-60,h-10),16,ink,True,"start")
        else:
            cx=x+20; cy=y+h/2
            s.append(f'<text x="{n(cx)}" y="{n(cy+5)}" transform="rotate(-90 {n(cx)} {n(cy)})" text-anchor="middle" fill="white" font-size="14" font-weight="700">{esc(p["name"])}</text>')
            for ix,l in enumerate(p["lanes"]):
                a,b,ww,hh=rect(l); r((a,b,ww,hh),"#ffffff" if ix%2==0 else "#f7f9fb",rule,1)
                r((a,b,122,hh),"#e6edf2",rule,1); txt(l["name"],(a+7,b+5,108,hh-10),14,ink,True)
    # Edges below nodes; direction markers remain at shape boundary.
    for e in m["edges"]:
        pts=e["points"]; typ=e["type"]; stroke=ink if typ=="sequence" else accent if typ=="message" else "#687b89"
        d="M "+" L ".join(f"{n(x)} {n(y)}" for x,y in pts)
        path(d,stroke,2.1 if typ in {"sequence","message"} else 1.6,dash="8 5" if typ=="message" else "2 5" if typ in {"association","data"} else "")
        if typ in {"sequence","message","data"}:
            a,b=pts[-2:]; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; bx,by=b[0]-ux*11,b[1]-uy*11
            left=(bx-uy*5,by+ux*5); right=(bx+uy*5,by-ux*5)
            path(f"M {n(left[0])} {n(left[1])} L {n(b[0])} {n(b[1])} L {n(right[0])} {n(right[1])}"+(" Z" if typ=="sequence" else ""),stroke,1.7,stroke if typ=="sequence" else "none")
        if typ=="message":
            a,b=pts[:2]; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy)
            c(a[0]+4*dx/L,a[1]+4*dy/L,4,"white",stroke,1.7)
        if e.get("default"):
            a,b=pts[:2]; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; x,y=a[0]+ux*12,a[1]+uy*12
            path(f"M {n(x-4*ux-5*uy)} {n(y-4*uy+5*ux)} L {n(x+4*ux+5*uy)} {n(y+4*uy-5*ux)}",ink,2)
    for o in m["nodes"]:
        k=o["type"]; x,y,w,h=rect(o); cx,cy=center(rect(o)); size=min(w,h); marker=o.get("marker")
        if k in ACTIVITIES:
            r(rect(o),taskfill,ink,1.8,10)
            txt(o["label"],(x+10,y+6,w-20,h-12-(14 if k=="subprocess" else 0)),15,ink)
            if k=="subprocess":
                r((cx-6,y+h-15,12,12),"white",ink,1)
                path(f"M {n(cx-4)} {n(y+h-9)} H {n(cx+4)} M {n(cx)} {n(y+h-13)} V {n(y+h-5)}",ink,1.3)
        elif k in EVENTS:
            c(cx,cy,w/2,"white",accent if k=="start" else ink,3.8 if k=="end" else 1.8)
            if k=="intermediate": c(cx,cy,w/2-4,"white",ink,1.5)
            if marker in {"message_catch","message_throw"}:
                f=ink if marker=="message_throw" else "white"; r((cx-9,cy-6,18,12),f,ink,1)
                path(f"M {n(cx-9)} {n(cy-6)} L {n(cx)} {n(cy+1)} L {n(cx+9)} {n(cy-6)}","white" if f==ink else ink,1)
            elif marker=="timer":
                c(cx,cy,size*.27,"white",ink,1.2); path(f"M {n(cx)} {n(cy-size*.18)} V {n(cy)} L {n(cx+size*.12)} {n(cy+size*.08)}",ink,1.3)
        elif k in GATEWAYS:
            path(f"M {n(cx)} {n(y)} L {n(x+w)} {n(cy)} L {n(cx)} {n(y+h)} L {n(x)} {n(cy)} Z",ink,1.8,gwfill)
            t=size*.18
            if k=="xor": path(f"M {n(cx-t)} {n(cy-t)} L {n(cx+t)} {n(cy+t)} M {n(cx+t)} {n(cy-t)} L {n(cx-t)} {n(cy+t)}",ink,3)
            if k=="and": path(f"M {n(cx-t)} {n(cy)} H {n(cx+t)} M {n(cx)} {n(cy-t)} V {n(cy+t)}",ink,3)
            if k=="or": c(cx,cy,t,"none",ink,2.6)
            if k=="event_based":
                c(cx,cy,size*.26,"none",ink,1.4); c(cx,cy,size*.21,"none",ink,1.4)
                p=[(cx+size*.13*math.cos(-math.pi/2+j*math.tau/5),cy+size*.13*math.sin(-math.pi/2+j*math.tau/5)) for j in range(5)]
                path("M "+" L ".join(f"{n(a)} {n(b)}" for a,b in p)+" Z",ink,1.2)
        elif k=="data":
            f=min(w,h)*.26
            path(f"M {n(x)} {n(y)} H {n(x+w-f)} L {n(x+w)} {n(y+f)} V {n(y+h)} H {n(x)} Z M {n(x+w-f)} {n(y)} V {n(y+f)} H {n(x+w)}",ink,1.5,"white")
        elif k=="store":
            f=h*.16
            path(f"M {n(x)} {n(y+f)} C {n(x)} {n(y-f/3)} {n(x+w)} {n(y-f/3)} {n(x+w)} {n(y+f)} V {n(y+h-f)} C {n(x+w)} {n(y+h+f/3)} {n(x)} {n(y+h+f/3)} {n(x)} {n(y+h-f)} Z M {n(x)} {n(y+f)} C {n(x)} {n(y+f*2.7)} {n(x+w)} {n(y+f*2.7)} {n(x+w)} {n(y+f)}",ink,1.5,"white")
        else:
            path(f"M {n(x+11)} {n(y)} H {n(x)} V {n(y+h)} H {n(x+11)}",ink,1.5)
            txt(o["label"],(x+12,y+5,w-18,h-10),13,ink,False,"start")
        if k not in ACTIVITIES|{"annotation"}: txt(o["label"],o["label_box"],13,ink)
    for e in m["edges"]:
        if e.get("label"): txt(e["label"],e["label_box"],12,ink,True)
    kinds=set(n["type"] for n in m["nodes"]); edges=set(e["type"] for e in m["edges"])
    concepts={"start":"Evento iniziale","end":"Evento finale","intermediate":"Evento intermedio","task":"Attività","subprocess":"Sottoprocesso","xor":"XOR","or":"OR","and":"AND","event_based":"Gateway a eventi","data":"Documento/dati","store":"Archivio dati","annotation":"Annotazione"}
    # Only terms used, no fake notation, kept in separate footer.
    legend="  |  ".join([concepts[k] for k in concepts if k in kinds]+[{"sequence":"Sequenza","message":"Messaggio","association":"Associazione","data":"Associazione dati"}[k] for k in ["sequence","message","association","data"] if k in edges])
    path(f"M 24 {H-42} H {W-24}",rule,1)
    txt(legend,(24,H-37,W-48,31),11,"#526678",False,"start")
    s.append('</svg>')
    pathlib.Path(out).write_text("\n".join(s),encoding="utf-8")

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("model"); p.add_argument("--out",required=True,help="SVG output path"); p.add_argument("--png",action="store_true"); p.add_argument("--pdf",action="store_true"); p.add_argument("--width",type=int,default=3000); p.add_argument("--strict",action="store_true",help="Stop also on warnings")
    a=p.parse_args()
    try:
        m=json.loads(pathlib.Path(a.model).read_text(encoding="utf-8"))
        errors,warnings=validate(m)
    except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError) as ex: print(f"JSON/layout non valido: {ex}",file=sys.stderr); return 2
    print(json.dumps({"errors":errors,"warnings":warnings},ensure_ascii=False,indent=2))
    if errors or (warnings and a.strict): return 2
    render(m,a.out)
    if a.png or a.pdf:
        converter=shutil.which("inkscape")
        if not converter: print("SVG creato; Inkscape non disponibile per l'esportazione.",file=sys.stderr); return 3
        for ext,enabled in [("png",a.png),("pdf",a.pdf)]:
            if enabled:
                dst=str(pathlib.Path(a.out).with_suffix("."+ext))
                cmd=[converter,a.out,"--export-type="+ext,"--export-filename="+dst]
                if ext=="png": cmd.append("--export-width="+str(max(1000,a.width)))
                subprocess.run(cmd,check=True)
    return 0
if __name__=="__main__": sys.exit(main())
