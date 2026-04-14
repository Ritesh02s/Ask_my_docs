from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
import shutil

from app.api.schemas import QueryRequest, QueryResponse
from app.services.query_service import QueryService

app = FastAPI(title="Ask My Docs")

DATA_DIR = Path("data/raw")
DATA_DIR.mkdir(parents=True, exist_ok=True)

query_service = QueryService()


@app.get("/")
def home():
    return {"message": "Ask My Docs is running"}


@app.post("/query", response_model=QueryResponse)
def query_docs(request: QueryRequest):
    return query_service.query(request.query)


@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
    try:
        file_path = DATA_DIR / file.filename

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # reload documents after upload
        query_service.reload_documents()

        return {
            "message": f"File '{file.filename}' uploaded successfully.",
            "filename": file.filename
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))