from pathlib import Path
import tempfile
from typing import BinaryIO

from src.validators import validate_file_extension


class FileParsingError(Exception):
    """Raised when an uploaded file cannot be parsed into text."""


def is_supported_file(filename: str) -> bool:
    return validate_file_extension(filename)


def extract_text_from_txt(file_obj: BinaryIO) -> str:
    raw = file_obj.read()
    if isinstance(raw, str):
        return raw
    return raw.decode("utf-8", errors="replace")


def extract_text_from_pdf(file_obj: BinaryIO) -> str:
    from pypdf import PdfReader

    reader = PdfReader(file_obj)
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(page.strip() for page in pages if page.strip())


def extract_text_from_docx(file_obj: BinaryIO) -> str:
    import docx2txt

    if hasattr(file_obj, "getvalue"):
        data = file_obj.getvalue()
    else:
        data = file_obj.read()

    with tempfile.NamedTemporaryFile(delete=True, suffix=".docx") as tmp_file:
        tmp_file.write(data)
        tmp_file.flush()
        return docx2txt.process(tmp_file.name)


def extract_text_from_upload(uploaded_file: BinaryIO) -> str:
    filename = getattr(uploaded_file, "name", "")
    suffix = Path(filename).suffix.lower()

    if not is_supported_file(filename):
        raise FileParsingError("Unsupported file type. Please upload PDF, DOCX, or TXT.")

    try:
        if suffix == ".txt":
            return extract_text_from_txt(uploaded_file)
        if suffix == ".pdf":
            return extract_text_from_pdf(uploaded_file)
        if suffix == ".docx":
            return extract_text_from_docx(uploaded_file)
    except Exception as exc:
        raise FileParsingError(f"Could not extract text from {filename}: {exc}") from exc

    raise FileParsingError("Unsupported file type. Please upload PDF, DOCX, or TXT.")
