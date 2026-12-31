#!/usr/bin/env python3
"""DocuMark Studio, independent local document-to-Markdown engine."""
from __future__ import annotations
import argparse, csv, datetime as dt, hashlib, io, json, os, re, shutil, stat, subprocess, sys, tempfile, zipfile
from pathlib import Path, PurePosixPath
from dataclasses import dataclass, field
from decimal import Decimal
import xml.etree.ElementTree as ET

VERSION = "1.0.0"
MAX_FILE = 100 * 1024**2
MAX_EXPANDED = 300 * 1024**2
MAX_MEMBERS = 2500
MAX_CELLS = 250_000
MAX_PAGES = 400
MAX_DEPTH = 2
OFFICE_ZIPS = {".docx", ".xlsx", ".xlsm", ".pptx", ".epub"}
TEXT = {".txt", ".md", ".markdown", ".log", ".rst", ".srt", ".vtt"}
IMAGE = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".webp", ".gif"}
AUDIO = {".wav", ".mp3", ".m4a", ".aac", ".flac", ".ogg", ".opus"}
SUPPORTED = TEXT | IMAGE | AUDIO | OFFICE_ZIPS | {".pdf",".xls",".csv",".tsv",".json",".xml",".html",".htm",".zip",".eml"}

@dataclass
class Result:
    text: str = ""
    warnings: list[str] = field(default_factory=list)
    stats: dict = field(default_factory=dict)
    status: str = "ok"
    def warn(self, message):
        self.warnings.append(message)
        if self.status == "ok": self.status = "review"

def cell(v, raw=False):
    if v is None: return ""
    if isinstance(v, (dt.datetime, dt.date, dt.time)): s = v.isoformat()
    elif isinstance(v, bool): s = "TRUE" if v else "FALSE"
    else: s = str(v)
    # Protect table delimiters and literal cell content; no locale conversion.
    s = s.replace("\\","\\\\").replace("|","\\|").replace("\n","<br>").replace("\r","")
    return s if raw else re.sub(r"([*_~`])",r"\\\1",s)

def table(rows, header=None):
    rows = [list(r) for r in rows]
    n = max([len(r) for r in rows] + ([len(header)] if header is not None else [0]))
    if not n: return ""
    if header is None: header = [f"Campo {i+1}" for i in range(n)]
    def line(r): return "| " + " | ".join(cell(v) for v in (list(r)+[""]*n)[:n]) + " |"
    return "\n".join([line(header), line(["---"]*n)] + [line(r) for r in rows])

def fence(s, lang=""):
    longest = max([len(x) for x in re.findall(r"`+",s)] + [2])
    f = "`"*max(3,longest+1)
    return f"{f}{lang}\n{s}\n{f}"

def readtext(path):
    data = path.read_bytes()
    for enc in ("utf-8-sig","utf-16" if data.startswith((b"\xff\xfe",b"\xfe\xff")) else "utf-8","cp1252"):
        try: return data.decode(enc),enc
        except UnicodeError: pass
    raise ValueError("Codifica testo non riconosciuta")

def check_zip(z):
    infos=z.infolist()
    if len(infos)>MAX_MEMBERS or sum(i.file_size for i in infos)>MAX_EXPANDED:
        raise ValueError("Archivio oltre i limiti di sicurezza")
    for i in infos:
        p=PurePosixPath(i.filename.replace("\\","/"))
        if p.is_absolute() or ".." in p.parts or re.match(r"^[A-Za-z]:",str(p)) or stat.S_ISLNK(i.external_attr>>16):
            raise ValueError("Percorso non sicuro nell'archivio")
        if i.flag_bits & 1: raise ValueError("Archivio cifrato: fornire copia autorizzata non cifrata")
        if i.file_size>MAX_FILE or (i.file_size>5*1024**2 and i.file_size/max(1,i.compress_size)>500):
            raise ValueError("Elemento archivio oltre i limiti o rapporto di compressione sospetto")
    return infos

