from typing import Union
import fitz  # PyMuPDF
from pypdf import PdfReader
import io

def extract_text_from_pdf(file_like: Union[str, io.BytesIO]) -> str:
    """Try PyMuPDF first; fallback to pypdf."""
    text = ""
    try:
        if isinstance(file_like, str):
            doc = fitz.open(file_like)
        else:
            # file_like is a BytesIO from Streamlit
            file_like.seek(0)
            doc = fitz.open(stream=file_like.read(), filetype="pdf")
        for page in doc:
            text += page.get_text("text") + "\n"
        doc.close()
    except Exception:
        if isinstance(file_like, str):
            reader = PdfReader(file_like)
        else:
            file_like.seek(0)
            reader = PdfReader(file_like)
        for page in reader.pages:
            text += page.extract_text() or ""
    return text
