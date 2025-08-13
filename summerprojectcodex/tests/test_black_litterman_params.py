import pandas as pd
import numpy as np

from strategies import optimize_black_litterman


def test_black_litterman_risk_free_variations():
    S = pd.DataFrame(np.eye(2), columns=["A", "B"], index=["A", "B"])
    market_weights = pd.Series([0.6, 0.4], index=S.columns)
    views = pd.Series({"A": 0.08})
    confidences = pd.Series([0.5])

    for rfr in (0.0, 0.05):
        w, perf = optimize_black_litterman(market_weights, S, views, confidences, risk_free_rate=rfr)
        assert isinstance(w, dict)
        assert abs(sum(w.values()) - 1.0) < 1e-6
        assert "bl_returns" in perf
