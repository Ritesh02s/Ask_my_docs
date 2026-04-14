import re


def is_heading(line: str) -> bool:
    line = line.strip()

    if not line:
        return False

    words = line.split()

    if len(words) > 6:
        return False

    if line.isupper():
        return True

    if line.istitle():
        return True

    return False


def split_section_content(line: str):
    line = line.strip()

    if not line:
        return []

    # Split on bullet markers like " - "
    parts = re.split(r"\s+-\s+", line)

    cleaned_parts = [part.strip(" -") for part in parts if part.strip(" -")]
    return cleaned_parts


def chunk_text(text: str):
    lines = text.splitlines()

    chunks = []
    chunk_id = 1

    current_section = None

    for line in lines:
        line = line.strip()

        if not line:
            continue

        if is_heading(line):
            current_section = line
            continue

        content_parts = split_section_content(line)

        if not content_parts:
            continue

        for part in content_parts:
            if current_section:
                full_text = f"{current_section} - {part}"
            else:
                full_text = part

            chunks.append({
                "chunk_id": f"chunk_{chunk_id}",
                "text": full_text,
                "section_title": current_section
            })
            chunk_id += 1

    return chunks