# Study material

Nursis answers and searches only what is in here.

```
content/
  anatomy-physiology/
    textbook/   full textbook PDFs (with chapters and page numbers)
    systems/    one PDF per body system (muscular, skeletal, …)
    index/      passages extracted from the PDFs (what Search and Ask use)
```

New topics get their own folder the same way (`fundamentals/`, `med-surg/`, `pharmacology/`, `psych/`).

**PDFs are not committed.** Textbooks are copyrighted, and this repository is public, so `*.pdf` is ignored by git. Keep the PDFs locally (or in private storage); only the extracted index the app builds from them belongs in the repo, and only if the repository is private.

## Index format

`index/<book>.passages.jsonl` — one passage per line:

```json
{"id": "ap2e-010412", "book": "ap2e", "chapter": "19", "chapter_title": "The Cardiovascular System: The Heart",
 "section": "19.1", "section_title": "Heart Anatomy", "subheading": "Internal Structure of the Heart",
 "kind": "text", "feature": null, "page": 1134, "pdf_page": 1148, "text": "After exchange of gases ..."}
```

- `kind`: `text` (main text), `feature` (boxes such as Learning Objectives, Everyday Connection, Review Questions — label in `feature`), `figure` (captions), `glossary` (term: definition).
- `page` is the printed page number; `pdf_page` is the page in the PDF file.
- `index/<book>.toc.json` lists chapters and sections.

Built with `tools/extract_ap2e.py` (A&P 2e). OpenStax content is openly licensed and may be committed with credit; Potter & Perry content must never be committed.
