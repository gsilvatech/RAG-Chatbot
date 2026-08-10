from fastapi import APIRouter
from pydantic import BaseModel
from services.rag import RagService

router = APIRouter(
    prefix="/api/chat",
    tags=["Chat"],
)

# Pydantic models for Data Validation
class ChatRequest(BaseModel):
    question: str

class ChatResponse(BaseModel):
    answer: str

# Instantiate the orchestrator service
rag_service = RagService()

@router.post("/send_message", response_model=ChatResponse)
async def send_message(request: ChatRequest):
    """Receives a question from the user, processes it through the RAG pipeline, and returns the AI-generated answer based on the document context."""

    # Calls Pipeline 2 from your RagService
    ai_answer = rag_service.answer_question(request.question)

    return ChatResponse(answer=ai_answer)

