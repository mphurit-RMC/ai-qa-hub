from io import BytesIO
from pathlib import Path
import pandas as pd
from pypdf import PdfReader
from docx import Document
from pptx import Presentation

MAX_CHARS = 120_000

def extract_file(name: str, data: bytes) -> str:
    ext = Path(name).suffix.lower()
    out = []
    if ext == ".pdf":
        reader = PdfReader(BytesIO(data))
        for i, page in enumerate(reader.pages, 1):
            out.append(f"[Page {i}]\n{page.extract_text() or ''}")
    elif ext == ".docx":
        doc = Document(BytesIO(data))
        out.extend(p.text for p in doc.paragraphs if p.text.strip())
        for ti, table in enumerate(doc.tables, 1):
            out.append(f"[Table {ti}]")
            for row in table.rows:
                out.append(" | ".join(c.text.replace("\n", " / ") for c in row.cells))
    elif ext in (".xlsx", ".xlsm"):
        xls = pd.ExcelFile(BytesIO(data))
        for sheet in xls.sheet_names:
            df = pd.read_excel(BytesIO(data), sheet_name=sheet, header=None)
            out.append(f"[Sheet: {sheet}]\n{df.fillna('').to_string(index=False, header=False)}")
    elif ext == ".csv":
        df = pd.read_csv(BytesIO(data))
        out.append(df.to_string(index=False))
    elif ext == ".pptx":
        prs = Presentation(BytesIO(data))
        for i, slide in enumerate(prs.slides, 1):
            out.append(f"[Slide {i}]")
            for shape in slide.shapes:
                if hasattr(shape, "text") and shape.text.strip():
                    out.append(shape.text)
                if getattr(shape, "has_table", False):
                    for row in shape.table.rows:
                        out.append(" | ".join(cell.text for cell in row.cells))
    elif ext in (".txt", ".md"):
        out.append(data.decode("utf-8", errors="replace"))
    else:
        raise ValueError(f"Unsupported file type: {ext}")
    text = "\n\n".join(out).strip()
    if not text:
        raise ValueError("No extractable text found. Scanned PDFs need OCR before review.")
    return text[:MAX_CHARS]