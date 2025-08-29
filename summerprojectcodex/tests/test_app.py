import json
from pathlib import Path
import pytest

import app as app_module


def test_optimize_accepts_risk_free_rate_black_litterman(tmp_path, monkeypatch):
    normalized_dir = Path("normalized")
    normalized_dir.mkdir(exist_ok=True)
    normalized_csv = normalized_dir / "norm.csv"
    normalized_csv.write_text("ticker,quantity,price\nA,1,1\n")

    captured = {}

    def fake_optimize_from_file(norm_path, price_csv_path=app_module.DEFAULT_PRICE_CSV, settings=None):
        captured["risk_free_rate"] = settings.risk_free_rate
        return {"status": "success", "optimized_weights": {}, "tickers": []}

    monkeypatch.setattr(app_module, "optimize_from_file", fake_optimize_from_file)

    client = app_module.app.test_client()
    payload = {
        "normalized_csv_path": str(normalized_csv),
        "method": "black_litterman",
        "risk_free_rate": 0.03,
        "market_weights": {"A": 1.0},
        "views": {"A": 0.05},
        "confidences": {"A": 0.8}
    }
    resp = client.post("/optimize", data=json.dumps(payload), content_type="application/json")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "success"
    data = resp.get_json()
    assert data["status"] == "success"
    assert data.get("weights") == {}
    assert captured["risk_free_rate"] == 0.03


def test_optimize_parses_view_list(tmp_path, monkeypatch):
    normalized_dir = Path("normalized")
    normalized_dir.mkdir(exist_ok=True)
    normalized_csv = normalized_dir / "norm.csv"
    normalized_csv.write_text("ticker,quantity,price\nAAPL,1,1\nMSFT,1,1\n")

    captured = {}

    def fake_optimize_from_file(norm_path, price_csv_path=app_module.DEFAULT_PRICE_CSV, settings=None):
        captured["views"] = settings.views
        return {"status": "success", "optimized_weights": {}, "tickers": []}

    monkeypatch.setattr(app_module, "optimize_from_file", fake_optimize_from_file)

    client = app_module.app.test_client()
    payload = {
        "normalized_csv_path": str(normalized_csv),
        "method": "black_litterman",
        "market_weights": {"AAPL": 0.6, "MSFT": 0.4},
        "views": [
            {"tickers": ["AAPL", "MSFT"], "weights": [1, -1], "view": 0.02}
        ],
        "confidences": [0.7],
    }
    resp = client.post("/optimize", data=json.dumps(payload), content_type="application/json")
    assert resp.status_code == 200
    df = captured["views"]
    assert df.loc[0, "AAPL"] == pytest.approx(1)
    assert df.loc[0, "MSFT"] == pytest.approx(-1)
    assert df.loc[0, "view"] == pytest.approx(0.02)
