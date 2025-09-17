from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    content: str = Field(..., min_length=1, description="Full page text")
    question: str = Field(..., min_length=0, description="User question")
