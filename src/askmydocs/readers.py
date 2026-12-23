"""File readers: turn a document into plain text for chunking.

A reader does not open the Word or PDF app. It reads the file's
contents in the background and extracts the text, so the rest of
the RAG pipeline (chunk -> index -> retrieve) stays the same
whatever format the document started in.
"""
from __future__ import annotations

import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

SUPPORTED_SUFFIXES = {".md", ".txt", ".docx", ".pdf"}


def read_document(path: str | Path) -> str:
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix in {".md", ".txt"}:
        return path.read_text(encoding="utf-8")
    if suffix == ".docx":
        return _read_docx(path)
    if suffix == ".pdf":
        return _read_pdf(path)
    raise ValueError(
        f"Unsupported file type '{suffix or path.name}'. "
        f"Supported: {', '.join(sorted(SUPPORTED_SUFFIXES))}"
    )


def _read_docx(path: Path) -> str:
    # A .docx file is a zip archive; the text lives in word/document.xml.
    # Standard library only, so no extra install is needed.
    with zipfile.ZipFile(path) as archive:
        xml = archive.read("word/document.xml")
    root = ET.fromstring(xml)
    namespace = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    paragraphs = []
    for paragraph in root.iterfind(".//w:p", namespace):
        text = "".join(node.text or "" for node in paragraph.iterfind(".//w:t", namespace))
        if text.strip():
            paragraphs.append(text)
    return "\n\n".join(paragraphs)


def _read_pdf(path: Path) -> str:
    try:
        from pypdf import PdfReader
    except ImportError as error:
        raise RuntimeError(
            "Reading PDFs needs the pypdf package. Install it with: pip install pypdf"
        ) from error
    reader = PdfReader(str(path))
    return "\n\n".join(page.extract_text() or "" for page in reader.pages)
