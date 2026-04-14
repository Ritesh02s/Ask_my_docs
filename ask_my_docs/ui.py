import streamlit as st
import requests

QUERY_API_URL = "http://127.0.0.1:8000/query"
UPLOAD_API_URL = "http://127.0.0.1:8000/upload"

st.set_page_config(
    page_title="Ask My Docs",
    page_icon="📄",
    layout="centered"
)

with st.sidebar:
    st.header("Upload Document")
    uploaded_file = st.file_uploader(
        "Upload a PDF, TXT, or DOCX file",
        type=["pdf", "txt", "docx"]
    )

    if uploaded_file is not None:
        if st.button("Upload File"):
            try:
                files = {
                    "file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)
                }

                response = requests.post(UPLOAD_API_URL, files=files, timeout=120)

                if response.status_code == 200:
                    st.success(f"Uploaded: {uploaded_file.name}")
                else:
                    st.error(f"Upload failed: {response.text}")

            except Exception as e:
                st.error(f"Upload error: {str(e)}")

st.title("📄 Ask My Docs")
st.caption("Upload a document, then ask questions about it.")

query = st.text_input(
    "Enter your question",
    placeholder="Example: What is the career objective?"
)

if st.button("Ask"):
    if not query.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Searching documents..."):
            try:
                response = requests.post(
                    QUERY_API_URL,
                    json={"query": query},
                    timeout=120
                )

                if response.status_code == 200:
                    data = response.json()

                    st.subheader("Answer")
                    st.success(data.get("answer", "No answer returned."))

                    citations = data.get("citations", [])
                    st.subheader("Citations")

                    if citations:
                        for i, citation in enumerate(citations, start=1):
                            source = citation.get("source", "Unknown source")
                            chunk_id = citation.get("chunk_id", "Unknown chunk")
                            st.markdown(f"{i}. **Source:** {source}  \n   **Chunk:** `{chunk_id}`")
                    else:
                        st.info("No citations returned.")

                else:
                    st.error(f"API Error: {response.status_code}")
                    st.code(response.text)

            except requests.exceptions.ConnectionError:
                st.error("Could not connect to backend. Start FastAPI first.")
            except requests.exceptions.Timeout:
                st.error("The request timed out.")
            except Exception as e:
                st.error(f"Unexpected error: {str(e)}")