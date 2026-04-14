from app.ingestion.loader import load_document
from app.ingestion.chunker import chunk_text

doc = load_document("data/raw/sample.txt")
chunks = chunk_text(doc["text"], chunk_size=50, overlap=10)

for chunk in chunks:
    print(chunk["chunk_id"])
    print(chunk["text"])
    print("-" * 40)