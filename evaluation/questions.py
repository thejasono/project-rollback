"""Question bank and utilities for the evaluation quiz."""

from __future__ import annotations

import random
from typing import Dict, List, Optional

from .schemas import QuizSubmission

QUIZ_VERSION = "v1.1"
TOOL_ID = "your_tool"

# Five multiple-choice knowledge questions.
QUESTION_BANK: Dict[str, Dict[str, List[str] | str]] = {
    "q1": {
        "prompt": "Which asset class is typically considered the least risky?",
        "options": [
            "Treasury bills",
            "Corporate bonds",
            "Emerging market stocks",
            "Cryptocurrencies",
        ],
        "answer": "Treasury bills",
    },
    "q2": {
        "prompt": "What does diversification primarily reduce?",
        "options": [
            "Idiosyncratic risk",
            "Expected return",
            "Inflation",
            "Interest rates",
        ],
        "answer": "Idiosyncratic risk",
    },
    "q3": {
        "prompt": "Which ratio measures risk-adjusted return?",
        "options": [
            "Sharpe ratio",
            "Price-to-earnings ratio",
            "Dividend yield",
            "Current ratio",
        ],
        "answer": "Sharpe ratio",
    },
    "q4": {
        "prompt": "In modern portfolio theory, which line represents optimal portfolios?",
        "options": [
            "Efficient frontier",
            "Security market line",
            "Capital consumption line",
            "Risk parity curve",
        ],
        "answer": "Efficient frontier",
    },
    "q5": {
        "prompt": "What is the goal of mean-variance optimization?",
        "options": [
            "Maximize return for given risk",
            "Minimize diversification",
            "Predict stock prices",
            "Ignore covariance",
        ],
        "answer": "Maximize return for given risk",
    },
}

# Map of question key to correct answer
CORRECT = {k: v["answer"] for k, v in QUESTION_BANK.items()}
QUESTION_KEYS = list(QUESTION_BANK.keys())


def get_quiz_payload(phase: str, seed: Optional[int] = None) -> Dict[str, object]:
    """Return quiz payload with options shuffled using ``seed`` if provided."""

    rng = random.Random(seed)
    seed_used = seed if seed is not None else rng.randint(0, 2**32 - 1)
    rng.seed(seed_used)
    questions = []
    for key, data in QUESTION_BANK.items():
        opts = list(data["options"])
        rng.shuffle(opts)
        questions.append({"key": key, "prompt": data["prompt"], "options": opts})
    return {
        "phase": phase,
        "quiz_version": QUIZ_VERSION,
        "tool_id": TOOL_ID,
        "option_order_seed": seed_used,
        "questions": questions,
    }


def is_correct(question: str, answer: Optional[str]) -> bool:
    return answer is not None and CORRECT.get(question) == answer


def score_knowledge(submission: QuizSubmission) -> tuple[int, float]:
    raw = sum(1 for key in QUESTION_KEYS if is_correct(key, getattr(submission, key)))
    pct = raw / len(QUESTION_KEYS) * 100 if QUESTION_KEYS else 0.0
    return raw, pct
