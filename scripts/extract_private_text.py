#!/usr/bin/env python3
"""Index and extract text from the private slide/poster archive.

Reads every pptx/docx/pdf/xlsx under data/private/archive (a symlink or copy of
your local slides folder) and writes:

  data/private/extracted/<relative path>.md   one text file per source document
  data/private/manifest.csv                   year, path, type, size, slides, chars

Everything under data/private is git-ignored. Do not commit its contents.

Requires: pip install -r requirements.txt  (python-pptx, python-docx, openpyxl)
and poppler's `pdftotext` for PDFs.
"""
from __future__ import annotations

import csv
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "private" / "archive"
OUT = ROOT / "data" / "private" / "extracted"
MANIFEST = ROOT / "data" / "private" / "manifest.csv"


def pptx_text(p: pathlib.Path) -> tuple[str, int]:
    from pptx import Presentation

    prs = Presentation(str(p))
    parts = []
    for i, slide in enumerate(prs.slides, 1):
        lines = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                t = shape.text_frame.text.strip()
                if t:
                    lines.append(t)
            if getattr(shape, "has_table", False) and shape.has_table:
                for row in shape.table.rows:
                    lines.append(" | ".join(c.text.strip() for c in row.cells))
        if slide.has_notes_slide:
            n = slide.notes_slide.notes_text_frame.text.strip()
            if n:
                lines.append(f"[notes] {n}")
        parts.append(f"## Slide {i}\n" + "\n".join(lines))
    return "\n\n".join(parts), len(prs.slides)


def docx_text(p: pathlib.Path) -> tuple[str, int]:
    import docx

    d = docx.Document(str(p))
    text = "\n".join(par.text for par in d.paragraphs if par.text.strip())
    for t in d.tables:
        for row in t.rows:
            text += "\n" + " | ".join(c.text.strip() for c in row.cells)
    return text, 0


def pdf_text(p: pathlib.Path) -> tuple[str, int]:
    r = subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True)
    return r.stdout, r.stdout.count("\f")


def xlsx_text(p: pathlib.Path) -> tuple[str, int]:
    import openpyxl

    wb = openpyxl.load_workbook(str(p), read_only=True, data_only=True)
    parts = []
    for ws in wb.worksheets:
        rows = [
            ",".join("" if v is None else str(v) for v in row)
            for row in ws.iter_rows(values_only=True, max_row=500)
        ]
        parts.append(f"## Sheet {ws.title}\n" + "\n".join(rows))
    return "\n\n".join(parts), len(wb.worksheets)


HANDLERS = {".pptx": pptx_text, ".docx": docx_text, ".pdf": pdf_text, ".xlsx": xlsx_text}


def main() -> None:
    if not SRC.exists():
        sys.exit(f"missing {SRC}; see docs/DATA_SOURCES.md for setup")
    rows = []
    for p in sorted(SRC.rglob("*")):
        if not p.is_file() or p.name.startswith("."):
            continue
        rel = p.relative_to(SRC)
        year = rel.parts[0] if rel.parts[0].isdigit() else (rel.parts[1] if len(rel.parts) > 1 else "")
        handler = HANDLERS.get(p.suffix.lower())
        text, units, status = "", 0, "unsupported"
        if handler:
            try:
                text, units = handler(p)
                status = "ok"
            except Exception as e:  # noqa: BLE001 - keep going on corrupt files
                status = f"error: {type(e).__name__}"
        if text:
            dest = OUT / (str(rel) + ".md")
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(f"# {rel}\n\n{text}\n")
        rows.append(
            {
                "year": year,
                "path": str(rel),
                "type": p.suffix.lower().lstrip("."),
                "bytes": p.stat().st_size,
                "units": units,
                "chars": len(text),
                "status": status,
            }
        )
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    with MANIFEST.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    ok = sum(r["status"] == "ok" for r in rows)
    print(f"{ok}/{len(rows)} files extracted -> {OUT.relative_to(ROOT)}; manifest -> {MANIFEST.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
