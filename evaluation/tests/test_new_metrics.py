import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from evaluation import recorder


def test_record_new_metrics(tmp_path: Path) -> None:
    path = tmp_path / "results.json"
    recorder.DEFAULT_CSV_PATH = tmp_path / "answers.csv"

    recorder.record_quiz_result("u1", "Alice", 0.5, {"answers": []}, path=path)
    recorder.record_baseline_quiz_result("u1", "Alice", 0.3, {"answers": []}, path=path)
    sus_score = recorder.record_sus_score("u1", "Alice", [3] * 10, path=path)
    recorder.record_likert_ratings("u1", "Alice", {"understanding": 4}, path=path)

    data = json.loads(path.read_text(encoding="utf-8"))

    assert data["quiz_results"][0]["phase"] == "post"
    assert data["quiz_results"][1]["phase"] == "pre"
    assert data["sus_scores"][0]["score"] == sus_score == 50.0
    assert data["likert_ratings"][0]["ratings"]["understanding"] == 4
