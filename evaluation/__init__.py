"""Evaluation package for recording user interactions and results."""

from .recorder import record_interaction, record_quiz_result
from .schemas import LegacyQuizAnswer as QuizAnswer, LegacyQuizResult as QuizResult

__all__ = [
    "record_interaction",
    "record_quiz_result",
    "QuizAnswer",
    "QuizResult",
]
