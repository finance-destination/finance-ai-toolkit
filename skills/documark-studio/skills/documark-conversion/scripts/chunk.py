#!/usr/bin/env python3
"""Lossless line-oriented segmentation with source reference, no remote calls."""
import argparse, hashlib, json, re
from pathlib import Path

def segment(text, max_chars):
    chunks=[]; lines=[]; header=""; start=1; current_header=""
    def flush():
        nonlocal lines,start
        if lines:
            chunks.append((start,start+len(lines)-1,current_header,"\n".join(lines)))
            start+=len(lines);lines=[]
    for line in text.splitlines():
        if re.match(r"^#{1,6} ",line):
            flush();header=line.lstrip("# ").strip();current_header=header
        if lines and sum(len(x)+1 for x in lines)+len(line)>max_chars:
            flush();current_header=header
        # A long individual line is deliberately left intact; reported in JSON.
        lines.append(line)
    flush();return chunks

def main():
    p=argparse.ArgumentParser()
    p.add_argument("markdown");p.add_argument("quality");p.add_argument("-o",required=True)
    p.add_argument("--max-chars",type=int,default=3500)
    args=p.parse_args()
    if not 200<=args.max_chars<=100000:p.error("max-chars deve essere 200..100000")
    text=Path(args.markdown).read_text(encoding="utf-8")
    meta=json.loads(Path(args.quality).read_text(encoding="utf-8"))
    digest=meta.get("sha256") or hashlib.sha256(text.encode()).hexdigest()
    with Path(args.o).open("x",encoding="utf-8") as file:
        for i,(start,end,section,content) in enumerate(segment(text,args.max_chars),1):
            ident=hashlib.sha256(f"{digest}:{start}:{end}:{content}".encode()).hexdigest()[:24]
            obj={"id":ident,"source":meta.get("source"),"source_sha256":meta.get("sha256"),"source_status":meta.get("status"),"part":i,"line_start":start,"line_end":end,"section":section,"text":content,"over_target":len(content)>args.max_chars}
            file.write(json.dumps(obj,ensure_ascii=False)+"\n")
if __name__=="__main__":main()
