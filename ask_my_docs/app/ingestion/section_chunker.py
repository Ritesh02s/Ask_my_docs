def is_heading(line: str):
    return line.isupper() and len(line.split()) <= 6


def chunk_section(text: str):
    lines = text.splitlines()

    chunks = []
    chunk_id = 1

    current_section = None
    current_lines = []

    for line in lines:
        line = line.strip()

        if not line:
            continue

        if is_heading(line):
            if current_lines:
                chunks.append({
                    "chunk_id": f"chunk_{chunk_id}",
                    "text": " ".join(current_lines),
                    "section_title": current_section
                })
                chunk_id += 1

            current_section = line
            current_lines = [line]
        else:
            current_lines.append(line)

    if current_lines:
        chunks.append({
            "chunk_id": f"chunk_{chunk_id}",
            "text": " ".join(current_lines),
            "section_title": current_section
        })

    return chunks