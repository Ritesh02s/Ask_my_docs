from app.ingestion.chunker import chunk_text


def test_line_aware_chunking():
    text = """
Installation Guide
- Configure your API key in the dashboard
- Restart the service after configuration
- For authentication issues, verify the API key is active
"""

    chunks = chunk_text(text)

    chunk_texts = [chunk["text"] for chunk in chunks]

    assert "Installation Guide" not in chunk_texts
    assert "- Configure your API key in the dashboard" in chunk_texts
    assert "- Restart the service after configuration" in chunk_texts
    assert len(chunks) == 3