from pydantic import BaseModel, field_validator
from typing import List

class ReviewAnalysis(BaseModel):
    sentiment: str
    sentiment_score: float
    key_points: List[str]
    summary: str

    @field_validator("sentiment")
    @classmethod
    def check_sentiment(cls, v):
        if v not in {"Positive", "Negative", "Mixed"}:
            raise ValueError(f"Invalid sentiment: {v}")
        return v

    @field_validator("sentiment_score")
    @classmethod
    def check_score(cls, v):
        if not (0.0 <= v <= 1.0):
            raise ValueError(f"Score must be 0.0 - 1.0, got {v}")
        return round(v, 2)