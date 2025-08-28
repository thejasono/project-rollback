"""Utilities for recording user interactions and quiz results."""

from __future__ import annotations

import json
from json import JSONDecodeError
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

from .schemas import QuizAnswer, QuizResult

DEFAULT_PATH = Path("evaluation_results.json")


def _empty_store() -> Dict[str, List[Dict[str, Any]]]:
    return {"interactions": [], "quiz_results": []}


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
    score: float,
    details: Dict[str, Any] | None = None,
    path: Path = DEFAULT_PATH,
) -> None:
    """Record the results of a user's quiz.

    Parameters
    ----------
    user_id:
        Identifier for the user.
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
    """
    details = details or {}
    answers = [QuizAnswer(**a) for a in details.get("answers", [])]

    # Everything in details except "answers" is treated as metadata.
    metadata = {k: v for k, v in details.items() if k != "answers"}

    result = QuizResult(
        user_id=user_id,
        score=score,
        answers=answers,
        metadata=metadata,
        timestamp=datetime.utcnow(),
    )

    data = _load(path)
    # Pydantic v1: .dict(); v2: .model_dump(). Prefer .dict() for broad compatibility.
    payload = result.dict() if hasattr(result, "dict") else result.model_dump()
    data["quiz_results"].append(payload)
    _save(path, data)
