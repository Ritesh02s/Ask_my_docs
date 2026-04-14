import re


def clean_output_text(text: str) -> str:
    text = text.strip()

    # Remove repeated spaces
    text = re.sub(r"\s+", " ", text)

    # Clean spacing around punctuation
    text = re.sub(r"\s+([.,:;])", r"\1", text)

    return text.strip()


def classify_query_type(query: str) -> str:
    q = query.lower()

    if any(word in q for word in ["name", "phone", "email", "ifsc", "account"]):
        return "fact"

    if any(word in q for word in ["objective", "education", "qualification", "declaration", "skills"]):
        return "section"

    if any(word in q for word in ["after", "next", "then", "step"]):
        return "procedural"

    return "general"


def extract_best_fact(chunk_text: str, query: str) -> str:
    text = clean_output_text(chunk_text)
    q = query.lower()

    # Try field-style extraction first: "Field: Value"
    if ":" in text:
        parts = text.split(":", 1)
        if len(parts) == 2 and parts[1].strip():
            return parts[1].strip()

    # Fallback to full cleaned text
    return text


def format_section_answer(evidence_chunks: list[str]) -> str:
    cleaned = [clean_output_text(t) for t in evidence_chunks if t.strip()]
    return "\n".join(cleaned).strip()


def format_procedural_answer(evidence_chunks: list[str]) -> str:
    cleaned = [clean_output_text(t) for t in evidence_chunks if t.strip()]

    if not cleaned:
        return ""

    # Keep concise for procedures
    return " ".join(cleaned[:2]).strip()


def format_general_answer(evidence_chunks: list[str]) -> str:
    cleaned = [clean_output_text(t) for t in evidence_chunks if t.strip()]

    if not cleaned:
        return ""

    return "\n".join(cleaned[:3]).strip()


def generate_answer(query, retrieved_results, reranker=None, max_chunks=2):
    if not retrieved_results:
        return {
            "answer": "I could not find relevant information in the documents.",
            "citations": []
        }

    query_type = classify_query_type(query)

    selected_results = retrieved_results[:max_chunks]

    citations = []
    evidence_texts = []

    for result in selected_results:
        chunk = result["chunk"]
        text = chunk["text"]

        if text and text not in evidence_texts:
            evidence_texts.append(text)

        citation = {
            "chunk_id": chunk["chunk_id"],
            "source": chunk["source"]
        }

        if citation not in citations:
            citations.append(citation)

    # Query-type aware formatting
    if query_type == "fact":
        answer = extract_best_fact(evidence_texts[0], query)

    elif query_type == "section":
        answer = format_section_answer(evidence_texts)

    elif query_type == "procedural":
        answer = format_procedural_answer(evidence_texts)

    else:
        answer = format_general_answer(evidence_texts)

    answer = clean_output_text(answer)

    if not answer:
        answer = "I could not find relevant information in the documents."

    return {
        "answer": answer,
        "citations": citations
    }