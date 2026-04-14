def is_section_query(query: str) -> bool:
    q = (query or "").lower()

    section_terms = [
        "objective",
        "education",
        "educational qualification",
        "educational qualifications",
        "qualification",
        "qualifications",
        "declaration",
        "skills",
        "experience",
        "summary",
        "career objective"
    ]

    return any(term in q for term in section_terms)


def is_procedural_query(query: str) -> bool:
    q = (query or "").lower()
    return any(word in q for word in ["after", "next", "then", "step"])


def is_fact_query(query: str) -> bool:
    q = (query or "").lower()
    fact_terms = [
        "name", "phone", "email", "ifsc", "account", "rate limit", "limit"
    ]
    return any(term in q for term in fact_terms)


def assemble_evidence(query: str, retrieved_results: list, all_chunks: list):
    # Safety fallback 1: no retrieval results
    if not retrieved_results:
        return []

    # Safety fallback 2: no chunk store available
    if not all_chunks:
        return retrieved_results[:1]

    best_result = retrieved_results[0]
    best_chunk = best_result.get("chunk", {})

    best_source = best_chunk.get("source")
    best_section = best_chunk.get("section_title")

    # SECTION QUERY
    # If section info exists, gather all chunks from same source + section.
    # If anything goes wrong, fall back to best result instead of crashing.
    if is_section_query(query):
        try:
            if best_section and best_source:
                section_chunks = [
                    chunk for chunk in all_chunks
                    if chunk
                    and chunk.get("source") == best_source
                    and chunk.get("section_title") == best_section
                ]

                if section_chunks:
                    return [{"score": 100.0, "chunk": chunk} for chunk in section_chunks]

            # fallback if section_title is missing or no matching section found
            return [best_result]

        except Exception:
            return [best_result]

    # PROCEDURAL QUERY
    if is_procedural_query(query):
        return [best_result]

    # FACT QUERY
    if is_fact_query(query):
        return [best_result]

    # GENERAL QUERY
    # Keep only chunks from same source as best result
    try:
        same_source_results = [
            result for result in retrieved_results
            if result
            and result.get("chunk")
            and result["chunk"].get("source") == best_source
        ]

        if same_source_results:
            return same_source_results[:3]

    except Exception:
        pass

    # final fallback
    return [best_result]