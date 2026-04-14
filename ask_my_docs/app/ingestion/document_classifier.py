import re


def classify_document(text: str) -> str:
    text_lower = text.lower()

    # Resume/Form signals
    if any(keyword in text_lower for keyword in [
        "objective", "education", "declaration", "skills", "experience"
    ]):
        return "resume"

    # Instruction/Guide signals
    bullet_count = len(re.findall(r"\s[-•]\s", text))
    step_words = ["step", "install", "configure", "setup"]

    if bullet_count >= 3 or any(word in text_lower for word in step_words):
        return "instruction"

    # Default → long prose/book
    return "prose"