import sys
from pathlib import Path

from flask import Flask

sys.path.append(str(Path(__file__).resolve().parents[1]))

from evaluation import storage
from evaluation.quiz import bp as quiz_bp
from evaluation.evaluation_export import bp as export_bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.register_blueprint(quiz_bp)
    app.register_blueprint(export_bp)
    return app


def test_round_trip_and_analytics(tmp_path, monkeypatch):
    json_path = tmp_path / "results.json"
    csv_path = tmp_path / "results.csv"
    monkeypatch.setattr(storage, "DEFAULT_JSON_PATH", json_path)
    monkeypatch.setattr(storage, "DEFAULT_CSV_PATH", csv_path)

    app = create_app()
    client = app.test_client()

    # User 1 pre
    client.post(
        "/quiz",
        json={
            "user_id": "u1",
            "name": "Alice",
            "phase": "pre",
            "q0_user_type": "student",
            "q0b_confidence_pre": 2,
            "q1": "Treasury bills",
            "q2": "Inflation",
            "q3": "Price-to-earnings ratio",
            "q4": "Security market line",
            "q5": "Maximize return for given risk",
            "tool_id": "t1",
        },
    )

    # User 1 post
    client.post(
        "/quiz",
        json={
            "user_id": "u1",
            "phase": "post",
            "q1": "Treasury bills",
            "q2": "Idiosyncratic risk",
            "q3": "Sharpe ratio",
            "q4": "Efficient frontier",
            "q5": "Maximize return for given risk",
            "q6_ease": 4,
            "q7_learning": 5,
            "q8_comparative": 4,
            "q0c_confidence_post": 4,
            "q9_attention_check": "neutral",
            "q10_comment": "Great\nquiz",
            "tool_id": "t1",
            "elapsed_seconds": 30,
            "interactions_count": 5,
        },
    )

    # User 2 pre
    client.post(
        "/quiz",
        json={
            "user_id": "u2",
            "phase": "pre",
            "q0_user_type": "student",
            "q0b_confidence_pre": 3,
            "q1": "Treasury bills",
            "q2": "Idiosyncratic risk",
            "q3": "Sharpe ratio",
            "q4": "Efficient frontier",
            "q5": "Maximize return for given risk",
            "tool_id": "t1",
        },
    )

    # User 2 post failing attention check
    client.post(
        "/quiz",
        json={
            "user_id": "u2",
            "phase": "post",
            "q1": "Treasury bills",
            "q2": "Idiosyncratic risk",
            "q3": "Sharpe ratio",
            "q4": "Efficient frontier",
            "q5": "Maximize return for given risk",
            "q6_ease": 4,
            "q7_learning": 4,
            "q8_comparative": 4,
            "q0c_confidence_post": 3,
            "q9_attention_check": "agree",
            "tool_id": "t1",
        },
    )

    # Export with attention filter
    resp = client.get(
        "/evaluation/export?format=json&filter_attention=passed&by=overall"
    )
    data = resp.get_json()
    metrics = data["overall"]
    assert metrics["N"] == 1
    assert metrics["mu_pre"] == 2
    assert metrics["mu_post"] == 5
    assert metrics["mu_delta"] == 3
    assert metrics["mu_g"] == 1

    # Export without attention filter
    resp_all = client.get(
        "/evaluation/export?format=json&filter_attention=all&by=overall"
    )
    assert resp_all.get_json()["overall"]["N"] == 2

    # CSV header and newline escaping
    with csv_path.open() as fh:
        header = fh.readline().strip().split(",")
        assert header == storage.CSV_HEADERS
        rows = fh.readlines()
    assert "Great\\nquiz" in "".join(rows)


def test_option_shuffle(tmp_path, monkeypatch):
    json_path = tmp_path / "r.json"
    csv_path = tmp_path / "r.csv"
    monkeypatch.setattr(storage, "DEFAULT_JSON_PATH", json_path)
    monkeypatch.setattr(storage, "DEFAULT_CSV_PATH", csv_path)

    app = create_app()
    client = app.test_client()

    r1 = client.get("/quiz?phase=pre&seed=1").get_json()
    r2 = client.get("/quiz?phase=pre&seed=2").get_json()
    q1_opts1 = next(q for q in r1["questions"] if q["key"] == "q1")["options"]
    q1_opts2 = next(q for q in r2["questions"] if q["key"] == "q1")["options"]
    assert q1_opts1 != q1_opts2
