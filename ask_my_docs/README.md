# 📄 Ask My Docs  
### Production RAG System for Technical Documentation QA

> Built with production-oriented RAG design focusing on retrieval quality, ranking precision, and grounded answering.

---

## 🚀 Overview

Ask My Docs is a domain-specific Retrieval-Augmented Generation (RAG) system built for **technical documentation question answering**.

It ingests technical documents such as installation guides, troubleshooting docs, API references, and FAQs, then answers natural language questions using:

- **Hybrid retrieval** (BM25 + semantic search)
- **Cross-encoder reranking**
- **Evidence assembly**
- **Citation-backed responses**

The system is exposed through a **FastAPI backend** and an interactive **Streamlit UI** with document upload support.

---

## ❗ Problem Statement

Technical documentation is difficult to query using traditional search because:

- information is spread across multiple sections
- users ask questions in natural language
- keyword search misses semantic meaning
- important instructions are often buried inside long documents

This project addresses that by combining retrieval, reranking, and evidence-based answer generation into a production-style RAG pipeline.

---

## 💡 Solution

The system follows this pipeline:

1. Upload and ingest technical documents
2. Clean extracted text and chunk documents adaptively
3. Retrieve candidate chunks using **BM25 + semantic retrieval**
4. Rerank candidates using a **cross-encoder**
5. Assemble the most relevant evidence
6. Generate a grounded answer with citations

---

## 🏗️ Architecture

```text
Upload Document
      ↓
Text Cleaning
      ↓
Adaptive Chunking
      ↓
Hybrid Retrieval (BM25 + Semantic)
      ↓
Cross-Encoder Reranking
      ↓
Evidence Assembly
      ↓
Answer Generation
      ↓
Citation-backed Response


---

## ✨ Features

- 📄 Supports PDF, TXT, DOCX ingestion  
- 🔍 Hybrid retrieval (BM25 + semantic search)  
- 🧠 Cross-encoder reranking for better precision  
- ⚙️ Query-aware routing (procedural vs general queries)  
- 📚 Evidence-based answers with citations  
- 🧩 Adaptive chunking for structured documents  
- 🌐 FastAPI backend for real-time querying  
- 🎯 Streamlit UI for interactive usage  
- 📤 Document upload with dynamic reload  
- 🧪 Modular architecture with test support  

---

## 🧠 Core Components

### 1. Ingestion Pipeline
- Loads documents  
- Cleans extracted text  
- Applies adaptive chunking  

### 2. Retrieval Layer
- BM25 for keyword matching  
- Semantic search for meaning-based retrieval  
- Combined as hybrid retrieval  

### 3. Reranking
- Cross-encoder improves ranking precision  
- Reduces irrelevant results  

### 4. Evidence Assembler
- Groups relevant chunks  
- Prevents mixing unrelated sources  

### 5. Answer Generation
- Formats grounded responses  
- Supports fact, procedural, section, and general queries  

---

## 💻 Example Queries

- How do I reset my API key?  
- What should I do after configuring my API?  
- What happens if webhook delivery fails?  
- What is the API rate limit?  
- How do I install the SDK?  
- What should I check if authentication fails?  

---

## 📌 Example Output

**Query**

What should I do after configuring my API?


**Answer**

Restart the service after configuration.


**Citation**

Installation_Guide.pdf | chunk_3


---

## 🎯 Demo Flow

1. Upload a technical document  
2. Ask a natural language question  
3. System retrieves relevant chunks  
4. Applies reranking and evidence assembly  
5. Returns a grounded answer with citations  

---

## 🛠️ Tech Stack

- Python  
- FastAPI  
- Streamlit  
- BM25  
- Sentence Transformers  
- Cross-Encoder Reranking  
- Hybrid Retrieval  
- Pytest  

---

## ▶️ How to Run

### 1. Clone the repository
git clone https://github.com/Ritesh02s/your-repo-name.git
cd ask_my_docs

2. Create and activate virtual environment

python -m venv venv
.\venv\Scripts\Activate

3. Install dependencies
pip install -r requirements.txt

4. Start FastAPI backend
python -m uvicorn app.main:app --reload

5. Start Streamlit UI
streamlit run ui.py

6. Open in browser
FastAPI Docs: http://127.0.0.1:8000/docs
Streamlit UI: http://localhost:8501

## 📂 Project Structure
app/
├── api/
├── core/
├── evidence/
├── generation/
├── ingestion/
├── retrieval/
├── services/
└── main.py

data/
└── raw/

tests/
ui.py
README.md


##🧪 Testing

Run tests using:

pytest

