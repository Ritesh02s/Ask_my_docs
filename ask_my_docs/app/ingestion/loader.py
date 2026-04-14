import os
import fitz  # PyMuPDF
from docx import Document


def load_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def load_pdf(file_path):
    text = ""
    doc = fitz.open(file_path)
    
    for page in doc:
        text += page.get_text()
    
    return text


def load_docx(file_path):
    doc = Document(file_path)
    text = []
    
    for para in doc.paragraphs:
        text.append(para.text)
    
    return "\n".join(text)


def load_document(file_path):
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".txt":
        text = load_txt(file_path)
    elif ext == ".pdf":
        text = load_pdf(file_path)
    elif ext == ".docx":
        text = load_docx(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")

    return {
        "text": text,
        "source": os.path.basename(file_path)
    }