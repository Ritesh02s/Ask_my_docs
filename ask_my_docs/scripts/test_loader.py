from app.ingestion.loader import load_document

doc = load_document("data/raw/sample.txt")

print("SOURCE:", doc["source"])
print("TEXT:\n", doc["text"][:500])