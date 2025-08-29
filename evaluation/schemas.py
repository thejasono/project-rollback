"""Pydantic models defining evaluation data structures."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List

from pydantic import BaseModel, Field


class QuizAnswer(BaseModel):
    """An answer selected by the user for a quiz question."""

    question_id: str
    selected_option: str


class QuizResult(BaseModel):
    """Schema for stored quiz results."""

    user_id: str
    user_name: str
    score: float
    answers: List[QuizAnswer]
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    metadata: Dict[str, Any] = Field(default_factory=dict)

