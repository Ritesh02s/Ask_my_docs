from app.ingestion.chunker import chunk_text as instruction_chunker
from app.ingestion.section_chunker import chunk_section
from app.ingestion.prose_chunker import chunk_prose
from app.ingestion.document_classifier import classify_document


def adaptive_chunk(text: str):
    doc_type = classify_document(text)

    if doc_type == "resume":
        return chunk_section(text), doc_type

    elif doc_type == "instruction":
        return instruction_chunker(text), doc_type

    else:
        return chunk_prose(text), doc_type