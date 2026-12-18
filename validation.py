from pydantic import BaseModel
from typing import Literal


class Answer(BaseModel):
    summary: str
    category: str
    sentiment: Literal["positive", "negative", "neutral"]
    key_points: list[str]
    final_answer: str

