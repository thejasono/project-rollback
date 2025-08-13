import sys
from pathlib import Path

import pandas as pd
import numpy as np

# Ensure project root is on path
sys.path.append(str(Path(__file__).resolve().parents[1]))

from strategies import (
    optimize_risk_parity,
    optimize_sortino_ratio,
    optimize_black_litterman,
)


def test_optimize_risk_parity():
    S = pd.DataFrame(np.eye(3), columns=["A", "B", "C"])
    w, perf = optimize_risk_parity(S)
    assert isinstance(w, dict)
    assert abs(sum(w.values()) - 1.0) < 1e-6


def test_optimize_sortino_ratio():
    mu = pd.Series([0.1, 0.05, -0.02], index=["A", "B", "C"])
    S = pd.DataFrame(np.eye(3), columns=mu.index, index=mu.index)
    w, perf = optimize_sortino_ratio(mu, S)
    assert "sortino" in perf


def test_optimize_black_litterman():
    S = pd.DataFrame(np.eye(3), columns=["A", "B", "C"])
    market_weights = pd.Series([0.4, 0.3, 0.3], index=S.columns)
    views = pd.DataFrame({"A": [0.08], "B": [0.06]}).T
    confidences = pd.Series([0.5], index=[0])
    w, perf = optimize_black_litterman(market_weights, S, views, confidences)
    assert isinstance(w, dict)
