from pydantic import BaseModel
from typing import Literal


class Answer(BaseModel):
    summary: str
    category: Literal["support", "feedback", "complaint", "sales", "general_question"]
    intent: str
    sentiment: Literal["positive", "negative", "neutral"]
    key_points: list[str]
