import sys
from pathlib import Path

import pandas as pd
import pytest

# Allow imports from project root
sys.path.append(str(Path(__file__).resolve().parents[1]))

from normalizer import normalize_csv_file
import optimizer


def test_strategies_run_with_real_data(tmp_path):
    """Ensure all documented strategies execute on bundled weekly prices."""
    # Normalize the bundled mock portfolio into a temporary location
    norm_path = tmp_path / "normalized.csv"
    normalize_csv_file("data/mock_portfolio.csv", norm_path)

    df = pd.read_csv(norm_path)
    tickers = df["ticker"]

    # Inputs required for the Black–Litterman strategy
    market_weights = pd.Series([1 / len(tickers)] * len(tickers), index=tickers)
    views = pd.Series({tickers.iloc[0]: 0.05})
    confidences = pd.Series([0.5])

    strategies = [
        optimizer.OptimizationSettings(method="max_sharpe"),
        optimizer.OptimizationSettings(method="mvo"),
        optimizer.OptimizationSettings(method="mvp"),
        optimizer.OptimizationSettings(method="efficient_frontier", n_points=3),
        optimizer.OptimizationSettings(method="risk_parity"),
        optimizer.OptimizationSettings(method="sortino"),
        optimizer.OptimizationSettings(
            method="black_litterman",
            market_weights=market_weights,
            views=views,
            confidences=confidences,
        ),
    ]

    for settings in strategies:
        result = optimizer.optimize_from_file(
            norm_path,
            price_csv_path="data/weekly_prices.csv",
            settings=settings,
        )
        assert result["status"] == "success"
        weights = result["optimized_weights"]
        assert pytest.approx(1.0, rel=1e-3) == sum(weights.values())
