from app.ingestion.pipeline import process_document
from app.retrieval.bm25_retriever import BM25Retriever

chunks = process_document("data/raw/sample.txt", chunk_size=200, overlap=20)

retriever = BM25Retriever(chunks)

query = "reset api key"
results = retriever.search(query, top_k=2)

print("Query:", query)
print("\nTop Results:\n")

for r in results:
    print(r)
    print("-" * 50)