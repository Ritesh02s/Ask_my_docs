from app.ingestion.pipeline import process_document

chunks = process_document("data/raw/Installation_Guide.pdf")

print("Chunks:\n")
for chunk in chunks:
    print(chunk)
    print("-" * 50)