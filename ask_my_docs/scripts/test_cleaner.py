from app.ingestion.loader import load_document
from app.ingestion.cleaner import clean_text

doc = load_document("data/raw/Installation_Guide.pdf")

print("RAW TEXT:\n")
print(doc["text"])
print("\n" + "=" * 60 + "\n")

cleaned = clean_text(doc["text"])

print("CLEANED TEXT:\n")
print(cleaned)