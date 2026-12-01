[← Chapter 12](12-rag.md) · [Contents](../README.md#chapters) · [Chapter 14 →](14-multimodal.md)

# Chapter 13 · Messy PDFs: tables that cross pages and headers that lie

*Asked in: PwC · Stage 1 · Q8*

> How would you extract useful information from messy PDFs with tables, charts, and multi-page dependencies, then make it searchable through [RAG](glossary.md#g-rag "A way of answering questions where the system first retrieves the relevant passages from your own documents, then the AI writes an answer using only those, with references.")?

> **📁 The case file · Chapter 13** · fund stage: **Read**
>
> **The business problem:** Broker statements, trade confirmations and company reports arrive as PDFs, with tables spread across pages and charts saved as pictures.
>
> **What this chapter builds:** A document-reading step that keeps tables intact across pages, removes repeated headers and footers, reads scanned pages, and records the page number of everything it extracts.
>
> **Goes in → comes out:** PDF files → clean text and tables, each with its page number
>
> **Why it matters to Optional Stopping:** If documents are read wrongly at the start, every answer built on them is wrong.
>
> **Next:** Chapter 14: reading charts and images.
>
> **My update for the tech lead, in plain language:** *Most bad answers traced back to the documents being read badly in the first place, so I've fixed the reading step: tables stay intact across pages, repeated headers are removed and every piece keeps its page number. I'll [monitor](glossary.md#g-monitoring "Continuously measuring a live system, its inputs and its results, with alerts when something moves outside the normal range.") how well each new document type is read, because a new layout from a supplier is the most common way this breaks.*

New words in this chapter, explained in the glossary:[Retrieval-augmented generation (RAG)](glossary.md#g-rag)[Monitoring and alerts](glossary.md#g-monitoring)[Multimodal model, OCR and vision-language model](glossary.md#g-multimodal)[Parsing](glossary.md#g-parse)[Large language model (LLM)](glossary.md#g-llm)[Vision-language model (VLM) and visual tokens](glossary.md#g-vlm)[Chunking](glossary.md#g-chunk)[Parent–child retrieval, overlap and breadcrumbs](glossary.md#g-parentchild)[Hallucination](glossary.md#g-hallucination)[Golden set (evaluation set)](glossary.md#g-golden)

The prime broker's monthly statement was a 40-page PDF. The positions table ran across nine pages, the running header "CONFIDENTIAL" appeared 40 times, and a chart of exposure by sector existed only as pixels. Naive text extraction produced soup: rows separated from their column names, and the header showing up as the most "relevant" sentence in the corpus.

![Linear B: the tablets that were spreadsheets](../art/pdfs.svg)

> **The muse: Linear B: the tablets that were spreadsheets.** When Arthur Evans dug up thousands of clay tablets at Knossos in 1900, nobody could read the script he named Linear B. Alice Kober spent years building grids of how signs changed their endings, without knowing a single sound. In 1952 the architect Michael Ventris used her grids to show it was an early form of Greek. The great revelation was how ordinary the tablets were: inventories. Sheep, oil, wheat, bronze, chariot wheels. Rows, columns and totals. A palace's books.
>
> **The bridge.** The fund's documents are Linear B with better printing: prime-broker statements, trade confirms, broker research tables. The meaning lives in the grid, not the words. Pull the text out naively and you get Evans's problem: signs without structure. Parse the layout first, stitch tables that run across pages, keep each value with its column header, and you can read the ledger again.

![Sketch after Portrait of the Merchant Georg Gisze](../art/paintings/pdfs.svg)

> **The painting (add-on): *Portrait of the Merchant Georg Gisze***, Hans Holbein the Younger, 1532, Gemäldegalerie, Berlin.
>
> Georg Gisze was a German merchant at the Steelyard, the Hanseatic trading house in London. Holbein painted him surrounded by the tools of his trade: letters tucked into wooden slats on the wall, a set of scales, seals, a ledger, writing implements, a glass vase of carnations. His business is literally pinned up around him in documents.
>
> **In the picture.** The fund's business arrives the same way, as documents: confirms, statements, schedules, filings. A good parser does what Gisze's wall does: keeps each document in its own slot and knows what kind it is. I've labelled the letters as typed blocks (text, table, figure), each with its page number, because retrieval can't recover what parsing lost.

### A PDF is not a document, it's a drawing

> **💡 In plain words**
>
> A PDF doesn't store "a paragraph" or "a table". It stores instructions like "draw this letter at this position on the page". The structure has to be reconstructed, and if that's done badly, every later step works from rubbish.
>
> The table lists common problems and fixes, in plain terms. **Several columns:** use tools that understand page layout. **Scanned pages with no text:** detect them and read them with [OCR](glossary.md#g-multimodal "A multimodal model handles more than one kind of input, such as text and images, together. OCR turns pictures of text into text. A vision-language model can describe and answer questions about images."), noting how confident the reading was. **Tables:** extract them as proper rows, and store them three ways: as a table for the AI to read, as sentences for search, and in a database for totals. **Tables across pages:** join them back together. **Charts:** ask an image-reading AI to describe them and pull out the numbers, marked as estimates. **Repeated headers and footers:** remove them, or they pollute search. **References like "see Schedule 2":** keep track of where each piece sits and fetch referenced sections when needed.
>
> Rosa's version: before checking a supplier's crumpled invoice, she works out which column is which and staples page two to page one.

A PDF stores glyphs at coordinates, not paragraphs and tables. Reconstructing structure is the job, and garbage in at [parse](glossary.md#g-parse "Reading a document's structure correctly: which parts are headings, paragraphs, tables and figures, and in what order.") time is garbage out of retrieval, however good your embedder.

| Problem                                                 | Approach                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|---------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Reading order, multi-column layouts                     | Layout-aware parsers: PyMuPDF and pdfplumber for digital PDFs; layout models and services (Azure AI Document Intelligence, AWS Textract, Google Document AI, Docling, Unstructured) for complex ones                                                                                                                                                                                                                                                                                                                        |
| Scanned pages with no text layer                        | Detect empty text, then OCR. Keep the OCR confidence as metadata.                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Tables                                                  | Extract as structured rows. Store them as Markdown for the [LLM](glossary.md#g-llm "An AI model trained on enormous amounts of text to predict the next piece of text. That simple skill, at scale, lets it answer questions, summarise and write."), as row-sentences for retrieval ("TRD-00007: AAPL, sell, notional \$56,433"), and in SQL for totals and filters.                                                                                                                                                       |
| Tables spanning pages                                   | Stitch: same column count, starts at the top of the next page, repeated header dropped.                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Charts and images                                       | Crop the region and send it to a [vision-language model](glossary.md#g-vlm "A language model that can also look at images. The image is cut into small squares (patches); each is turned into numbers and handed to the language model as if it were a word: a 'visual token'.") for a caption plus the underlying numbers, stored as a "figure" [chunk](glossary.md#g-chunk "Cutting long documents into smaller passages so the right piece can be found and handed to the AI.") with its page. Flag it as derived.       |
| Running headers, footers, page numbers                  | Remove lines that repeat on most pages. Otherwise they dominate similarity.                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Multi-page dependencies ("see Schedule 2", definitions) | Keep the section hierarchy as a [breadcrumb](glossary.md#g-parentchild "Refinements to chunking. Overlap repeats a little text between neighbouring chunks so nothing is cut in half. Breadcrumbs attach the section title to each chunk. Parent–child retrieval searches small chunks but hands the AI the bigger section they came from.") on every chunk. Link cross-references as metadata and pull the referenced chunk at query time. Use parent–child retrieval: match small chunks, read the larger parent section. |

### The code: stitched tables, stripped boilerplate, page provenance

```python
# Messy PDFs: text, tables that span pages, running headers, page-level provenance
import re
import sys
from collections import Counter
import pdfplumber

def to_markdown(rows):
    rows = [[(c or "").replace("\n", " ").strip() for c in r] for r in rows]
    md = ["| " + " | ".join(rows[0]) + " |", "|" + " --- |" * len(rows[0])]
    return "\n".join(md + ["| " + " | ".join(r) + " |" for r in rows[1:]])

def extract(path):
    pages, tables = [], []
    with pdfplumber.open(path) as pdf:
        for pno, page in enumerate(pdf.pages, start=1):
            found = page.find_tables()   # borderless? table_settings={"vertical_strategy": "text"}
            boxes = [t.bbox for t in found]
            inside = lambda o: any(b[0] <= o["x0"] and o["x1"] <= b[2] and
                                   b[1] <= o["top"] and o["bottom"] <= b[3] for b in boxes)
            text = page.filter(lambda o: not inside(o)).extract_text() or ""
            pages.append((pno, text.splitlines()))       # no text layer? -> OCR this page
            for t in found:
                rows, prev = t.extract(), tables[-1] if tables else None
                continues = (prev and prev["end"] == pno - 1 and len(rows[0]) == len(prev["rows"][0])
                             and t.bbox[1] < 0.2 * page.height)   # starts at the top of the page
                if continues:
                    if rows[0] == prev["rows"][0]:
                        rows = rows[1:]                  # repeated header row
                    prev["rows"] += rows; prev["end"] = pno
                else:
                    tables.append({"rows": rows, "start": pno, "end": pno})
    # Running headers/footers repeat on most pages: drop them, they poison retrieval
    seen = Counter(line for _, lines in pages for line in set(lines))
    boiler = {l for l, c in seen.items() if c >= max(2, 0.6 * len(pages))}
    keep = lambda l: l not in boiler and not re.fullmatch(r"Page \d+ of \d+", l)
    blocks = [{"type": "text", "pages": [pno], "content": "\n".join(filter(keep, lines))}
              for pno, lines in pages if any(map(keep, lines))]
    blocks += [{"type": "table", "pages": list(range(t["start"], t["end"] + 1)),
                "content": to_markdown(t["rows"])} for t in tables]
    # Charts: render the region (page.to_image) and ask a vision model for a caption
    # plus the underlying numbers; store that as a "figure" block with its page.
    return blocks

for b in extract(sys.argv[1] if len(sys.argv) > 1 else "pb_statement.pdf"):
    rows = b["content"].count("\n") - 1 if b["type"] == "table" else None
    print(b["type"], "pages", b["pages"], f"{rows} data rows" if rows else repr(b["content"][:70]))
```

📄 [`code/13-pdfs/c13_pdf.py`](../code/13-pdfs/c13_pdf.py). Output when run:

    text pages [1] 'Section 4. Trades settled in the quarter\nThe table below lists all tra'
    text pages [3] 'Section 5. Margin terms\nInitial margin is 15% of gross notional, risin'
    table pages [1, 2] 70 data rows

Run on a three-page test PDF I generated: a 70-row table that spans pages 1–2 with a repeated header, plus running headers and footers on every page. The stitched table keeps all 70 rows and the boilerplate is gone.

### ⚖️ The trade-off card

**Why this**

Splitting documents into typed pieces (text, table, figure), each with its page number, is what makes references and table questions possible. Simple rule-based reading is cheap and predictable; heavier AI reading is used only for pages that need it.

**Where it breaks**

- Tables without borders or with merged cells.
- Rotated pages and handwriting.
- Numbers read from chart images are approximate.
- AI readers can invent numbers, so their output must be checked.

**How you'd know it's getting worse**

- Per-document checks: text per page, empty pages, tables found, scanning confidence.
- An alert when a new document layout looks different from normal.
- A small set of tables checked cell by cell.

#### ⚙️ The technical version, for the interview

**Why this**

Typed blocks (text, table, figure), each with page provenance, are what make citations and table questions possible. Rule-based parsers are cheap and deterministic. Escalate to layout models or VLMs only for the pages that need them.

**Where it breaks**

- Borderless or merged-cell tables.
- Rotated pages.
- Handwriting.
- Values read off chart images are approximate.
- VLM extraction can [hallucinate](glossary.md#g-hallucination "When an AI model states something false with confidence, often a plausible-sounding detail it made up.") numbers, so validate it (Chapter 19).

**How you'd know it's getting worse**

- Per-document parse metrics: characters per page, share of empty pages, table count, OCR confidence.
- An alert when a new template's stats break the norm.
- A small [golden set](glossary.md#g-golden "A fixed collection of test questions with known correct answers, used to measure an AI system every time something changes.") of tables checked cell by cell.

### 🎤 Say it in the room

> "I treat parsing as the foundation, because retrieval can't recover what parsing lost. I route documents. Digital PDFs go through a layout-aware parser. Pages with no text layer go to OCR. Complex layouts go to a document-AI service or a vision model. I emit typed blocks with page numbers: text, tables and figures. Tables get stitched across pages and stored three ways: Markdown for the LLM, row-sentences for retrieval, and SQL for aggregation. Charts get a VLM caption plus extracted numbers, flagged as derived. I strip repeating headers and footers, and keep section breadcrumbs and cross-reference links so multi-page context survives chunking. Then I monitor parse quality per document, because a new template silently breaking is the most common failure."

### Follow-ups they'll ask

How would you answer "total gross exposure to energy names in Q3"?  
Not with vector search. Route aggregation questions to the structured table copy (text-to-SQL or a tool), and cite the source table.

Vision model on every page?  
It's expensive and slower, and it can hallucinate. Use it where cheaper parsers fail (low text density, figures, complex tables) and validate its output.

---
[← Chapter 12](12-rag.md) · [Contents](../README.md#chapters) · [Chapter 14 →](14-multimodal.md)
