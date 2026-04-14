from app.ingestion.loader import load_document
from app.ingestion.chunker import chunk_text
from app.ingestion.metadata import attach_metadata

doc = load_document("data/raw/sample.txt")
chunks = chunk_text(doc["text"], chunk_size=50, overlap=10)
enriched_chunks = attach_metadata(chunks, doc["source"])

for chunk in enriched_chunks:
    print(chunk)
    print("-" * 50)