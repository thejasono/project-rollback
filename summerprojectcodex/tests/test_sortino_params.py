import pandas as pd
import numpy as np

from strategies import optimize_sortino_ratio


def test_sortino_handles_thresholds_and_shorting():
    mu = pd.Series([0.1, 0.05, -0.02], index=["A", "B", "C"])
    S = pd.DataFrame(np.eye(3), index=mu.index, columns=mu.index)

    w1, perf1 = optimize_sortino_ratio(mu, S, downside_threshold=-0.05)
    assert "sortino" in perf1
    assert abs(sum(w1.values()) - 1.0) < 1e-6

    w2, perf2 = optimize_sortino_ratio(
        mu,
        S,
        downside_threshold=0.1,
        min_weight=-1.0,
        max_weight=1.0,
        allow_shorting=True,
    )
    assert all(-1.0 - 1e-6 <= w <= 1.0 + 1e-6 for w in w2.values())
    assert "sortino" in perf2
