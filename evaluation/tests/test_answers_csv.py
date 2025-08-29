import sys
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

    content = csv_path.read_text(encoding="utf-8").splitlines()
    assert content[0] == "user_id,user_name,question_id,selected_option"
    assert content[1] == "u1,Alice,q1,A"
    assert content[2] == "u2,Bob,q2,B"