def ocr_image(path, args):
    if not args.ocr: return "", "OCR non richiesto"
    if not shutil.which("tesseract"): return "", "Tesseract non disponibile"
    try:
        proc=subprocess.run(["tesseract",str(path),"stdout","-l",args.ocr_lang],capture_output=True,timeout=120,check=True)
        return proc.stdout.decode("utf-8",errors="replace").strip(), None
    except (subprocess.SubprocessError,OSError) as exc: return "", f"OCR non eseguito: {type(exc).__name__}; verificare lingue installate"

def convert_pdf(path,args):
    import pdfplumber
    r=Result(); out=[]
    with pdfplumber.open(path) as pdf:
        r.stats["pages"]=len(pdf.pages)
        if len(pdf.pages)>args.max_pages: r.warn(f"Elaborate solo prime {args.max_pages} pagine su {len(pdf.pages)}")
        for idx,page in enumerate(pdf.pages[:args.max_pages],1):
            out.append(f"## Pagina {idx}")
            found=[]
            if args.pdf_tables:
                try: found=page.find_tables()
                except Exception: r.warn(f"Pagina {idx}: rilevamento tabelle non riuscito")
            if found:
                r.warn(f"Pagina {idx}: tabelle ricostruite geometricamente, verificare colonne e celle unite")
            def outside(obj):
                if obj.get("object_type")!="char": return True
                x=(obj["x0"]+obj["x1"])/2; y=(obj["top"]+obj["bottom"])/2
                return not any(x0<=x<=x1 and y0<=y<=y1 for x0,y0,x1,y1 in (t.bbox for t in found))
            # Slice text into reading-order bands around detected tables.
            if found:
                left,top,right,bottom=page.bbox
                for t in sorted(found,key=lambda t:(t.bbox[1],t.bbox[0])):
                    x0,y0,x1,y1=t.bbox
                    if y0>top:
                        txt=page.crop((left,top,right,y0)).filter(outside).extract_text()
                        if txt: out.append(txt)
                    rows=t.extract()
                    if rows: out.append(table(rows))
                    top=max(top,y1)
                if top<bottom:
                    txt=page.crop((left,top,right,bottom)).filter(outside).extract_text()
                    if txt: out.append(txt)
                # Retain side text from table-height bands as explicit supplemental text.
                side=page.filter(outside).extract_text()
                if side and not any(side in s for s in out[-5:]):
                    out.append("### Testo esterno alle tabelle (riferimento, possibili duplicati)\n\n"+side)
            else:
                txt=page.extract_text()
                if txt and txt.strip(): out.append(txt)
                else:
                    if args.ocr:
                        try:
                            with tempfile.TemporaryDirectory() as d:
                                img=Path(d)/"page.png"
                                page.to_image(resolution=200).save(str(img),format="PNG")
                                txt,err=ocr_image(img,args)
                            if txt: out.append(txt); r.warn(f"Pagina {idx}: testo da OCR, verificare")
                            else: r.warn(f"Pagina {idx}: {err or 'OCR senza testo'}")
                        except Exception as e: r.warn(f"Pagina {idx}: OCR non riuscito ({type(e).__name__})")
                    else: r.warn(f"Pagina {idx}: nessun testo estraibile, potrebbe essere una scansione")
            if page.images and not args.ocr: r.warn(f"Pagina {idx}: immagini non trascritte")
    r.text="\n\n".join(out); return r

def convert_docx(path,args):
    from docx import Document
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    from docx.oxml.ns import qn
    doc=Document(path); r=Result(); out=[]; count=0
    for b in doc.element.body.iterchildren():
        if b.tag==qn("w:p"):
            p=Paragraph(b,doc); txt=p.text
            if not txt.strip(): continue
            style=p.style.name if p.style else ""
            m=re.search(r"(?:Heading|Titolo)\s*(\d+)",style,re.I)
            if m: out.append("#"*min(6,int(m.group(1)))+" "+txt)
            elif style.lower()=="title": out.append("# "+txt)
            elif "list" in style.lower() or "elenco" in style.lower(): out.append("- "+txt)
            else: out.append(txt)
            for h in p.hyperlinks:
                if h.url: out.append(f"Link: {h.text} ({h.url})")
        elif b.tag==qn("w:tbl"):
            t=Table(b,doc)
            rows=[[c.text for c in row.cells] for row in t.rows]
            count+=len(rows)*max([len(x) for x in rows]+[0])
            if count>MAX_CELLS: raise ValueError("Troppe celle Word per singola conversione")
            if rows: out.append(table(rows))
    for label, obj in (("Intestazione",doc.sections[0].header),("Piè di pagina",doc.sections[0].footer)) if doc.sections else []:
        txt="\n".join(p.text for p in obj.paragraphs if p.text.strip())
        if txt: out.append("## "+label+"\n\n"+txt)
    if len(doc.sections)>1: r.warn("Intestazioni e piè di pagina di sezioni successive non ricostruiti")
    if doc.inline_shapes: r.warn("Immagini/oggetti incorporati non trascritti")
    r.stats={"paragraphs":len(doc.paragraphs),"tables":len(doc.tables)}
    r.text="\n\n".join(out); return r

