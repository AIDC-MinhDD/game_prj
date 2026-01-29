from pydantic import BaseModel
from typing import List

class RagQueryRequest(BaseModel):
    question: str
    top_k: int = 3

class ContextItem(BaseModel):
    content: str
    score: float

class RagQueryResponse(BaseModel):
    answer: str
    contexts: List[ContextItem]