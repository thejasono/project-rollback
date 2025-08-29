import pandas as pd
from pathlib import Path
from pypfopt import expected_returns, risk_models

from strategies import (
    optimize_max_sharpe,
    optimize_mvo,
    optimize_mvp,
    generate_efficient_frontier,
)


def load_data():
    prices = pd.read_csv('data/weekly_prices.csv', index_col='Date', parse_dates=True)
    subset = prices.iloc[:30, :4]
    mu = expected_returns.mean_historical_return(subset)
    S = risk_models.sample_cov(subset)
    return mu, S


def test_optimize_max_sharpe():
    mu, S = load_data()
    w, perf = optimize_max_sharpe(mu, S, risk_free_rate=-1.0)
    assert isinstance(w, dict)
    assert 'return' in perf and 'risk' in perf and 'sharpe' in perf


def test_optimize_mvo():
    mu, S = load_data()
    target = mu.mean()
    w, perf = optimize_mvo(mu, S, target_return=target)
    assert isinstance(w, dict)
    assert 'return' in perf and 'risk' in perf


def test_optimize_mvp():
    mu, S = load_data()
    w, perf = optimize_mvp(S)
    assert isinstance(w, dict)
    assert 'risk' in perf


def test_generate_efficient_frontier():
    mu, S = load_data()
    frontier = generate_efficient_frontier(mu, S, n_points=5)
    assert len(frontier) == 5
    assert 'return' in frontier[0]

from strategies import optimize_risk_parity, optimize_sortino_ratio, optimize_black_litterman
import numpy as np
from optimizer import optimize_from_file, OptimizationSettings


def test_optimize_risk_parity_basic():
    S = pd.DataFrame(np.eye(3), columns=["A", "B", "C"], index=["A", "B", "C"])
    w, perf = optimize_risk_parity(S)
    assert isinstance(w, dict)
    assert abs(sum(w.values()) - 1.0) < 1e-6
    assert "risk" in perf


def test_optimize_risk_parity_degenerate():
    # Singular covariance matrix should not crash
    S = pd.DataFrame(np.ones((3, 3)), columns=["A", "B", "C"], index=["A", "B", "C"])
    w, perf = optimize_risk_parity(S)
    assert isinstance(w, dict)
    assert abs(sum(w.values()) - 1.0) < 1e-6
    assert perf["risk"] >= 0


def test_optimize_sortino_ratio_basic():
    mu = pd.Series([0.1, 0.05, -0.02], index=["A", "B", "C"])
    S = pd.DataFrame(np.eye(3), index=mu.index, columns=mu.index)
    w, perf = optimize_sortino_ratio(mu, S)
    assert isinstance(w, dict)
    assert "sortino" in perf


def test_optimize_sortino_negative_returns():
    mu = pd.Series([0.0, -0.01, -0.02], index=["A", "B", "C"])
    S = pd.DataFrame(np.eye(3), index=mu.index, columns=mu.index)
    w, perf = optimize_sortino_ratio(mu, S)
    assert isinstance(w, dict)
    assert perf["sortino"] <= 1  # poor performance expected


def test_optimize_sortino_with_bounds_shorting():
    mu = pd.Series([0.1, -0.05], index=["A", "B"])
    S = pd.DataFrame(np.eye(2), index=mu.index, columns=mu.index)
    w, perf = optimize_sortino_ratio(
        mu,
        S,
        downside_threshold=0.0,
        min_weight=-1.0,
        max_weight=1.0,
        allow_shorting=True,
    )
    assert isinstance(w, dict)
    assert all(-1.0 - 1e-6 <= weight <= 1.0 + 1e-6 for weight in w.values())
    assert abs(sum(w.values()) - 1.0) < 1e-6


def test_optimize_black_litterman_basic():
    S = pd.DataFrame(np.eye(2), columns=["A", "B"], index=["A", "B"])
    market_weights = pd.Series([0.6, 0.4], index=S.columns)
    views = pd.Series({"A": 0.08})
    confidences = pd.Series([0.5])
    w, perf = optimize_black_litterman(market_weights, S, views, confidences)
    assert isinstance(w, dict)
    assert "bl_returns" in perf


def test_black_litterman_missing_views_confidences():
    S = pd.DataFrame(np.eye(2), columns=["A", "B"], index=["A", "B"])
    market_weights = pd.Series([0.5, 0.5], index=S.columns)
    w, perf = optimize_black_litterman(market_weights, S, views=None, confidences=None)
    assert isinstance(w, dict)
    assert "bl_returns" in perf


def test_optimize_from_file_confidences_only(tmp_path):
    normalized_csv = tmp_path / "norm.csv"
    normalized_csv.write_text("ticker,quantity,price\nAAPL,1,1\nMSFT,1,1\n")

    conf = pd.Series({"AAPL": 0.6, "MSFT": 0.4})
    settings = OptimizationSettings(method="black_litterman", confidences=conf)

    price_csv = Path(__file__).resolve().parent.parent / "data" / "weekly_prices.csv"
    result = optimize_from_file(str(normalized_csv), price_csv_path=str(price_csv), settings=settings)
    assert result["status"] == "success"
    assert set(result["optimized_weights"]).issuperset({"AAPL", "MSFT"})

    price_data = pd.read_csv('data/weekly_prices.csv', index_col='Date', parse_dates=True)
    price_data = price_data[["AAPL", "MSFT"]].loc["2023-01-01":"2024-01-01"]
    mu_expected = expected_returns.mean_historical_return(price_data)
    pd.testing.assert_series_equal(settings.views.sort_index(), mu_expected.sort_index())
    pd.testing.assert_series_equal(
        settings.market_weights.sort_index(),
        pd.Series(1 / len(mu_expected), index=mu_expected.index).sort_index(),
    )