def convert_excel(path,args):
    from openpyxl import load_workbook
    from openpyxl.utils import get_column_letter
    r=Result(); out=[]; total=0
    # read-only, cached results and formulas aligned by row/cell without recalculation.
    w=load_workbook(path,read_only=True,data_only=False,keep_links=False)
    cached=load_workbook(path,read_only=True,data_only=True,keep_links=False) if args.excel=="both" else None
    if args.excel=="values":
        w.close(); w=load_workbook(path,read_only=True,data_only=True,keep_links=False)
        r.warn("Modalità valori: risultati formula da cache, possono essere mancanti o non aggiornati")
    try:
        for ws in w.worksheets:
            out.append(f"## Foglio: {ws.title}"+ (f" ({ws.sheet_state})" if ws.sheet_state!="visible" else ""))
            rows=[]; width=0; formula_count=0; missing=0
            c_iter=iter(cached[ws.title].iter_rows(values_only=True)) if cached else None
            if ws.max_row and ws.max_column and ws.max_row*ws.max_column>MAX_CELLS: raise ValueError(f"Foglio {ws.title}: oltre limite celle; esportare intervallo")
            for n,row in enumerate(ws.iter_rows(),1):
                vals=[]; cr=next(c_iter,()) if c_iter else ()
                total+=len(row)
                if total>MAX_CELLS: raise ValueError("Superato limite celle complessivo")
                for i,c in enumerate(row):
                    value=c.value
                    if c.data_type=="f":
                        formula_count+=1
                        if not isinstance(value,str):
                            value=getattr(value,"text",None) or f"[Formula speciale: {type(value).__name__}; intervallo {getattr(value,'ref','?')}]"
                            r.warn(f"{ws.title}!{c.coordinate}: formula speciale da verificare")
                        if args.excel=="both":
                            cv=cr[i] if i<len(cr) else None
                            if cv is None: missing+=1
                            value=f"{value} [cache: {cv if cv is not None else 'NON DISPONIBILE'}]"
                    vals.append(value)
                if any(v is not None for v in vals):
                    while vals and vals[-1] is None: vals.pop()
                    rows.append([n]+vals); width=max(width,len(vals))
            if rows: out.append(table(rows,["Riga"]+[get_column_letter(i) for i in range(1,width+1)]))
            else: out.append("(Foglio vuoto)")
            if formula_count and args.excel=="both": r.warn(f"{ws.title}: {formula_count} formule, {missing} senza valore in cache; nessun ricalcolo")
            elif formula_count: r.warn(f"{ws.title}: formule preservate, non ricalcolate")
        r.stats={"sheets":len(w.worksheets),"cells_read":total}
    finally:
        w.close()
        if cached: cached.close()
    r.warn("Grafici, formattazione, pivot, commenti e macro non ricostruiti")
    r.text="\n\n".join(out); return r

