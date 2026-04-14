import os

from app.ingestion.loader import load_document
from app.ingestion.cleaner import clean_text
from app.ingestion.adaptive_chunker import adaptive_chunk
from app.ingestion.metadata import attach_metadata
from app.core.logging import setup_logger


SUPPORTED_EXTENSIONS = {".txt", ".pdf", ".docx"}


def process_document(file_path):
    doc = load_document(file_path)

    cleaned_text = clean_text(doc["text"])

    chunks, doc_type = adaptive_chunk(cleaned_text)

    enriched_chunks = attach_metadata(chunks, doc["source"], doc_type)

    return enriched_chunks


def process_all_documents(folder_path):
    logger = setup_logger()

    all_chunks = []

    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        if not os.path.isfile(file_path):
            continue

        ext = os.path.splitext(file_name)[1].lower()
        if ext not in SUPPORTED_EXTENSIONS:
            continue

        try:
            doc_chunks = process_document(file_path)

            if not doc_chunks:
                logger.warning(f"No chunks created for: {file_name}")
                continue

            all_chunks.extend(doc_chunks)

        except Exception as e:
            logger.error(f"Failed to process {file_name}: {str(e)}")
            continue

    if not all_chunks:
        logger.error("No documents were successfully processed.")
        raise ValueError("No valid documents found in data directory.")

    logger.info(f"Total chunks created: {len(all_chunks)}")

    return all_chunks