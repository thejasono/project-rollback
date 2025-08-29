import numpy as np
import pandas as pd
import cvxpy as cp

from pypfopt import EfficientFrontier


def optimize_max_sharpe(mu, S, risk_free_rate=0.02):
    """Maximize portfolio Sharpe ratio using PyPortfolioOpt."""
    ef = EfficientFrontier(mu, S)
    ef.max_sharpe(risk_free_rate=risk_free_rate)
    cleaned = ef.clean_weights()
    ret, vol, sharpe = ef.portfolio_performance(risk_free_rate=risk_free_rate)
    return cleaned, {"return": ret, "risk": vol, "sharpe": sharpe}


def optimize_mvo(
    mu,
    S,
    target_return=None,
    min_weight=0.0,
    max_weight=1.0,
    allow_shorting=False,
):
    """Mean-variance optimization using cvxpy."""
    tickers = list(mu.index)
    n = len(tickers)
    w = cp.Variable(n)
    objective = cp.quad_form(w, S.values)
    constraints = [cp.sum(w) == 1]
    if target_return is not None:
        constraints.append(mu.values @ w >= target_return)
    if not allow_shorting and min_weight >= 0:
        constraints.append(w >= min_weight)
    else:
        constraints.append(w >= min_weight)
    constraints.append(w <= max_weight)
    prob = cp.Problem(cp.Minimize(objective), constraints)
    prob.solve(solver=cp.SCS)
    weights = np.array(w.value).flatten()
    cleaned = dict(zip(tickers, weights))
    port_return = float(mu.values @ weights)
    port_var = float(weights.T @ S.values @ weights)
    return cleaned, {"return": port_return, "risk": np.sqrt(port_var)}


def optimize_mvp(S, min_weight=0.0, max_weight=1.0, allow_shorting=False):
    """Minimum variance portfolio ignoring expected returns."""
    tickers = list(S.columns)
    n = len(tickers)
    w = cp.Variable(n)
    objective = cp.quad_form(w, S.values)
    constraints = [cp.sum(w) == 1]
    if not allow_shorting and min_weight >= 0:
        constraints.append(w >= min_weight)
    else:
        constraints.append(w >= min_weight)
    constraints.append(w <= max_weight)
    prob = cp.Problem(cp.Minimize(objective), constraints)
    prob.solve(solver=cp.SCS)
    weights = np.array(w.value).flatten()
    cleaned = dict(zip(tickers, weights))
    port_var = float(weights.T @ S.values @ weights)
    return cleaned, {"risk": np.sqrt(port_var)}


def generate_efficient_frontier(mu, S, n_points=25, **kwargs):
    """Generate efficient frontier by sweeping target returns."""
    target_returns = np.linspace(mu.min(), mu.max(), n_points)
    frontier = []
    for r in target_returns:
        weights, perf = optimize_mvo(mu, S, target_return=r, **kwargs)
        frontier.append({"return": perf["return"], "risk": perf["risk"], "weights": weights})
    return frontier


def optimize_risk_parity(S, min_weight=0.0, max_weight=1.0):
    """Equal Risk Contribution (Risk Parity) optimization.

    The algorithm iteratively scales weights so that each asset contributes the
    same amount of risk (variance contribution) to the overall portfolio. This
    avoids concentrating risk in a single asset regardless of its weight.

    Args:
        S (pd.DataFrame): Covariance matrix.
        min_weight (float): Minimum asset weight.
        max_weight (float): Maximum asset weight.

    Returns:
        tuple[dict, dict]: cleaned weights and risk metrics.
    """

    tickers = list(S.columns)
    n = len(tickers)
    w = np.ones(n) / n
    cov = S.values

    def risk_contributions(weights: np.ndarray) -> np.ndarray:
        """Return each asset's contribution to portfolio variance."""
        port_var = float(weights.T @ cov @ weights)
        marg_contrib = cov @ weights
        return weights * marg_contrib / (port_var + 1e-16)

    target = np.ones(n) / n
    for _ in range(1000):
        rc = risk_contributions(w)
        diff = rc - target
        if np.all(np.abs(diff) < 1e-8):
            break
        w *= target / (rc + 1e-16)
        w = np.clip(w, min_weight, max_weight)
        if w.sum() == 0:
            w = np.ones(n) / n
        else:
            w /= w.sum()

    cleaned = dict(zip(tickers, w))
    port_var = float(w.T @ cov @ w)
    return cleaned, {"risk": np.sqrt(port_var)}