def convert_xls(path,args):
    import xlrd
    r=Result(); out=[]; total=0; w=xlrd.open_workbook(str(path),on_demand=True)
    for s in w.sheets():
        total+=s.nrows*s.ncols
        if total>MAX_CELLS: raise ValueError("Superato limite celle")
        rows=[]
        for i in range(s.nrows):
            vals=[]
            for c in s.row(i):
                if c.ctype==xlrd.XL_CELL_DATE:
                    try: vals.append(xlrd.xldate_as_datetime(c.value,w.datemode).isoformat())
                    except Exception: vals.append(c.value); r.warn(f"{s.name}: data non interpretabile")
                elif c.ctype==xlrd.XL_CELL_BOOLEAN: vals.append(bool(c.value))
                else: vals.append(c.value)
            rows.append([i+1]+vals)
        out.extend([f"## Foglio: {s.name}", table(rows,["Riga"]+[f"Col {i+1}" for i in range(s.ncols)])])
    w.release_resources(); r.stats={"cells_read":total}; r.warn("XLS: lettura dei valori registrati, non delle formule originali")
    r.text="\n\n".join(out); return r

def convert_pptx(path,args):
    from pptx import Presentation
    from pptx.enum.shapes import MSO_SHAPE_TYPE
    p=Presentation(path); r=Result(); out=[]; pics=0
    def shapes(items):
        nonlocal pics
        for s in items:
            if s.shape_type==MSO_SHAPE_TYPE.GROUP: yield from shapes(s.shapes); continue
            if s.has_table:
                yield table([[c.text for c in row.cells] for row in s.table.rows])
            elif s.has_text_frame:
                for para in s.text_frame.paragraphs:
                    if para.text.strip(): yield ("  "*para.level+"- " if para.level else "")+para.text
            elif s.shape_type==MSO_SHAPE_TYPE.PICTURE: pics+=1
            elif s.has_chart: r.warn("Grafico PowerPoint non estratto")
    for i,s in enumerate(p.slides,1):
        if i>args.max_pages: r.warn("Numero slide oltre limite"); break
        out.append(f"## Slide {i}")
        out.extend(shapes(s.shapes))
        if args.notes and s.has_notes_slide:
            txt=s.notes_slide.notes_text_frame.text
            if txt.strip(): out.append("### Note relatore\n\n"+txt)
    if pics: r.warn(f"{pics} immagini non descritte")
    r.stats={"slides":len(p.slides),"pictures":pics};r.text="\n\n".join(out);return r

def html_md(data):
    from lxml import html
    doc=html.fromstring(data,parser=html.HTMLParser(no_network=True,recover=True))
    for el in doc.xpath("//script|//style|//noscript|//iframe|//object|//svg|//template"):
        if el.getparent() is not None: el.drop_tree()
    def inline(el):
        chunks=[el.text or ""]
        for c in el:
            tag=str(c.tag).lower()
            body=inline(c)
            if tag=="a":
                href=c.get("href","")
                # Do not activate javascript/data URLs.
                if href and not re.match(r"(?i)\s*(javascript|data|vbscript):",href): body=f"[{body}]({href.replace(' ','%20')})"
            elif tag in ("b","strong"): body="**"+body+"**"
            elif tag in ("i","em"): body="*"+body+"*"
            elif tag=="br": body="\n"
            elif tag=="img": body=f"[Immagine: {c.get('alt','senza descrizione')}]"
            chunks.extend([body,c.tail or ""])
        return "".join(chunks)
    def walk(el):
        tag=str(el.tag).lower()
        if re.fullmatch(r"h[1-6]",tag): return ["#"*int(tag[1])+" "+inline(el).strip()]
        if tag in ("p","blockquote","pre","figcaption"):
            v=inline(el).strip()
            return [fence(v) if tag=="pre" else v] if v else []
        if tag=="table":
            rr=[]
            for tr in el.xpath(".//tr"):
                rr.append([inline(c).strip() for c in tr.xpath("./td|./th")])
            return [table(rr)] if rr else []
        if tag in ("ul","ol"):
            return [("\n".join(("- " if tag=="ul" else f"{i}. ")+inline(li).strip() for i,li in enumerate(el.xpath("./li"),1)))]
        if tag=="img": return [f"[Immagine: {el.get('alt','senza descrizione')}]"]
        out=[el.text.strip()] if el.text and el.text.strip() else []
        for c in el:
            if str(c.tag).lower() in ("a","span","b","strong","em","i","code"): out.append(inline(c).strip())
            else: out.extend(walk(c))
            if c.tail and c.tail.strip(): out.append(c.tail.strip())
        return out
    body=doc.find("body") if doc.tag=="html" else doc
    return "\n\n".join(walk(body if body is not None else doc))

