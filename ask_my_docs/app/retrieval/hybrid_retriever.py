class HybridRetriever:
    def __init__(self, bm25_retriever, semantic_retriever):
        self.bm25 = bm25_retriever
        self.semantic = semantic_retriever

    def search(self, query, top_k=3):
        bm25_results = self.bm25.search(query, top_k=top_k)
        semantic_results = self.semantic.search(query, top_k=top_k)

        combined = []
        seen_keys = set()

        # add BM25 results first
        for item in bm25_results:
            chunk = item["chunk"] if "chunk" in item else item
            unique_key = f"{chunk['doc_id']}_{chunk['chunk_id']}"

            if unique_key not in seen_keys:
                combined.append(chunk)
                seen_keys.add(unique_key)

        # then add semantic results
        for item in semantic_results:
            chunk = item["chunk"] if "chunk" in item else item
            unique_key = f"{chunk['doc_id']}_{chunk['chunk_id']}"

            if unique_key not in seen_keys:
                combined.append(chunk)
                seen_keys.add(unique_key)

        return combined[:top_k]