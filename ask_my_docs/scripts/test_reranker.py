from app.ingestion.pipeline import process_all_documents
from app.retrieval.bm25_retriever import BM25Retriever
from app.retrieval.semantic_retriever import SemanticRetriever
from app.retrieval.hybrid_retriever import HybridRetriever
from app.retrieval.reranker import Reranker

chunks = process_all_documents("data/raw", chunk_size=200, overlap=20)

bm25 = BM25Retriever(chunks)
semantic = SemanticRetriever(chunks)
hybrid = HybridRetriever(bm25, semantic)
reranker = Reranker()

query = "How can I regenerate my credentials?"

hybrid_results = hybrid.search(query, top_k=5)

print("Before Reranking:\n")
for chunk in hybrid_results:
    print(chunk)
    print("-" * 50)

reranked_results = reranker.rerank(query, hybrid_results, top_k=3)

print("\nAfter Reranking:\n")
for result in reranked_results:
    print("Score:", round(result["score"], 4))
    print(result["chunk"])
    print("-" * 50)