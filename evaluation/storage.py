"""Persistence utilities for quiz submissions and results."""

from __future__ import annotations

import csv
import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional

from filelock import FileLock

from .schemas import QuizResult, QuizSubmission

# Default storage paths can be overridden via environment variables for testing
DEFAULT_JSON_PATH = Path(
    os.getenv("EVAL_JSON_PATH", Path(__file__).resolve().parent / "quiz_results.json")
).resolve()
DEFAULT_CSV_PATH = Path(
    os.getenv("EVAL_CSV_PATH", Path(__file__).resolve().parent / "quiz_results.csv")
).resolve()

LOCK_SUFFIX = ".lock"

CSV_HEADERS = [
    "user_id",
    "name",
    "tool_id",
    "quiz_version",
    "phase",
    "timestamp_iso",
    "q0_user_type",
    "q0_other_text",
    "q0b_confidence_pre",
    "q1",
    "q2",
    "q3",
    "q4",
    "q5",
    "score_raw",
    "score_pct",
    "q6_ease",
    "q7_learning",
    "q8_comparative",
    "q0c_confidence_post",
    "q9_attention_check",
    "q10_comment",
    "consent",
    "elapsed_seconds",
    "interactions_count",
    "passed_attention_check",
]


def _load_json(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        return []
    try:
        with path.open(encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, json.JSONDecodeError, TypeError):
        return []


def _save_json(path: Path, data: List[Dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)


def save_result(
    result: QuizResult,
    json_path: Path | None = None,
    csv_path: Path | None = None,
) -> None:
    """Persist ``QuizResult`` to JSON and CSV files."""

    json_path = json_path or DEFAULT_JSON_PATH
    csv_path = csv_path or DEFAULT_CSV_PATH
    payload = result.dict()

    # JSON persistence
    lock = FileLock(str(json_path) + LOCK_SUFFIX)
    with lock:
        data = _load_json(json_path)
        data.append(payload)
        _save_json(json_path, data)

    # CSV persistence
    lock = FileLock(str(csv_path) + LOCK_SUFFIX)
    with lock:
        is_new = not csv_path.exists()
        with csv_path.open("a", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=CSV_HEADERS)
            if is_new:
                writer.writeheader()
            sub = result.submission
            comment = (sub.q10_comment or "").replace("\n", "\\n")
            writer.writerow(
                {
                    "user_id": sub.user_id,
                    "name": sub.name or "",
                    "tool_id": sub.tool_id,
                    "quiz_version": sub.quiz_version,
                    "phase": sub.phase,
                    "timestamp_iso": sub.timestamp_iso or "",
                    "q0_user_type": sub.q0_user_type or "",
                    "q0_other_text": sub.q0_other_text or "",
                    "q0b_confidence_pre": sub.q0b_confidence_pre,
                    "q1": sub.q1 or "",
                    "q2": sub.q2 or "",
                    "q3": sub.q3 or "",
                    "q4": sub.q4 or "",
                    "q5": sub.q5 or "",
                    "score_raw": result.score_raw,
                    "score_pct": result.score_pct,
                    "q6_ease": sub.q6_ease,
                    "q7_learning": sub.q7_learning,
                    "q8_comparative": sub.q8_comparative,
                    "q0c_confidence_post": sub.q0c_confidence_post,
                    "q9_attention_check": sub.q9_attention_check or "",
                    "q10_comment": comment,
                    "consent": sub.consent,
                    "elapsed_seconds": result.elapsed_seconds,
                    "interactions_count": result.interactions_count,
                    "passed_attention_check": result.passed_attention_check,
                }
            )


def parse_result(data: Dict[str, Any]) -> Optional[QuizResult]:
    """Coerce a dictionary into :class:`QuizResult` handling legacy rows."""

    try:
        return QuizResult.model_validate(data)
    except Exception:
        # Legacy flat structure
        try:
            submission = QuizSubmission(
                user_id=data.get("user_id", ""),
                name=data.get("user_name"),
                phase=data.get("phase", "post"),
                timestamp_iso=data.get("timestamp"),
            )
            score_raw = int(data.get("score_raw", data.get("score", 0)))
            score_pct = float(data.get("score_pct", score_raw / 5 * 100))
            return QuizResult(
                submission=submission,
                score_raw=score_raw,
                score_pct=score_pct,
            )
        except Exception:
            return None


def load_results(path: Path | None = None) -> List[QuizResult]:
    """Load all quiz results from ``path``."""

    path = path or DEFAULT_JSON_PATH
    data = _load_json(path)
    results: List[QuizResult] = []
    for row in data:
        res = parse_result(row)
        if res:
            results.append(res)
    return results
