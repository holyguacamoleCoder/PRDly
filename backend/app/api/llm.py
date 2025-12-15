from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
from app.services.llm_service import LLMService

router = APIRouter()
llm_service = LLMService()


class ChatMessage(BaseModel):
    role: str  # "user" or "assistant"
    content: str


class ChatRequest(BaseModel):
    messages: List[ChatMessage]
    prd_context: Dict[str, Any] = {}
    module: str = "general"  # "api", "ui", "data", "general"


class ChatResponse(BaseModel):
    message: str
    suggestions: List[str] = []


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """LLM对话接口"""
    try:
        response = await llm_service.chat(
            messages=[{"role": msg.role, "content": msg.content} for msg in request.messages],
            prd_context=request.prd_context,
            module=request.module
        )
        return ChatResponse(**response)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/suggest")
async def suggest_questions(prd_context: Dict[str, Any], module: str = "general"):
    """生成业务反问建议"""
    try:
        questions = await llm_service.generate_questions(prd_context, module)
        return {"questions": questions}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

