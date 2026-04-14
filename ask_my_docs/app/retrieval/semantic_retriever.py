from sentence_transformers import SentenceTransformer, util


class SemanticRetriever:
    def __init__(self, chunks, model_name="all-MiniLM-L6-v2"):
        self.chunks = chunks
        self.model = SentenceTransformer(model_name)

        self.texts = [chunk["text"] for chunk in chunks]
        self.chunk_embeddings = self.model.encode(
            self.texts,
            convert_to_tensor=True
        )

    def search(self, query, top_k=3):
        query_embedding = self.model.encode(query, convert_to_tensor=True)

        scores = util.cos_sim(query_embedding, self.chunk_embeddings)[0]

        scored_results = list(zip(scores.tolist(), self.chunks))
        scored_results.sort(key=lambda x: x[0], reverse=True)

        results = []
        for score, chunk in scored_results[:top_k]:
            results.append({
                "score": float(score),
                "chunk": chunk
            })

        return results