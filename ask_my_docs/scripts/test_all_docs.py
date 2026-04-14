from app.ingestion.pipeline import process_all_documents

chunks = process_all_documents("data/raw", chunk_size=300, overlap=50)

print("Total chunks:", len(chunks))
print()

for chunk in chunks:
    print(chunk)
    print("-" * 50)