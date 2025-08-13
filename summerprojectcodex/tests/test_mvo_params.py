import pandas as pd
import numpy as np

from strategies import optimize_mvo


def test_mvo_respects_bounds_and_shorting():
    mu = pd.Series([0.1, 0.12], index=["A", "B"])
    S = pd.DataFrame([[0.1, 0.02], [0.02, 0.08]], index=mu.index, columns=mu.index)

    weights1, _ = optimize_mvo(mu, S, target_return=0.11, min_weight=0.0, max_weight=0.6, allow_shorting=False)
    assert all(0.0 - 1e-6 <= w <= 0.6 + 1e-6 for w in weights1.values())
    assert abs(sum(weights1.values()) - 1.0) < 1e-6

    weights2, _ = optimize_mvo(mu, S, target_return=0.05, min_weight=-0.5, max_weight=1.5, allow_shorting=True)
    assert all(-0.5 - 1e-6 <= w <= 1.5 + 1e-6 for w in weights2.values())
    assert abs(sum(weights2.values()) - 1.0) < 1e-6
