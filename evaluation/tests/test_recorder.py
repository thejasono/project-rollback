import json
import sys
from pathlib import Path
from datetime import datetime

sys.path.append(str(Path(__file__).resolve().parents[2]))
from evaluation import recorder
from evaluation.baseline import load_scores


def test_record_functions_write_expected_structure(tmp_path: Path) -> None:
    path = tmp_path / "results.json"
    recorder.DEFAULT_CSV_PATH = tmp_path / "answers.csv"

    recorder.record_interaction("u1", "click", {"page": "home"}, path=path)
    recorder.record_quiz_result(
        "u1",
        "Alice",
        0.8,
        {
            "answers": [{"question_id": "q1", "selected_option": "A"}],
            "extra": "info",
        },
        path=path,
    )

    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["interactions"][0]["user_id"] == "u1"
    assert data["interactions"][0]["metadata"] == {"page": "home"}

    result = data["quiz_results"][0]
    assert result["score"] == 0.8
    assert "user_name" in result and result["user_name"] == "Alice"
    assert "timestamp" in result
    assert result["metadata"] == {"extra": "info"}
    assert result["phase"] == "post"
    assert result["answers"][0]["question_id"] == "q1"

    # Ensure the timestamp is in ISO format
    datetime.fromisoformat(result["timestamp"])

    # Ensure load_scores can parse the recorded results
    assert load_scores(path) == [0.8]
