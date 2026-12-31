#!/usr/bin/env python3
"""Synthetic end-to-end regression suite. No network or user files."""
from pathlib import Path
import tempfile, json, zipfile, subprocess, sys
from docx import Document
from pptx import Presentation
from pptx.util import Inches
from openpyxl import Workbook
from reportlab.pdfgen import canvas
from PIL import Image, ImageDraw

def main():
    here=Path(__file__).parent
    with tempfile.TemporaryDirectory() as td:
        root=Path(td); out=root/"output"; sources=[]; expected={}
        def add(name,needle):
            f=root/name;sources.append(str(f));expected[name]=needle;return f
        f=add("financial.pdf","Ricavi 2026"); c=canvas.Canvas(str(f));c.drawString(72,720,"Ricavi 2026: 26978");c.showPage();c.drawString(72,720,"EBITDA 1234");c.save()
        f=add("procedure.docx","Riconciliazione"); d=Document();d.add_heading("Riconciliazione",1);d.add_paragraph("Importo negativo: -125,50 EUR");t=d.add_table(rows=2,cols=2);t.cell(0,0).text="Conto";t.cell(1,1).text="-125,50";d.save(f)
        f=add("budget.xlsx","=A2+B2");w=Workbook();s=w.active;s.title="Budget";s.append(["A","B","Totale"]);s.append([120,-25,"=A2+B2"]);w.create_sheet("Riservato").sheet_state="hidden";w.save(f)
        f=add("slides.pptx","Controllo");pr=Presentation();slide=pr.slides.add_slide(pr.slide_layouts[6]);slide.shapes.add_textbox(Inches(1),Inches(1),Inches(5),Inches(1)).text="Controllo mensile";pr.save(f)
        add("input.csv","-125,50").write_text("conto;importo\n1001;-125,50\n",encoding="utf-8")
        add("input.tsv","ABC").write_text("codice\tvalore\nABC\t-23\n",encoding="utf-8")
        add("input.json","123.4500").write_text('{"importo":123.4500}',encoding="utf-8")
        add("input.xml","-125.50").write_text("<conto><valore>-125.50</valore></conto>",encoding="utf-8")
        add("input.html","## Procedura").write_text("<html><body><h2>Procedura</h2><p>Saldo</p><script>doNotExecute()</script><table><tr><td>12</td></tr></table></body></html>",encoding="utf-8")
        add("input.md","## Sintesi").write_text("## Sintesi\n- Testo",encoding="utf-8")
        add("subtitle.vtt","00:00:01.000").write_text("WEBVTT\n\n00:00:01.000 --> 00:00:02.000\nTesto",encoding="utf-8")
        add("email.eml","Testo e-mail").write_text("Subject: Prova\nFrom: a@example.invalid\nTo: b@example.invalid\n\nTesto e-mail",encoding="utf-8")
        f=add("image.png","320");im=Image.new("RGB",(320,100),"white");ImageDraw.Draw(im).text((20,30),"TEST 123",fill="black");im.save(f)
        f=add("archive.zip","File nello ZIP");z=zipfile.ZipFile(f,"w");z.writestr("a/file.txt","File nello ZIP");z.close()
        f=add("ebook.epub","Capitolo sintetico")
        with zipfile.ZipFile(f,"w") as z:
            z.writestr("META-INF/container.xml",'<container xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OPS/book.opf"/></rootfiles></container>')
            z.writestr("OPS/book.opf",'<package xmlns="http://www.idpf.org/2007/opf"><manifest><item id="c" href="c.xhtml"/></manifest><spine><itemref idref="c"/></spine></package>')
            z.writestr("OPS/c.xhtml","<html><body><h1>Capitolo sintetico</h1></body></html>")
        cmd=[sys.executable,str(here/"convert.py"),*sources,"-o",str(out)]
        run=subprocess.run(cmd,capture_output=True,text=True,check=True)
        summary=json.loads((out/"conversion-summary.json").read_text())
        for entry in summary:
            assert entry["status"] in ("ok","review"),entry
            md=(out/entry["output"]).read_text()
            assert expected[entry["source"]] in md,(entry,md)
            if entry["source"]=="budget.xlsx":
                assert "NON DISPONIBILE" in md and "nascosto" not in md and "(hidden)" in md and "-25" in md,md
            if entry["source"]=="input.html":assert "doNotExecute" not in md
            if entry["source"]=="financial.pdf":assert "Pagina 2" in md and "EBITDA 1234" in md
        print(f"PASS: {len(summary)} conversioni sintetiche, contenuti attesi verificati")
        # Expected failure without overwriting outputs and no traversal extraction.
        bad=root/"bad.zip"
        with zipfile.ZipFile(bad,"w") as z:z.writestr("../escape.txt","unsafe")
        xml=root/"bad.xml";xml.write_text('<!DOCTYPE a [<!ENTITY x SYSTEM "file:///etc/passwd">]><a>&x;</a>')
        failure=subprocess.run([sys.executable,str(here/"convert.py"),str(bad),str(xml),"-o",str(root/"bad")],capture_output=True,text=True)
        assert failure.returncode==2,failure.stdout
        errs=json.loads((root/"bad"/"conversion-summary.json").read_text())
        assert all(e["status"]=="error" and e["output"] is None for e in errs)
        assert not (root/"escape.txt").exists()
        print("PASS: ZIP traversal e DTD XML rifiutati")
        entry=next(e for e in summary if e["source"]=="budget.xlsx")
        md=out/entry["output"]; quality=md.with_suffix(".quality.json"); chunks=root/"chunks.jsonl"
        subprocess.run([sys.executable,str(here/"chunk.py"),str(md),str(quality),"-o",str(chunks),"--max-chars","200"],check=True)
        rr=[json.loads(line) for line in chunks.read_text().splitlines()]
        assert rr and all(r["source_sha256"]==entry["sha256"] for r in rr)
        assert "\n".join(r["text"] for r in rr)==md.read_text().rstrip("\n")
        print("PASS: segmentazione RAG con provenienza e ricomposizione linee")
        # Repeat same input: no overwrite.
        old=md.read_bytes()
        subprocess.run([sys.executable,str(here/"convert.py"),str(root/"budget.xlsx"),"-o",str(out)],capture_output=True,check=True)
        assert md.read_bytes()==old
        print("PASS: conservazione output esistenti")
if __name__=="__main__":main()
