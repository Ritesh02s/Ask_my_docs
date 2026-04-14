import re
from rank_bm25 import BM25Okapi


def tokenize(text):
    return re.findall(r"\b\w+\b", text.lower())


class BM25Retriever:
    def __init__(self, chunks):
        self.chunks = chunks
        self.tokenized_chunks = [tokenize(chunk["text"]) for chunk in chunks]
        self.bm25 = BM25Okapi(self.tokenized_chunks)

    def search(self, query, top_k=3):
        tokenized_query = tokenize(query)
        scores = self.bm25.get_scores(tokenized_query)

        scored_results = list(zip(scores, self.chunks))
        scored_results.sort(key=lambda x: x[0], reverse=True)

        # return top results without filtering by score > 0
        results = [item[1] for item in scored_results[:top_k]]
        return results