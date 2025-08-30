"""/quiz route implementation."""

from __future__ import annotations

from datetime import datetime
from typing import Dict

from flask import Blueprint, jsonify, request
from pydantic import ValidationError

from .questions import QUESTION_KEYS, get_quiz_payload, is_correct, score_knowledge
from .schemas import QuizResult, QuizSubmission
from . import storage

bp = Blueprint("quiz", __name__)


@bp.route("/quiz", methods=["GET"])
def get_quiz() -> object:
    phase = request.args.get("phase")
    if phase not in {"pre", "post"}:
        return jsonify({"error": "phase required"}), 400
    seed = request.args.get("seed")
    seed_int = int(seed) if seed is not None else None
    payload = get_quiz_payload(phase, seed_int)
    return jsonify(payload)


@bp.route("/quiz", methods=["POST"])
def post_quiz() -> object:
    data = request.get_json() or {}
    elapsed = data.pop("elapsed_seconds", None)
    interactions = data.pop("interactions_count", None)
    try:
        submission = QuizSubmission(**data)
    except ValidationError as exc:  # pragma: no cover - error formatting
        return jsonify({"status": "error", "errors": exc.errors()}), 400
    submission.timestamp_iso = datetime.utcnow().isoformat()
    score_raw, score_pct = score_knowledge(submission)
    passed = (
        submission.q9_attention_check == "neutral"
        if submission.phase == "post"
        else None
    )
    result = QuizResult(
        submission=submission,
        score_raw=score_raw,
        score_pct=score_pct,
        passed_attention_check=passed,
        elapsed_seconds=elapsed,
        interactions_count=interactions,
    )
    storage.save_result(result)
    correctness: Dict[str, bool] = {
        key: is_correct(key, getattr(submission, key)) for key in QUESTION_KEYS
    }
    return jsonify(
        {
            "score_raw": score_raw,
            "score_pct": score_pct,
            "correct": correctness,
            "phase": submission.phase,
            "quiz_version": submission.quiz_version,
            "tool_id": submission.tool_id,
            "passed_attention_check": passed,
        }
    )
