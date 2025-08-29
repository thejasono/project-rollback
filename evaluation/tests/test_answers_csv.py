import csv
import sys
from datetime import datetime
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from evaluation import recorder


def test_answers_appended_to_csv(tmp_path: Path) -> None:
    json_path = tmp_path / "results.json"
    csv_path = tmp_path / "answers.csv"
    recorder.DEFAULT_CSV_PATH = csv_path

    recorder.record_quiz_result(
        "u1",
        "Alice",
        0.9,
        {"answers": [{"question_id": "q1", "selected_option": "A"}]},
        path=json_path,
    )
    recorder.record_quiz_result(
        "u2",
        "Bob",
        0.7,
        {"answers": [{"question_id": "q2", "selected_option": "B"}]},
        path=json_path,
    )

    with csv_path.open(encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        assert reader.fieldnames == [
            "user_id",
            "user_name",
            "question_id",
            "selected_option",
            "timestamp",
        ]
        rows = list(reader)

    assert rows[0]["user_id"] == "u1"
    assert rows[0]["user_name"] == "Alice"
    assert rows[0]["question_id"] == "q1"
    assert rows[0]["selected_option"] == "A"
    assert rows[1]["user_id"] == "u2"
    assert rows[1]["user_name"] == "Bob"
    assert rows[1]["question_id"] == "q2"
    assert rows[1]["selected_option"] == "B"

    for row in rows:
        # Ensure the timestamp column contains an ISO-formatted datetime
        assert isinstance(datetime.fromisoformat(row["timestamp"]), datetime)
