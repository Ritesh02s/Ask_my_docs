from app.ingestion.pipeline import process_all_documents
from app.retrieval.semantic_retriever import SemanticRetriever

chunks = process_all_documents("data/raw", chunk_size=200, overlap=20)

retriever = SemanticRetriever(chunks)

query = "How can I regenerate my credentials?"
results = retriever.search(query, top_k=3)

print("Query:", query)
print("\nTop Results:\n")

for result in results:
    print("Score:", round(result["score"], 4))
    print(result["chunk"])
    print("-" * 50)