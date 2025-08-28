"""Evaluation package for recording user interactions and results."""

from .recorder import record_interaction, record_quiz_result

__all__ = [
    "record_interaction",
    "record_quiz_result",
]