def optimize_sortino_ratio(
    mu,
    S,
    downside_threshold=0.0,
    min_weight=0.0,
    max_weight=1.0,
    allow_shorting=False,
):
    """Sortino ratio optimization using downside deviation.

    The objective maximizes ``(mu^T w - MAR)`` subject to the portfolio
    downside variance being constrained to ``1``. This mirrors the standard
    transformation used when maximizing the Sharpe ratio and results in a
    tractable convex program.

    Args:
        mu (pd.Series): Expected returns.
        S (pd.DataFrame): Covariance matrix.
        downside_threshold (float): Minimum acceptable return (MAR).
        min_weight (float): Minimum asset weight.
        max_weight (float): Maximum asset weight.
        allow_shorting (bool): Whether to permit negative weights.

    Returns:
        tuple[dict, dict]: cleaned weights and performance metrics.
    """

    tickers = list(mu.index)
    n = len(tickers)

    # Approximate downside covariance by zeroing covariances from assets with
    # expected return above the threshold.
    mask = (mu < downside_threshold).astype(float)
    semi_cov = S.values * np.outer(mask, mask)

    w = cp.Variable(n)
    objective = cp.Maximize(mu.values @ w - downside_threshold)
    constraints = [cp.sum(w) == 1]

    if not allow_shorting and min_weight < 0:
        constraints.append(w >= 0)
    else:
        constraints.append(w >= min_weight)
    constraints.append(w <= max_weight)

    if semi_cov.sum() > 0:
        constraints.append(cp.quad_form(w, semi_cov) <= 1)
    prob = cp.Problem(objective, constraints)
    prob.solve(solver=cp.SCS)

    weights = np.array(w.value).flatten()
    cleaned = dict(zip(tickers, weights))

    port_return = float(mu.values @ weights)
    downside = float(np.sqrt(weights.T @ semi_cov @ weights))
    sortino = (port_return - downside_threshold) / (downside + 1e-8)
    return cleaned, {"return": port_return, "downside": downside, "sortino": sortino}


def optimize_black_litterman(market_weights, S, views, confidences, risk_free_rate=0.02):
    """Black–Litterman model.

    Combines prior market equilibrium returns with investor views to produce a
    new set of expected returns, then solves a standard max-Sharpe problem.

    Args:
        market_weights (pd.Series): Market-capitalisation weights of the assets.
        S (pd.DataFrame): Covariance matrix.
        views (pd.DataFrame | pd.Series): Views on specific asset returns.
        confidences (pd.Series): Confidence for each view in the range ``(0,1]``.
        risk_free_rate (float): Risk-free rate used when solving for max Sharpe.

    Returns:
        tuple[dict, dict]: cleaned weights and updated expectations.
    """

    tickers = list(S.columns)
    cov = S.values

    # Risk aversion and uncertainty scaling parameters commonly used in BL
    delta = 2.5
    tau = 0.05

    if isinstance(views, pd.DataFrame):
        if "view" in views.columns:
            Q = views["view"].values.astype(float)
            P_df = views.drop(columns=["view"]).reindex(columns=tickers).fillna(0.0)
            P = P_df.values.astype(float)
        elif views.shape[1] == 1:
            views = views.iloc[:, 0]
            Q = views.values.astype(float)
            P = np.zeros((len(views), len(tickers)))
            for i, asset in enumerate(views.index):
                if asset in tickers:
                    P[i, tickers.index(asset)] = 1.0
                else:
                    raise ValueError(f"View asset {asset} not in covariance matrix")
        else:
            raise ValueError("Views DataFrame must contain a 'view' column or a single column")
    elif views is None or len(views) == 0:
        P = np.zeros((0, len(tickers)))
        Q = np.array([])
    else:
        views = pd.Series(views)
        Q = views.values.astype(float)
        P = np.zeros((len(views), len(tickers)))
        for i, asset in enumerate(views.index):
            if asset in tickers:
                P[i, tickers.index(asset)] = 1.0
            else:
                raise ValueError(f"View asset {asset} not in covariance matrix")

    if confidences is None:
        confidences = pd.Series(np.ones(len(Q)))

    pi = delta * cov @ market_weights.loc[tickers].values
    if len(Q) > 0:
        omega = np.diag(np.diag(P @ (tau * cov) @ P.T)) / confidences.values[:, None]
        middle = np.linalg.inv(np.linalg.inv(tau * cov) + P.T @ np.linalg.inv(omega) @ P)
        posterior_mean = middle @ (
            np.linalg.inv(tau * cov) @ pi + P.T @ np.linalg.inv(omega) @ Q
        )
    else:
        posterior_mean = pi

    mu_bl = pd.Series(posterior_mean, index=tickers)

    weights, perf = optimize_max_sharpe(mu_bl, S, risk_free_rate=risk_free_rate)
    perf["bl_returns"] = mu_bl.to_dict()
    return weights, perf
