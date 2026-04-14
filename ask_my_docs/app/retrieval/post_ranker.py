def adjust_for_procedural_intent(query, reranked_results):
    q = query.lower()

    procedural_words = ["after", "next", "then"]
    has_procedural_intent = any(word in q for word in procedural_words)

    if not has_procedural_intent:
        return reranked_results

    strong_followup_terms = ["restart", "after configuration", "next step", "then"]

    strong_matches = []
    remaining = []

    for result in reranked_results:
        text = result["chunk"]["text"].lower()

        if any(term in text for term in strong_followup_terms):
            strong_matches.append(result)
        else:
            remaining.append(result)

    if strong_matches:
        max_score = max(result["score"] for result in reranked_results)

        adjusted_strong_matches = []
        for i, result in enumerate(strong_matches):
            adjusted_strong_matches.append({
                "score": max_score + 10 - i,
                "chunk": result["chunk"]
            })

        return adjusted_strong_matches + remaining

    return reranked_results