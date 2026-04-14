from app.ingestion.pipeline import process_all_documents
from app.retrieval.bm25_retriever import BM25Retriever
from app.retrieval.semantic_retriever import SemanticRetriever
from app.retrieval.hybrid_retriever import HybridRetriever
from app.retrieval.reranker import Reranker
from app.retrieval.query_rewriter import expand_query
from app.generation.answerer import generate_answer
from app.core.config import (
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    HYBRID_TOP_K,
    RERANK_TOP_K,
    PROCEDURAL_WORDS,
    FOLLOWUP_TERMS,
)
from app.core.logging import setup_logger
from app.evidence.assembler import assemble_evidence

class QueryService:
    def __init__(self, data_path="data/raw"):
        self.logger = setup_logger()
        self.chunks = self.reload_documents(data_path)
    def reload_documents(self, data_path="data/raw"):
        self.logger.info("Reloading documents...")

        self.chunks = process_all_documents(data_path)
        self.logger.info(f"Total chunks loaded: {len(self.chunks) if self.chunks else 0}")

        if not self.chunks:
            raise ValueError("No chunks loaded after reload.")

        self.bm25 = BM25Retriever(self.chunks)
        self.semantic = SemanticRetriever(self.chunks)
        self.hybrid = HybridRetriever(self.bm25, self.semantic)
        self.reranker = Reranker()

        self.logger.info(f"Reload complete. Total chunks: {len(self.chunks)}")
    
    def classify_query_type(self, query: str) -> str:
        q = query.lower()

        if any(word in q for word in ["name", "phone", "email", "ifsc", "account"]):
            return "fact"

        if any(word in q for word in ["objective", "education", "qualification", "declaration", "skills"]):
            return "section"

        if any(word in q for word in ["after", "next", "then", "step"]):
            return "procedural"

        return "general"
    

        

        

    def is_procedural_query(self, query: str) -> bool:
        query_lower = query.lower()
        return any(word in query_lower for word in PROCEDURAL_WORDS)

    def get_procedural_candidates(self, hybrid_results):
        candidates = []

        for chunk in hybrid_results:
            text = chunk["text"].lower()

            if any(term in text for term in FOLLOWUP_TERMS):
                candidates.append({
                    "score": 100.0,
                    "chunk": chunk
                })

        return candidates

    def query(self, query_text: str):
        try:
            self.logger.info(f"Incoming query: {query_text}")

            expanded_query = expand_query(query_text)
            self.logger.info(f"Expanded query: {expanded_query}")

            hybrid_results = self.hybrid.search(expanded_query, top_k=HYBRID_TOP_K)

            if not hybrid_results:
                self.logger.warning("No retrieval results found")
                return {
                    "answer": "I could not find relevant information in the documents.",
                    "citations": []
                }

            self.logger.info(
                f"Hybrid results: {[chunk['text'] for chunk in hybrid_results[:3]]}"
            )

            query_type = self.classify_query_type(query_text)
            self.logger.info(f"Query type: {query_type}")

            if self.is_procedural_query(query_text):
                self.logger.info("Query classified as procedural")

                procedural_candidates = self.get_procedural_candidates(hybrid_results)

                if procedural_candidates:
                    response = generate_answer(
                        query_text,
                        procedural_candidates[:1],   # keep only best procedural chunk
                        reranker=self.reranker,
                        max_chunks=1
                    )

                    self.logger.info(f"Final answer: {response['answer']}")
                    return response

            reranked_results = self.reranker.rerank(
                query_text,
                hybrid_results,
                top_k=RERANK_TOP_K
            )

            self.logger.info(
                f"Reranked results: {[item['chunk']['text'] for item in reranked_results[:3]]}"
            )

            assembled_evidence = assemble_evidence(
                query_text,
                reranked_results,
                self.chunks
            )
            self.logger.info(f"Assembled evidence count: {len(assembled_evidence) if assembled_evidence else 0}")
            self.logger.info(
                f"Assembled evidence: {[item['chunk']['text'] for item in assembled_evidence[:5]]}"
                if assembled_evidence else "Assembled evidence: []"
            )

            # query-type-aware evidence expansion
            if query_type == "fact":
                assembled_evidence = assembled_evidence[:1]

            elif query_type == "procedural":
                assembled_evidence = assembled_evidence[:2]

            elif query_type == "general":
                assembled_evidence = assembled_evidence[:3]

            # section queries already use assembler logic, so keep all section chunks

            self.logger.info(
                f"Assembled evidence: {[item['chunk']['text'] for item in assembled_evidence[:5]]}"
            )

            response = generate_answer(
                query_text,
                assembled_evidence,
                reranker=self.reranker,
                max_chunks=len(assembled_evidence)
            )

            self.logger.info(f"Final answer: {response['answer']}")
            return response

        except Exception as e:
            self.logger.error(f"Query failed: {str(e)}")

            return {
                "answer": "An error occurred while processing your query.",
                "citations": []
            }