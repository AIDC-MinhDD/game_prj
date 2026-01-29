from fastapi import APIRouter
from api.schemas import RagQueryRequest, RagQueryResponse
from api.services import RagService
from api.services import ChatService

chat_service = ChatService()
router = APIRouter(prefix="/rag", tags=["RAG"])
service = RagService()

"""
@router.post("/query", response_model=RagQueryResponse)
def query_rag(req: RagQueryRequest):
    return service.query(req.question, req.top_k)
"""

@router.post("/chat", response_model=RagQueryResponse)
def chat(req: RagQueryRequest):
    return chat_service.chat(req.question, req.top_k)