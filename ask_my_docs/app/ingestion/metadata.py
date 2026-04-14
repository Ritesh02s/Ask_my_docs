import os


def create_doc_id(source_name):
    return os.path.splitext(source_name)[0]


def attach_metadata(chunks, source, doc_type):
    enriched = []

    for chunk in chunks:
        enriched.append({
            "chunk_id": chunk["chunk_id"],
            "doc_id": source.split(".")[0],
            "source": source,
            "text": chunk["text"],
            "section_title": chunk.get("section_title"),
            "doc_type": doc_type
        })

    return enriched