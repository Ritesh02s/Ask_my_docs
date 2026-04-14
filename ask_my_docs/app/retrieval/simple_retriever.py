def simple_search(query, chunks, top_k=3):
    query_words = query.lower().split()

    scored_chunks = []

    for chunk in chunks:
        text = chunk["text"].lower()
        score = 0

        for word in query_words:
            if word in text:
                score += 1

        if score > 0:
            scored_chunks.append((score, chunk))

    # sort by score descending
    scored_chunks.sort(key=lambda x: x[0], reverse=True)

    # return top_k chunks
    results = [item[1] for item in scored_chunks[:top_k]]

    return results