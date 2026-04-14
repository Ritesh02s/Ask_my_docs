import re


def clean_text(text: str) -> str:
    if not text:
        return ""

    # Remove invisible direction/control marks often found in PDFs
    text = re.sub(r"[\u200e\u200f\u202a-\u202e\u2066-\u2069]", "", text)

    # Normalize bullet characters to a simple dash
    text = text.replace("•", "-")
    text = text.replace("●", "-")
    text = text.replace("▪", "-")
    text = text.replace("◦", "-")

    # Remove excessive spaces and tabs
    text = re.sub(r"[ \t]+", " ", text)

    # Clean spaces around newlines
    text = re.sub(r" *\n *", "\n", text)

    # Collapse too many blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = text.replace("runpip", "run pip")

    return text.strip()