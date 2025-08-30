"""Utilities for recording user interactions and quiz results."""

from __future__ import annotations

import json
import os
from json import JSONDecodeError
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List
import csv

from filelock import FileLock

from .schemas import (
    LegacyQuizAnswer as QuizAnswer,
    LegacyQuizResult as QuizResult,
    SUSResult,
    LikertRating,
)
from .sus import calculate_sus_score

DEFAULT_PATH = Path(
    os.getenv(
        "EVALUATION_RESULTS_PATH",
        Path(__file__).resolve().parent / "evaluation_results.json",
    )
).resolve()
DEFAULT_CSV_PATH = Path(
    os.getenv(
        "EVALUATION_ANSWERS_CSV_PATH",
        Path(__file__).resolve().parent / "evaluation_answers.csv",
    )
).resolve()

LOCK_SUFFIX = ".lock"


def _empty_store() -> Dict[str, List[Dict[str, Any]]]:
    return {
        "interactions": [],
        "quiz_results": [],
        "sus_scores": [],
        "likert_ratings": [],
    }


def _load(path: Path) -> Dict[str, List[Dict[str, Any]]]:
    if path.exists():
        try:
            with path.open(encoding="utf-8") as fh:
                return json.load(fh)
        except (JSONDecodeError, OSError):
            # Corrupt or unreadable file -> start fresh
            return _empty_store()
    return _empty_store()


def _save(path: Path, data: Dict[str, List[Dict[str, Any]]]) -> None:
    with path.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)


def _append_answers_csv(
    path: Path,
    user_id: str,
    user_name: str,
    answers: List[QuizAnswer],
    timestamp: datetime,
) -> None:
    """Append quiz answers to a CSV file.

    Parameters
    ----------
    path:
        Destination CSV file.
    user_id:
        Identifier for the user associated with the answers.
    user_name:
        Display name for the user associated with the answers.
    answers:
        List of answers to record.
    timestamp:
        Time at which the quiz result was recorded.
    """
    lock = FileLock(str(path) + LOCK_SUFFIX)
    with lock:
        is_new = not path.exists()
        with path.open("a", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(
                fh,
                fieldnames=[
                    "user_id",
                    "user_name",
                    "question_id",
                    "selected_option",
                    "timestamp",
                ],
            )
            if is_new:
                writer.writeheader()
            ts = timestamp.isoformat()
            for ans in answers:
                writer.writerow(
                    {
                        "user_id": user_id,
                        "user_name": user_name,
                        "question_id": ans.question_id,
                        "selected_option": ans.selected_option,
                        "timestamp": ts,
                    }
                )


def record_interaction(
    user_id: str,
    action: str,
    metadata: Dict[str, Any] | None = None,
    path: Path = DEFAULT_PATH,
) -> None:
    """Record a user interaction event.

    Parameters
    ----------
    user_id:
        Identifier for the user.
    action:
        Description of the action performed.
    metadata:
        Additional information about the interaction.
    path:
        File path where data are stored.
    """
    lock = FileLock(str(path) + LOCK_SUFFIX)
    with lock:
        data = _load(path)
        data["interactions"].append(
            {
                "user_id": user_id,
                "action": action,
                "metadata": metadata or {},
                "timestamp": datetime.utcnow().isoformat(),
            }
        )
        _save(path, data)


def record_quiz_result(
    user_id: str,
    user_name: str,
    score: float,
    details: Dict[str, Any] | None = None,
    path: Path = DEFAULT_PATH,
    phase: str = "post",
) -> None:
    """Record the results of a user's quiz.

    Parameters
    ----------
    user_id:
        Identifier for the user.
    user_name:
        Display name for the user.
    score:
        Numerical quiz score.
    details:
        Dictionary containing an ``answers`` list and optional extra metadata.
        Expected shape:
            {
              "answers": [{"question_id": "...", "selected_option": "..."}],
              ...other metadata...
            }
    path:
        File path where data are stored.
    phase:
        "pre" for baseline quizzes or "post" for after-session results.
    """
    details = details or {}
    answers = [QuizAnswer(**a) for a in details.get("answers", [])]

    # Everything in details except "answers" is treated as metadata.
    metadata = {k: v for k, v in details.items() if k != "answers"}

    result = QuizResult(
        user_id=user_id,
        user_name=user_name,
        score=score,
        answers=answers,
        metadata=metadata,
        timestamp=datetime.utcnow(),
        phase=phase,
    )

    _append_answers_csv(
        DEFAULT_CSV_PATH, user_id, user_name, answers, result.timestamp
    )

    lock = FileLock(str(path) + LOCK_SUFFIX)
    with lock:
        data = _load(path)
        # Pydantic v1: ``dict``; v2: ``model_dump``. Normalize the timestamp to a
        # JSON-serializable string for either version.
        payload = result.dict() if hasattr(result, "dict") else result.model_dump()
        if isinstance(payload.get("timestamp"), datetime):
            payload["timestamp"] = payload["timestamp"].isoformat()
        data["quiz_results"].append(payload)
        _save(path, data)


def record_baseline_quiz_result(
    user_id: str,
    user_name: str,
    score: float,
    details: Dict[str, Any] | None = None,
    path: Path = DEFAULT_PATH,
) -> None:
    """Record the results of a pre-session baseline quiz."""
    record_quiz_result(
        user_id,
        user_name,
        score,
        details,
        path=path,
        phase="pre",
    )


def record_sus_score(
    user_id: str,
    user_name: str,
    responses: List[int],
    path: Path = DEFAULT_PATH,
) -> float:
    """Record SUS responses and computed score."""
    score = calculate_sus_score(responses)
    result = SUSResult(
        user_id=user_id,
        user_name=user_name,
        responses=responses,
        score=score,
    )
    lock = FileLock(str(path) + LOCK_SUFFIX)
    with lock:
        data = _load(path)
        payload = result.dict() if hasattr(result, "dict") else result.model_dump()
        if isinstance(payload.get("timestamp"), datetime):
            payload["timestamp"] = payload["timestamp"].isoformat()
        data["sus_scores"].append(payload)
        _save(path, data)
    return score


def record_likert_ratings(
    user_id: str,
    user_name: str,
    ratings: Dict[str, int],
    path: Path = DEFAULT_PATH,
) -> None:
    """Record Likert-scale ratings for learning objectives."""
    result = LikertRating(
        user_id=user_id,
        user_name=user_name,
        ratings=ratings,
    )
    lock = FileLock(str(path) + LOCK_SUFFIX)
    with lock:
        data = _load(path)
        payload = result.dict() if hasattr(result, "dict") else result.model_dump()
        if isinstance(payload.get("timestamp"), datetime):
            payload["timestamp"] = payload["timestamp"].isoformat()
        data["likert_ratings"].append(payload)
        _save(path, data)