def convert_epub(path,args):
    from lxml import etree
    import posixpath
    r=Result(); out=[]
    with zipfile.ZipFile(path) as z:
        check_zip(z)
        parser=etree.XMLParser(resolve_entities=False,no_network=True,load_dtd=False)
        container=etree.fromstring(z.read("META-INF/container.xml"),parser)
        opf=container.xpath("//*[local-name()='rootfile']/@full-path")[0]
        package=etree.fromstring(z.read(opf),parser)
        manifest={e.get("id"):e.get("href") for e in package.xpath("//*[local-name()='manifest']/*[local-name()='item']")}
        spine=package.xpath("//*[local-name()='spine']/*[local-name()='itemref']/@idref")
        for i,ref in enumerate(spine,1):
            if i>args.max_pages: r.warn("Capitoli oltre limite");break
            member=posixpath.normpath(posixpath.join(posixpath.dirname(opf),manifest[ref].split("#")[0]))
            out.extend([f"## Sezione {i}",html_md(z.read(member))])
    r.text="\n\n".join(out); r.stats={"spine_items":len(spine)};return r

def convert_image(path,args):
    from PIL import Image, ExifTags
    r=Result(); out=[]
    with Image.open(path) as im:
        if im.width*im.height>50_000_000: raise ValueError("Immagine oltre limite pixel")
        r.stats={"width":im.width,"height":im.height,"format":im.format}
        out.append(f"Dimensioni: {im.width} × {im.height} pixel; formato: {im.format}")
        safe_fields={"DateTime","DateTimeOriginal","Make","Model","Orientation","Software"}
        meta=[]
        for k,v in im.getexif().items():
            name=ExifTags.TAGS.get(k,str(k))
            if name in safe_fields: meta.append([name,str(v)])
        if meta: out.append(table(meta,["Metadato","Valore"]))
    txt,err=ocr_image(path,args)
    if txt: out.append("## Testo OCR\n\n"+txt); r.warn("OCR da verificare")
    elif err: r.warn(err)
    r.warn("Descrizione visiva non automatica; metadati GPS esclusi")
    r.text="\n\n".join(out);return r

def convert_audio(path,args):
    r=Result()
    if not args.audio_model:
        r.warn("Trascrizione non eseguita: indicare un modello faster-whisper locale autorizzato");r.status="unsupported";return r
    from faster_whisper import WhisperModel
    model_path=Path(args.audio_model).resolve()
    if not model_path.is_dir(): raise ValueError("Il modello deve essere una directory locale esistente")
    model=WhisperModel(str(model_path),device="cpu",compute_type="int8",local_files_only=True)
    segments,info=model.transcribe(str(path),language=args.audio_language)
    lines=[]
    for segment in segments:
        lines.append(f"[{segment.start:.2f}–{segment.end:.2f} s] {segment.text.strip()}")
    r.text="\n\n".join(lines);r.stats={"language":info.language,"segments":len(lines)}
    r.warn("Trascrizione automatica: controllare nomi, numeri e termini tecnici");return r

def convert_eml(path,args):
    from email import policy
    from email.parser import BytesParser
    msg=BytesParser(policy=policy.default).parsebytes(path.read_bytes())
    r=Result(); out=[]
    for label in ("Subject","From","To","Date"):
        if msg[label]: out.append(f"{label}: {msg[label]}")
    body=msg.get_body(preferencelist=("plain","html"))
    if body:
        content=body.get_content()
        out.append(html_md(content) if body.get_content_type()=="text/html" else content)
    attachments=[p.get_filename() or "(senza nome)" for p in msg.iter_attachments()]
    if attachments: r.warn("Allegati EML inventariati, non convertiti");out.append("## Allegati\n\n"+"\n".join("- "+a for a in attachments))
    r.text="\n\n".join(out);return r

