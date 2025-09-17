from fastapi import APIRouter, HTTPException
from app.schemas.request import ChatRequest
from app.schemas.response import ChatResponse
from app.services.chatbot import handle_query
from app.core.logger import logger

router = APIRouter()

@router.post("/summary-chat", response_model=ChatResponse)
async def summary_chat(data: ChatRequest):
    """
    Main endpoint: expects entire page content and a question.
    """
    try:
        result = await handle_query(data)
        return result
    except Exception as e:
        logger.exception("Error while handling /summary-chat")
        raise HTTPException(status_code=500, detail="Internal server error")
