from io import BytesIO
from pathlib import Path
from pypdf import PdfReader
from docx import Document

def extract_text(filename: str, file_bytes: bytes) -> str:
    """Extract readable text from PDF, DOCX, or TXT resume files."""
    extension = Path(filename).suffix.lower()
    if extension == ".pdf":
        reader = PdfReader(BytesIO(file_bytes))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if extension == ".docx":
        document = Document(BytesIO(file_bytes))
        return "\n".join(paragraph.text for paragraph in document.paragraphs)
    if extension == ".txt":
        return file_bytes.decode("utf-8", errors="ignore")
    raise ValueError(f"Unsupported file type: {extension}")