def convert_zip(path,args,depth):
    if depth>=MAX_DEPTH: raise ValueError("Profondità massima archivi raggiunta")
    r=Result(); out=[]; stats=[]
    with zipfile.ZipFile(path) as z, tempfile.TemporaryDirectory() as d:
        infos=check_zip(z)
        args._expanded+=sum(i.file_size for i in infos)
        args._members+=len(infos)
        if args._expanded>MAX_EXPANDED or args._members>MAX_MEMBERS: raise ValueError("Limite cumulativo archivi superato")
        for index,i in enumerate(infos):
            if i.is_dir(): continue
            p=PurePosixPath(i.filename.replace("\\","/"))
            ext=p.suffix.lower()
            if ext not in SUPPORTED:
                r.warn(f"Elemento non supportato: {i.filename}");continue
            local=Path(d)/f"{index}{ext}"
            with z.open(i) as src,local.open("wb") as dst: shutil.copyfileobj(src,dst)
            child=convert(local,args,depth+1)
            if not child.text.strip() and child.status=="ok": child.warn("Nessun contenuto estratto")
            out.append(f"## Elemento: {i.filename}\n\n"+child.text)
            for w in child.warnings: r.warn(f"{i.filename}: {w}")
            if child.status in ("error","unsupported"): r.warn(f"{i.filename}: {child.status}")
            stats.append({"member":i.filename,"status":child.status,"sha256":hashlib.sha256(local.read_bytes()).hexdigest()})
    r.stats={"members":stats};r.text="\n\n".join(out);return r

def convert(path,args,depth=0):
    r=Result()
    try:
        if depth==0: args._expanded=0;args._members=0
        if not path.is_file() or path.is_symlink(): raise ValueError("Input deve essere file regolare e autorizzato")
        if path.stat().st_size>MAX_FILE: raise ValueError("Dimensione file oltre limite 100 MiB")
        ext=path.suffix.lower()
        if ext in OFFICE_ZIPS:
            with zipfile.ZipFile(path) as z:
                infos=check_zip(z)
                args._expanded+=sum(i.file_size for i in infos);args._members+=len(infos)
                if args._expanded>MAX_EXPANDED or args._members>MAX_MEMBERS: raise ValueError("Limite cumulativo file compressi superato")
        if ext==".pdf": return convert_pdf(path,args)
        if ext==".docx": return convert_docx(path,args)
        if ext in (".xlsx",".xlsm"): return convert_excel(path,args)
        if ext==".xls": return convert_xls(path,args)
        if ext==".pptx": return convert_pptx(path,args)
        if ext==".epub": return convert_epub(path,args)
        if ext==".zip": return convert_zip(path,args,depth)
        if ext in IMAGE: return convert_image(path,args)
        if ext in AUDIO: return convert_audio(path,args)
        if ext==".eml": return convert_eml(path,args)
        if ext in TEXT:
            r.text,enc=readtext(path)
            if enc=="cp1252": r.warn("Codifica Windows-1252 utilizzata come fallback")
        elif ext in (".csv",".tsv"):
            s,enc=readtext(path)
            if enc=="cp1252": r.warn("Codifica Windows-1252 utilizzata")
            delimiter=args.delimiter
            if not delimiter:
                if ext==".tsv": delimiter="\t"
                else:
                    try: delimiter=csv.Sniffer().sniff(s[:8192],delimiters=",;\t|").delimiter
                    except csv.Error: delimiter=",";r.warn("Separatore non identificato: virgola come fallback")
            reader=csv.reader(io.StringIO(s),delimiter=delimiter)
            rows=[]; count=0
            for row in reader:
                count+=len(row)
                if count>MAX_CELLS: raise ValueError("Superato limite celle CSV")
                rows.append(row)
            r.text=(table(rows[1:],rows[0]) if args.csv_header=="present" else table(rows)) if rows else ""
            if rows and any(len(row)!=len(rows[0]) for row in rows): r.warn("CSV con righe di larghezza variabile")
            r.stats={"rows":len(rows),"delimiter":delimiter,"header":args.csv_header}
        elif ext==".json":
            s,enc=readtext(path);json.loads(s,parse_float=Decimal,parse_constant=lambda x: (_ for _ in ()).throw(ValueError("JSON non standard")))
            r.text=fence(s,"json")
        elif ext==".xml":
            s,enc=readtext(path)
            if re.search(r"<!\s*(DOCTYPE|ENTITY)",s,re.I): raise ValueError("DTD o entità XML non ammesse")
            ET.fromstring(s);r.text=fence(s,"xml")
        elif ext in (".html",".htm"):
            s,enc=readtext(path);r.text=html_md(s);r.warn("HTML statico; script e contenuti dinamici non eseguiti")
        else: r.status="unsupported";r.warnings.append(f"Formato {ext or '(senza estensione)'} non supportato")
    except ImportError as e:
        r.status="unsupported";r.warnings.append(f"Dipendenza non disponibile: {e.name}")
    except Exception as e:
        r.status="error";r.warnings.append(f"{type(e).__name__}: {str(e)[:350]}")
    if not r.text.strip() and r.status=="ok":r.warn("Nessun contenuto testuale estratto")
    return r

