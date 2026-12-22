from typing import Literal
from pydantic import BaseModel, Field

class Answer(BaseModel):
    summary: str
    sentiment: Literal["positive", "negative", "neutral"]
    key_points: list[str] = Field(min_length=1, max_length=5)


class Classification(BaseModel):
    category: Literal["support", "feedback", "complaint", "sales", "general_question"]
    intent: str

class SelfCheck(BaseModel):
    is_ok: bool
    contradictions: list[str]
    missing_details: list[str]

