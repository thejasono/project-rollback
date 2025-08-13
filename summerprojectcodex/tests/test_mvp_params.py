import pandas as pd
import numpy as np

from strategies import optimize_mvp


def test_mvp_weight_bounds_and_shorting():
    S = pd.DataFrame([[0.1, 0.02], [0.02, 0.08]], index=["A", "B"], columns=["A", "B"])

    w1, _ = optimize_mvp(S, min_weight=0.0, max_weight=0.7, allow_shorting=False)
    assert all(0.0 - 1e-6 <= w <= 0.7 + 1e-6 for w in w1.values())
    assert abs(sum(w1.values()) - 1.0) < 1e-6

    w2, _ = optimize_mvp(S, min_weight=-1.0, max_weight=1.0, allow_shorting=True)
    assert all(-1.0 - 1e-6 <= w <= 1.0 + 1e-6 for w in w2.values())
    assert abs(sum(w2.values()) - 1.0) < 1e-6
