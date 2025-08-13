import pandas as pd
import numpy as np

from strategies import optimize_max_sharpe


def test_max_sharpe_handles_risk_free_variations():
    mu = pd.Series([0.1, 0.12], index=["A", "B"])
    S = pd.DataFrame([[0.1, 0.02], [0.02, 0.08]], index=mu.index, columns=mu.index)

    for rfr in (-0.01, 0.1):
        weights, perf = optimize_max_sharpe(mu, S, risk_free_rate=rfr)
        assert isinstance(weights, dict)
        assert abs(sum(weights.values()) - 1.0) < 1e-6
        assert "sharpe" in perf
        assert np.isfinite(perf["sharpe"])
