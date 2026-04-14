from app.ingestion.pipeline import process_all_documents
from app.retrieval.bm25_retriever import BM25Retriever
from app.retrieval.semantic_retriever import SemanticRetriever
from app.retrieval.hybrid_retriever import HybridRetriever

chunks = process_all_documents("data/raw", chunk_size=200, overlap=20)

bm25 = BM25Retriever(chunks)
semantic = SemanticRetriever(chunks)

hybrid = HybridRetriever(bm25, semantic)

query = "How can I regenerate my credentials?"

results = hybrid.search(query, top_k=3)

print("Query:", query)
print("\nTop Results:\n")

for r in results:
    print(r)
    print("-" * 50)