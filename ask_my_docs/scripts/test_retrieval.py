from app.ingestion.pipeline import process_document
from app.retrieval.simple_retriever import simple_search

# load and process document
chunks = process_document("data/raw/sample.txt", chunk_size=50, overlap=10)

# query
query = "reset api key"

results = simple_search(query, chunks, top_k=2)

print("Query:", query)
print("\nTop Results:\n")

for r in results:
    print(r)
    print("-" * 50)