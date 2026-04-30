"""Character-based text chunking for ingestion (MVP)."""


def split_text_into_chunks(text: str, *, max_chars: int = 2000, overlap: int = 200) -> list[str]:
    """
    Split plain text into overlapping windows of at most `max_chars` characters.

    Empty or whitespace-only input yields an empty list.
    """
    normalized = text.strip()
    if not normalized:
        return []

    safe_overlap = overlap
    if safe_overlap >= max_chars:
        safe_overlap = max(0, max_chars // 8)

    chunks: list[str] = []
    start = 0
    length = len(normalized)

    while start < length:
        end = min(start + max_chars, length)
        piece = normalized[start:end].strip()
        if piece:
            chunks.append(piece)
        if end >= length:
            break
        start = end - safe_overlap

    return chunks
