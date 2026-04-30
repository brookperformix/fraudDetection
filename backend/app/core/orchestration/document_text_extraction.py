from __future__ import annotations

import io

from pypdf import PdfReader


def extract_plain_text_from_bytes(*, filename: str, content_type: str | None, data: bytes) -> str | None:
    """
    Best-effort text extraction for zip ingestion.

    Returns None when the format is not supported or no text could be extracted.
    """
    name = filename.lower()
    ext = name.rsplit(".", maxsplit=1)[-1] if "." in name else ""

    text_extensions = {"txt", "md", "csv", "tsv", "json", "xml", "html", "htm", "log"}
    if ext in text_extensions or (content_type and content_type.startswith("text/")):
        return data.decode("utf-8", errors="replace")

    if ext == "pdf" or (content_type and "pdf" in content_type.lower()):
        return _extract_pdf_text(data)

    return None


def _extract_pdf_text(data: bytes) -> str | None:
    try:
        reader = PdfReader(io.BytesIO(data))
    except Exception:
        return None

    parts: list[str] = []
    for page in reader.pages:
        try:
            t = page.extract_text()
        except Exception:
            t = None
        if t:
            parts.append(t)
    combined = "\n".join(parts).strip()
    return combined or None
