from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.api.dependencies import get_current_user_role
from app.services.rag_service import RAGService

router = APIRouter()

# Tải trước RAG Engine vào bộ nhớ để API phản hồi cực nhanh
rag_service = RAGService(table_name="policies_v2")
query_engine = rag_service.get_query_engine()

class ChatRequest(BaseModel):
    question: str

class ChatResponse(BaseModel):
    answer: str

@router.post("/chat", response_model=ChatResponse)
async def chat_with_assistant(
    request: ChatRequest,
    role: str = Depends(get_current_user_role) # Ai cũng gọi được (admin & employee)
):
    """
    Endpoint (API) cho phép người dùng đặt câu hỏi.
    Nhận vào JSON câu hỏi và trả về JSON câu trả lời từ Google Gemini.
    """
    try:
        response = query_engine.query(request.question)
        return ChatResponse(answer=response.response)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi AI Server: {str(e)}")
