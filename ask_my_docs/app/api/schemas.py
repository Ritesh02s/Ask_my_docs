from pydantic import BaseModel
from typing import List


class Citation(BaseModel):
    chunk_id: str
    source: str


class QueryRequest(BaseModel):
    query: str


class QueryResponse(BaseModel):
    answer: str
    citations: List[Citation]