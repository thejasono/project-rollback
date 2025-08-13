import pandas as pd
import numpy as np

from strategies import optimize_risk_parity


def test_risk_parity_respects_bounds():
    S = pd.DataFrame(np.eye(3), columns=["A", "B", "C"], index=["A", "B", "C"])

    w1, _ = optimize_risk_parity(S, min_weight=0.0, max_weight=1.0)
    assert all(0.0 - 1e-6 <= w <= 1.0 + 1e-6 for w in w1.values())
    assert abs(sum(w1.values()) - 1.0) < 1e-6

    w2, _ = optimize_risk_parity(S, min_weight=-0.5, max_weight=0.8)
    assert all(-0.5 - 1e-6 <= w <= 0.8 + 1e-6 for w in w2.values())
    assert abs(sum(w2.values()) - 1.0) < 1e-6
