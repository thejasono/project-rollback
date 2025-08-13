import pandas as pd
import numpy as np

from strategies import generate_efficient_frontier


def test_efficient_frontier_points_and_bounds():
    mu = pd.Series([0.1, 0.12, 0.07], index=["A", "B", "C"])
    S = pd.DataFrame(np.eye(3) * 0.05, index=mu.index, columns=mu.index)

    frontier1 = generate_efficient_frontier(mu, S, n_points=3, min_weight=0.0, max_weight=1.0, allow_shorting=False)
    assert len(frontier1) == 3
    assert all(abs(sum(pt["weights"].values()) - 1.0) < 1e-6 for pt in frontier1)

    frontier2 = generate_efficient_frontier(mu, S, n_points=8, min_weight=-0.5, max_weight=1.0, allow_shorting=True)
    assert len(frontier2) == 8
    assert all(abs(sum(pt["weights"].values()) - 1.0) < 1e-6 for pt in frontier2)
