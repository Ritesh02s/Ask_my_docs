def chunk_prose(text: str, chunk_size=500, overlap=100):
    chunks = []
    chunk_id = 1

    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]

        chunks.append({
            "chunk_id": f"chunk_{chunk_id}",
            "text": chunk,
            "section_title": None
        })

        chunk_id += 1
        start += chunk_size - overlap

    return chunks