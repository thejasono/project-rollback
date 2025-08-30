"""Pydantic models defining evaluation data structures."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Optional, Literal

from pydantic import BaseModel, Field

# ---------------------------------------------------------------------------
# Legacy models retained for backward compatibility with recorder utilities.
# ---------------------------------------------------------------------------


class LegacyQuizAnswer(BaseModel):
    """An answer selected by the user for a quiz question."""

    question_id: str
    selected_option: str


class LegacyQuizResult(BaseModel):
    """Schema for stored quiz results in the legacy system."""

    user_id: str
    user_name: str
    score: float
    answers: List[LegacyQuizAnswer]
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    metadata: Dict[str, Any] = Field(default_factory=dict)
    phase: str = Field(default="post")


class SUSResult(BaseModel):
    """Score and responses for the System Usability Scale."""

    user_id: str
    user_name: str
    responses: List[int] = Field(min_items=10, max_items=10)
    score: float
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class LikertRating(BaseModel):
    """User ratings for learning objectives."""

    user_id: str
    user_name: str
    ratings: Dict[str, int]
    timestamp: datetime = Field(default_factory=datetime.utcnow)


# ---------------------------------------------------------------------------
# New evaluation models
# ---------------------------------------------------------------------------

Phase = Literal["pre", "post"]


class QuizSubmission(BaseModel):
    """User-submitted quiz payload validated by the API."""

    user_id: str
    name: Optional[str] = None
    tool_id: str = "your_tool"
    quiz_version: str = "v1.1"
    consent: bool = True
    phase: Phase
    timestamp_iso: Optional[str] = None
    q0_user_type: Optional[Literal["student", "retail_investor", "professional", "educator", "other"]] = None
    q0_other_text: Optional[str] = None
    q0b_confidence_pre: Optional[int] = Field(None, ge=1, le=5)
    q1: Optional[str] = None
    q2: Optional[str] = None
    q3: Optional[str] = None
    q4: Optional[str] = None
    q5: Optional[str] = None
    q6_ease: Optional[int] = Field(None, ge=1, le=5)
    q7_learning: Optional[int] = Field(None, ge=1, le=5)
    q8_comparative: Optional[int] = Field(None, ge=1, le=5)
    q0c_confidence_post: Optional[int] = Field(None, ge=1, le=5)
    q9_attention_check: Optional[Literal["strongly_disagree", "disagree", "neutral", "agree", "strongly_agree"]] = None
    q10_comment: Optional[str] = None

    class Config:
        extra = "ignore"


class QuizResult(BaseModel):
    """Computed quiz outcome persisted to storage."""

    submission: QuizSubmission
    score_raw: int
    score_pct: float
    passed_attention_check: Optional[bool] = None
    elapsed_seconds: Optional[int] = None
    interactions_count: Optional[int] = None

    class Config:
        extra = "ignore"
