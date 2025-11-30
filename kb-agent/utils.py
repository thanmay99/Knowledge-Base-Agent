# utils.py
import os
import io
from pathlib import Path
from pypdf import PdfReader
import re

def safe_filename(name: str):
    """Sanitize filename for saving."""
    name = re.sub(r"[^a-zA-Z0-9_\-\.]", "_", name)
    return name[:200]

def extract_text_from_pdf_bytes(file_bytes: bytes) -> str:
    """
    Extract text from PDF bytes using pypdf.
    Returns concatenated text from all pages.
    """
    reader = PdfReader(io.BytesIO(file_bytes))
    texts = []

    for page in reader.pages:
        txt = page.extract_text()
        if txt:
            texts.append(txt)

    return "\n\n".join(texts)

def save_uploaded_file(uploaded_file, dest_folder: str = "uploads") -> str:
    """Save uploaded file to disk."""
    Path(dest_folder).mkdir(parents=True, exist_ok=True)
    filename = safe_filename(uploaded_file.name)
    dest = Path(dest_folder) / filename

    with open(dest, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return str(dest)
