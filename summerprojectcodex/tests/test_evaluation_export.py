import json
from pathlib import Path
import sys

import pytest


def test_evaluation_export_json_csv(tmp_path, monkeypatch):
    # Prepare a temporary evaluation results file
    results = {
        "interactions": [{"user_id": "u1"}],
        "quiz_results": [
            {"user_id": "u1", "score": 0.5},
            {"user_id": "u2", "score": 1.0},
        ],
    }
    results_path = tmp_path / "evaluation_results.json"
    results_path.write_text(json.dumps(results))

    # Import app and patch the evaluation results path
    sys.path.append(str(Path(__file__).resolve().parents[1]))
    import app as app_module

    monkeypatch.setattr(app_module, "EVAL_RESULTS_PATH", results_path)

    client = app_module.app.test_client()

    resp = client.get("/evaluation/export?format=json")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["num_interactions"] == 1
    assert data["num_quiz_results"] == 2
    assert data["average_quiz_score"] == pytest.approx(0.75)

    resp = client.get("/evaluation/export?format=csv")
    assert resp.status_code == 200
    assert resp.mimetype == "text/csv"
    text = resp.data.decode()
    assert "num_interactions,1" in text
    assert "average_quiz_score,0.75" in text
