def expand_query(query: str) -> str:
    q = query.lower()

    expanded = query

    # procedural intent
    if "after" in q:
        expanded += " next step after configuration restart service"

    if "next" in q:
        expanded += " next step follow up action"

    if "then" in q:
        expanded += " next action follow up"

    return expanded