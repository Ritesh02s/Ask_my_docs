from app.ingestion.pipeline import process_document

chunks = process_document("data/raw/sample.txt", chunk_size=50, overlap=10)

for chunk in chunks:
    print(chunk)
    print("-" * 50)