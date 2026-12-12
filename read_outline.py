import sys, pypdf, json
r=pypdf.PdfReader(sys.argv[1])
out=[]
def walk(items, depth=0):
    for it in items:
        if isinstance(it, list): walk(it, depth+1)
        else:
            try: pg=r.get_destination_page_number(it)+1
            except Exception: pg=None
            out.append({'depth':depth,'title':it.title.strip(),'pdf_page':pg})
walk(r.outline)
json.dump(out,open(sys.argv[2],'w'),indent=0)
