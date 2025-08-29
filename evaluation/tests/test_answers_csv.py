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

    assert len(rows) == 2
    expected_rows = [
        {
            "user_id": "u1",
            "user_name": "Alice",
            "question_id": "q1",
            "selected_option": "A",
        },
        {
            "user_id": "u2",
            "user_name": "Bob",
            "question_id": "q2",
            "selected_option": "B",
        },
    ]

    for row, expected in zip(rows, expected_rows):
        for key, value in expected.items():
            assert row[key] == value
        # Ensure a timestamp column exists and is ISO-formatted
        assert "timestamp" in row
        assert isinstance(datetime.fromisoformat(row["timestamp"]), datetime)
