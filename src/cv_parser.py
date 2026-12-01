"""CV parsing: extract raw text from PDF, DOCX or plain text files."""

import io


def parse_pdf(file_bytes: bytes) -> str:
    import pdfplumber

    text_parts = []
    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            text_parts.append(page_text)
    return "\n".join(text_parts)


def parse_docx(file_bytes: bytes) -> str:
    import docx

    document = docx.Document(io.BytesIO(file_bytes))
    return "\n".join(p.text for p in document.paragraphs)


def parse_txt(file_bytes: bytes) -> str:
    for encoding in ("utf-8", "latin-1"):
        try:
            return file_bytes.decode(encoding)
        except UnicodeDecodeError:
            continue
    return file_bytes.decode("utf-8", errors="ignore")


def parse_cv(filename: str, file_bytes: bytes) -> str:
    """Dispatch based on file extension. Returns raw CV text."""
    if not file_bytes:
        raise ValueError("The uploaded file is empty. Please choose a CV with content.")

    name = (filename or "").lower()
    try:
        if name.endswith(".pdf"):
            return parse_pdf(file_bytes)
        if name.endswith(".docx"):
            return parse_docx(file_bytes)
        if name.endswith(".txt"):
            return parse_txt(file_bytes)
        return parse_txt(file_bytes)
    except Exception as exc:  # noqa: BLE001
        raise ValueError(f"Could not read '{filename or 'uploaded file'}': {exc}") from exc
