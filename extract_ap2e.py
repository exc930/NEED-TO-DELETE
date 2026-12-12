"""Break OpenStax Anatomy & Physiology 2e (Pressbooks PDF) into passages.

Each passage keeps: book, chapter, section, subheading, kind (text / figure / feature),
feature label (e.g. "Everyday Connection"), printed page, PDF page and text.
"""
import json, re, sys
import pymupdf

PDF, OUTLINE, OUT, TOC = sys.argv[1:5]
BOOK = {"id": "ap2e", "title": "Anatomy & Physiology 2e", "publisher": "OpenStax",
        "license": "CC BY-SA 4.0", "topic": "anatomy-physiology", "kind": "textbook"}

outline = json.load(open(OUTLINE))
chapters, sections = [], []
for o in outline:
    if o["pdf_page"] is None:
        continue
    if o["depth"] == 0:
        m = re.match(r"(\d+)\.\s*(.*)", o["title"])
        chapters.append({"num": m.group(1) if m else None, "title": m.group(2) if m else o["title"],
                         "pdf_page": o["pdf_page"]})
    else:
        m = re.match(r"(\d+\.\d+)\s*(.*)", o["title"])
        sections.append({"num": m.group(1) if m else None, "title": m.group(2) if m else o["title"],
                         "pdf_page": o["pdf_page"]})

def last_at(items, pdf_page):
    cur = None
    for it in items:
        if it["pdf_page"] <= pdf_page:
            cur = it
        else:
            break
    return cur

FIRST = next(c["pdf_page"] for c in chapters if c["num"] == "1")
LAST = next(c["pdf_page"] for c in chapters if c["title"].startswith("Accessibility")) - 1
SKIP_CHAPTERS = {"Contents", "New Edition Summary of Changes", "Appendix B. Chemical Abbreviations and Equations",
                 "Appendix C. Tables by Chapter", "Appendix D. Activity Overview", "Appendix E. Content Mapping"}

def clean(lines):
    text = ""
    for ln in lines:
        ln = ln.strip()
        if not ln:
            continue
        if text.endswith("-") and ln[:1].islower() and not text.endswith(" -"):
            text = text[:-1] + ln
        else:
            text = (text + " " + ln) if text else ln
    text = re.sub(r"\s+", " ", text).replace(" ,", ",").strip()
    return text

doc = pymupdf.open(PDF)
passages = []
open_para = None   # last body paragraph, may continue on the next page
sub = None
feature = None
section_seen = None

for pno in range(FIRST, LAST + 1):
    page = doc[pno - 1]
    ch = last_at(chapters, pno)
    if ch is None or ch["title"] in SKIP_CHAPTERS:
        continue
    sec = last_at([s for s in sections if s["pdf_page"] >= ch["pdf_page"]], pno)
    if sec is not section_seen:
        sub, feature, section_seen = None, None, sec
    printed = None
    blocks = []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        lines, fonts, sizes = [], [], []
        for l in b["lines"]:
            t = "".join(s["text"] for s in l["spans"])
            if t.strip():
                lines.append(t)
                fonts.append(l["spans"][0]["font"])
                sizes.append(max(s["size"] for s in l["spans"]))
        if not lines:
            continue
        text = clean(lines)
        font, size = fonts[0], max(sizes)
        if text.startswith("Access for free at openstax.org") or re.match(r"Glossary\s", text):
            continue                                       # footer; inline glossary pop-ups (kept in the Glossary)
        m = re.fullmatch(r"(\d{1,4})\s*\|\s*.+|.+\|\s*(\d{1,4})", text)
        if m and font.startswith("Raleway") and size < 10:
            printed = int(m.group(1) or m.group(2))
            continue
        blocks.append((text, font, size))

    if ch["title"] == "Glossary":                               # term block, then its definition
        term = None
        for text, font, size in blocks:
            if font.startswith("EncodeSans"):
                term = text
            elif term and not (font.startswith("Raleway") and size >= 11):
                passages.append({"book": BOOK["id"], "chapter": None, "chapter_title": "Glossary",
                                 "section": None, "section_title": "Glossary", "subheading": term,
                                 "kind": "glossary", "feature": None, "page": printed, "pdf_page": pno,
                                 "text": f"{term}: {text}"})
                term = None
            elif passages and passages[-1]["kind"] == "glossary" and not term and not font.startswith("Raleway"):
                passages[-1]["text"] += " " + text            # definition carried over from previous page
        for rec in passages[::-1]:
            if rec["pdf_page"] != pno:
                break
            rec["page"] = rec["page"] or printed
        continue

    first_body_on_page = True
    in_popup = False
    for text, font, size in blocks:
        if text == "Glossary":                                  # inline glossary pop-ups (already in the Glossary)
            in_popup = True
            continue
        if in_popup and text[:1].islower():
            continue
        in_popup = False
        if font.startswith("Raleway") and size >= 17:          # section / chapter title
            sub, feature, open_para = None, None, None
            continue
        if font.startswith("Raleway") and 14 <= size < 17:     # subheading
            sub, feature, open_para = text, None, None
            continue
        if font.startswith("Raleway") and 11 <= size < 14:     # feature box heading
            feature, open_para = text, None
            continue
        if font.startswith("EncodeSans"):                      # figure caption (labels inside drawings are dropped)
            if not text.startswith(("Figure", "Table")) and len(text) < 80:
                continue
            kind = "figure"
        elif feature and size < 8.6:                           # feature boxes use smaller body type
            kind = "feature"
        else:
            kind, feature = "text", None
        unfinished = open_para is not None and open_para["kind"] == kind \
            and not re.search(r"[.?!:”\")]$", open_para["text"])
        if kind != "figure" and unfinished and (first_body_on_page or text[:1].islower()):
            open_para["text"] += " " + text                    # paragraph continues from previous page
            open_para["page_end"] = printed
            first_body_on_page = False
            continue
        if kind != "figure":
            first_body_on_page = False
        rec = {
            "book": BOOK["id"],
            "chapter": ch["num"], "chapter_title": ch["title"],
            "section": sec["num"] if sec else None, "section_title": sec["title"] if sec else None,
            "subheading": sub, "kind": kind, "feature": feature if kind == "feature" else None,
            "page": printed, "pdf_page": pno, "text": text,
        }
        passages.append(rec)
        open_para = rec if kind != "figure" else open_para

    for rec in passages[::-1]:          # pages whose number appears only in the footer
        if rec["pdf_page"] != pno:
            break
        if rec["page"] is None:
            rec["page"] = printed

for i, p in enumerate(passages):
    p["id"] = f"{BOOK['id']}-{i:06d}"

with open(OUT, "w") as f:
    for p in passages:
        f.write(json.dumps(p, ensure_ascii=False) + "\n")

toc = {"book": BOOK, "chapters": []}
for c in chapters:
    if c["title"] in SKIP_CHAPTERS or c["title"].startswith("Accessibility"):
        continue
    secs = [s for s in sections if s["pdf_page"] >= c["pdf_page"]
            and (not any(c2["pdf_page"] > c["pdf_page"] and c2["pdf_page"] <= s["pdf_page"] for c2 in chapters))]
    toc["chapters"].append({"num": c["num"], "title": c["title"],
                            "sections": [{"num": s["num"], "title": s["title"]} for s in secs]})
json.dump(toc, open(TOC, "w"), ensure_ascii=False, indent=1)
print(len(passages), "passages")
