from pydantic import BaseModel
from typing import List, Literal


Mode = Literal["RAG", "GraphRAG", "OntologyRAG"]

class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    mode: Mode
    message: str
    history: List[ChatMessage] = []


class ChatResponse(BaseModel):
    answer: str
