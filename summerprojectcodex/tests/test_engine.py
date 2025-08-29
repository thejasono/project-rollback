import os
import sys
from pathlib import Path
from unittest.mock import patch

# Allow imports from project root (checking for a change)
sys.path.append(str(Path(__file__).resolve().parents[1]))

import engine
from sample_data import SAMPLE_CSV_CONTENT


def test_run_pipeline(tmp_path):
    raw_csv = tmp_path / "portfolio.csv"
    raw_csv.write_text(SAMPLE_CSV_CONTENT)

    normalized_path = tmp_path / "normalized.csv"

    with patch('engine.get_output_path', return_value=str(normalized_path)):
        with patch('engine.optimize_from_file', return_value={'status': 'ok'}) as mock_opt:
            result = engine.run_pipeline(str(raw_csv))
    assert result == {'status': 'ok'}
    assert normalized_path.exists()
    mock_opt.assert_called_once_with(
        str(normalized_path),
        price_csv_path='data/weekly_prices.csv',
        price_start='2023-01-01',
        price_end='2024-01-01',
    )


def test_run_pipeline_default_mock_data():
    normalized_file = Path("normalized/normalized_mock_portfolio.csv")
    if normalized_file.exists():
        normalized_file.unlink()
    result = engine.run_pipeline()
    assert isinstance(result, dict)
    assert result.get("status") == "success"
    assert normalized_file.exists()
    normalized_file.unlink()

import pandas as pd
import numpy as np
import optimizer


def test_optimize_portfolio_mvp(monkeypatch):
    mu = pd.Series([0.1, 0.2], index=["A", "B"])
    S = pd.DataFrame(np.eye(2), columns=mu.index, index=mu.index)
    captured = {}

    def fake_mvp(cov, min_weight=0.0, max_weight=1.0, allow_shorting=False):
        captured["params"] = (min_weight, max_weight, allow_shorting)
        return {"A": 0.4, "B": 0.6}, {"risk": 0.1}

    monkeypatch.setattr(optimizer, "optimize_mvp", fake_mvp)
    settings = optimizer.OptimizationSettings(
        method="mvp", min_weight=0.2, max_weight=0.8, allow_shorting=True
    )
    w, perf = optimizer.optimize_portfolio(mu, S, settings)
    assert captured.get("params") == (0.2, 0.8, True)
    assert w == {"A": 0.4, "B": 0.6}
    assert perf == {"risk": 0.1}


def test_optimize_portfolio_risk_parity(monkeypatch):
    mu = pd.Series([0.1, 0.2], index=["A", "B"])
    S = pd.DataFrame(np.eye(2), columns=mu.index, index=mu.index)
    called = {}

    def fake_rp(cov, min_weight=0.0, max_weight=1.0):
        called["rp"] = True
        return {"A": 0.5, "B": 0.5}, {"risk": 0.1}

    monkeypatch.setattr(optimizer, "optimize_risk_parity", fake_rp)
    settings = optimizer.OptimizationSettings(method="risk_parity")
    w, perf = optimizer.optimize_portfolio(mu, S, settings)
    assert called.get("rp")
    assert w == {"A": 0.5, "B": 0.5}
    assert perf == {"risk": 0.1}


def test_optimize_portfolio_sortino(monkeypatch):
    mu = pd.Series([0.1, 0.05], index=["A", "B"])
    S = pd.DataFrame(np.eye(2), columns=mu.index, index=mu.index)
    captured = {}

    def fake_sort(
        mu_,
        S_,
        downside_threshold=0.0,
        min_weight=0.0,
        max_weight=1.0,
        allow_shorting=False,
    ):
        captured["params"] = (
            downside_threshold,
            min_weight,
            max_weight,
            allow_shorting,
        )
        return {"A": 0.7, "B": 0.3}, {"sortino": 1.0}

    monkeypatch.setattr(optimizer, "optimize_sortino_ratio", fake_sort)
    settings = optimizer.OptimizationSettings(
        method="sortino",
        downside_threshold=0.01,
        min_weight=-0.5,
        max_weight=0.8,
        allow_shorting=True,
    )
    w, perf = optimizer.optimize_portfolio(mu, S, settings)
    assert captured.get("params") == (0.01, -0.5, 0.8, True)
    assert w["A"] == 0.7
    assert perf["sortino"] == 1.0


def test_optimize_portfolio_black_litterman(monkeypatch):
    mu = pd.Series([0.1, 0.05], index=["A", "B"])
    S = pd.DataFrame(np.eye(2), columns=mu.index, index=mu.index)
    called = {}

    def fake_bl(mw, cov, views, conf, risk_free_rate=0.02):
        called["bl"] = True
        assert isinstance(risk_free_rate, float)
        return {"A": 0.6, "B": 0.4}, {"sharpe": 1.2, "bl_returns": {"A": 0.1, "B": 0.05}}

    monkeypatch.setattr(optimizer, "optimize_black_litterman", fake_bl)
    settings = optimizer.OptimizationSettings(method="black_litterman", market_weights=pd.Series([0.5, 0.5], index=mu.index))
    w, perf = optimizer.optimize_portfolio(mu, S, settings)
    assert called.get("bl")
    assert w["A"] == 0.6
    assert "bl_returns" in perf


def test_optimize_from_file_returns_dict_weights(monkeypatch, tmp_path):
    normalized = tmp_path / "norm.csv"
    normalized.write_text("ticker,quantity,price\nAAPL,1,1\nMSFT,1,1\n")

    price_csv = Path(__file__).resolve().parents[1] / "data" / "weekly_prices.csv"

    def fake_optimize_portfolio(mu, S, settings=None):
        return np.array([0.2, 0.8]), {}

    def fake_frontier(mu, S, **kwargs):
        return []

    monkeypatch.setattr(optimizer, "optimize_portfolio", fake_optimize_portfolio)
    monkeypatch.setattr(optimizer, "generate_efficient_frontier", fake_frontier)

    result = optimizer.optimize_from_file(str(normalized), price_csv_path=str(price_csv))
    assert result["optimized_weights"] == {"AAPL": 0.2, "MSFT": 0.8}
