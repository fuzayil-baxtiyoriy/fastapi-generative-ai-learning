from pydantic import BaseModel


class TextModelRequest(BaseModel):
    prompt: str
    temperature: float = 1.0


class TextModelResponse(BaseModel):
    content: str
    ip: str