def finalize(r,path):
    if not r.text.strip() and r.status=="ok":r.warn("Nessun contenuto testuale estratto")
    # Keep extraction clean and put quality data in separate machine-readable file.
    metadata={"engine":"DocuMark Studio","version":VERSION,"source":path.name,
              "sha256":hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() and not path.is_symlink() and path.stat().st_size<=MAX_FILE else None,
              "status":r.status,"warnings":r.warnings,"stats":r.stats,
              "characters":len(r.text)}
    return metadata

def main(argv=None):
    p=argparse.ArgumentParser(description="DocuMark Studio: conversione locale, senza connessioni di rete")
    p.add_argument("inputs",nargs="+",help="File esplicitamente autorizzati")
    p.add_argument("-o","--output",required=True,help="Directory nuova/dedicata per output e report")
    p.add_argument("--excel",choices=["both","formulas","values"],default="both")
    p.add_argument("--ocr",action="store_true");p.add_argument("--ocr-lang",default="ita+eng")
    p.add_argument("--pdf-tables",action=argparse.BooleanOptionalAction,default=True)
    p.add_argument("--notes",action="store_true")
    p.add_argument("--max-pages",type=int,default=MAX_PAGES)
    p.add_argument("--delimiter",choices=[",",";","\t","|"])
    p.add_argument("--csv-header",choices=["present","absent"],default="present")
    p.add_argument("--audio-model",help="Directory modello faster-whisper già installato, nessun download")
    p.add_argument("--audio-language")
    args=p.parse_args(argv)
    if not 1<=args.max_pages<=MAX_PAGES:p.error(f"max-pages deve essere 1..{MAX_PAGES}")
    dest=Path(args.output);dest.mkdir(parents=True,exist_ok=True)
    reports=[]
    for i,f in enumerate(args.inputs,1):
        path=Path(f)
        result=convert(path,args); meta=finalize(result,path)
        stem=re.sub(r"[^\w.-]+","_",path.stem).strip("._")[:100] or "document"
        base=f"{i:03d}_{stem}"
        target=dest/(base+".md"); report=dest/(base+".quality.json")
        suffix=1
        while target.exists() or report.exists():
            target=dest/(f"{base}_{suffix}.md");report=dest/(f"{base}_{suffix}.quality.json");suffix+=1
        if result.status not in ("error","unsupported") and result.text.strip():
            with target.open("x",encoding="utf-8") as o:o.write(result.text.rstrip()+"\n")
            meta["output"]=target.name
        else: meta["output"]=None
        with report.open("x",encoding="utf-8") as o:json.dump(meta,o,ensure_ascii=False,indent=2)
        reports.append(meta)
    summary=dest/"conversion-summary.json"; n=1
    while summary.exists():summary=dest/f"conversion-summary-{n}.json";n+=1
    with summary.open("x",encoding="utf-8") as o:json.dump(reports,o,ensure_ascii=False,indent=2)
    print(json.dumps({"summary":str(summary),"files":len(reports),"status":{s:sum(r["status"]==s for r in reports) for s in ("ok","review","error","unsupported")}},ensure_ascii=False))
    return 2 if any(r["status"] in ("error","unsupported") for r in reports) else 0
if __name__=="__main__":sys.exit(main())
