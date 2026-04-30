from app.core.text_chunking import split_text_into_chunks


def test_split_text_into_chunks_empty() -> None:
    assert split_text_into_chunks("") == []
    assert split_text_into_chunks("   ") == []


def test_split_text_into_chunks_single_short() -> None:
    assert split_text_into_chunks("hello world") == ["hello world"]


def test_split_text_into_chunks_respects_max_chars() -> None:
    text = "a" * 100
    chunks = split_text_into_chunks(text, max_chars=30, overlap=5)
    assert len(chunks) >= 2
    assert all(len(c) <= 30 for c in chunks)
