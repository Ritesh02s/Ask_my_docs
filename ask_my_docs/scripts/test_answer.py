from app.ingestion.pipeline import process_document
from app.retrieval.simple_retriever import simple_search
from app.generation.answerer import generate_answer

# process the document
chunks = process_document("data/raw/sample.txt", chunk_size=50, overlap=10)

# user query
query = "How do I reset my API key?"

# retrieve relevant chunks
results = simple_search(query, chunks, top_k=2)

# generate answer
response = generate_answer(query, results)

print("Query:", query)
print("\nAnswer:")
print(response["answer"])

print("\nCitations:")
for citation in response["citations"]:
    print(citation)