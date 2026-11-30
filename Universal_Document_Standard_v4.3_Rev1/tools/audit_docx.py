#!/usr/bin/env python3
"""Read-only structural audit. Python 3 stdlib. Not a rendering/content verifier."""
import argparse, collections, json, zipfile, xml.etree.ElementTree as ET
from pathlib import Path
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
M='{http://schemas.openxmlformats.org/officeDocument/2006/math}'
P='{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}'
a=argparse.ArgumentParser(description=__doc__); a.add_argument('docx',type=Path); a.add_argument('--font',default='Noto Sans KR'); args=a.parse_args()
with zipfile.ZipFile(args.docx) as z:
    d=ET.fromstring(z.read('word/document.xml'))
    font_parts={}; mismatches=[]
    for n in z.namelist():
        if not n.startswith('word/') or not n.endswith('.xml'): continue
        try: t=ET.fromstring(z.read(n))
        except ET.ParseError: continue
        rf=list(t.iter(W+'rFonts'))
        if not rf: continue
        c=collections.Counter(tuple(e.get(W+k,'(unset)') for k in ('ascii','hAnsi','eastAsia','cs')) for e in rf)
        font_parts[n]=[{'slots':list(k),'count':v} for k,v in c.items()]
        for k,v in c.items():
            if any(x!=args.font for x in k): mismatches.append({'part':n,'slots':list(k),'count':v})
    math=[''.join(e.text or '' for e in m.iter(M+'t')) for m in d.iter(M+'oMath')]
    tables=list(d.iter(W+'tbl'))
    footer_fields=[]
    for n in z.namelist():
        if n.startswith('word/footer') and n.endswith('.xml'):
            t=ET.fromstring(z.read(n)); footer_fields.extend(e.get(W+'instr','') for e in t.iter(W+'fldSimple')); footer_fields.extend(e.text or '' for e in t.iter(W+'instrText'))
    result={'file':str(args.docx.name),'tables':len(tables),'drawings':len(list(d.iter(W+'drawing'))),'media_files':sum(n.startswith('word/media/') for n in z.namelist()),'math_objects':len(math),'math_text_for_review':math,'tables_with_header':sum(any(True for _ in t.iter(W+'tblHeader')) for t in tables),'explicit_font_slots':font_parts,'explicit_font_mismatches':mismatches,'footer_fields':footer_fields,'limitations':['Only explicit w:rFonts inspected; inherited/effective fonts, fonts inside images and renderer substitutions require separate review.','Equation text is not semantic verification.','No source content mapping or page layout verification.']}
    print(json.dumps(result,ensure_ascii=False,indent=2))
