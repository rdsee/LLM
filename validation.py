from pydantic import BaseModel
from typing import Literal


class Answer(BaseModel):
    summary: str
    sentiment: Literal["positive", "negative", "neutral"]
    key_points: list[str]


class Classification(BaseModel):
    category: Literal["support", "feedback", "complaint", "sales", "general_question"]
    intent: str

class SelfCheck(BaseModel):
    is_ok: bool
    contradictions: list[str]
    missing_details: list[str]

