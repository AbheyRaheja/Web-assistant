from pydantic import BaseModel

class ChatResponse(BaseModel):
    summary: str
    response: str
    source: str