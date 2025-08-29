# optimizer.py
import os
from dataclasses import dataclass

import numpy as np
import pandas as pd
from pypfopt import expected_returns, risk_models

from strategies import (
    optimize_max_sharpe,
    optimize_mvo,
    optimize_mvp,
    generate_efficient_frontier,
    optimize_risk_parity,
    optimize_sortino_ratio,
    optimize_black_litterman,
)


@dataclass
class OptimizationSettings:
    """Container for strategy parameters."""

    method: str = "max_sharpe"
    target_return: float | None = None
    min_weight: float = 0.0
    max_weight: float = 1.0
    risk_free_rate: float = 0.02
    allow_shorting: bool = False
    n_points: int = 25
    downside_threshold: float = 0.0
    # Parameters for advanced strategies
    market_weights: pd.Series | None = None
    views: pd.DataFrame | None = None
    confidences: pd.Series | None = None


def optimize_portfolio(mu, S, settings: OptimizationSettings | None = None):
    """Route to the appropriate optimization strategy."""
    if settings is None:
        settings = OptimizationSettings()

    method = settings.method

    if method == "max_sharpe":
        return optimize_max_sharpe(mu, S, risk_free_rate=settings.risk_free_rate)
    if method == "mvo":
        return optimize_mvo(
            mu,
            S,
            target_return=settings.target_return,
            min_weight=settings.min_weight,
            max_weight=settings.max_weight,
            allow_shorting=settings.allow_shorting,
        )
    if method == "mvp":
        return optimize_mvp(
            S,
            min_weight=settings.min_weight,
            max_weight=settings.max_weight,
            allow_shorting=settings.allow_shorting,
        )
    if method == "efficient_frontier":
        return generate_efficient_frontier(
            mu,
            S,
            n_points=settings.n_points,
            min_weight=settings.min_weight,
            max_weight=settings.max_weight,
            allow_shorting=settings.allow_shorting,
        )
    if method == "risk_parity":
        return optimize_risk_parity(
            S,
            min_weight=settings.min_weight,
            max_weight=settings.max_weight,
        )
    if method == "sortino":
        return optimize_sortino_ratio(
            mu,
            S,
            downside_threshold=settings.downside_threshold,
            min_weight=settings.min_weight,
            max_weight=settings.max_weight,
            allow_shorting=settings.allow_shorting,
        )
    if method == "black_litterman":
        return optimize_black_litterman(
            settings.market_weights,
            S,
            settings.views,
            settings.confidences,
            risk_free_rate=settings.risk_free_rate,
        )
    # Default fallback
    return optimize_max_sharpe(mu, S, risk_free_rate=settings.risk_free_rate)

def optimize_from_file(
    normalized_csv_path,
    price_csv_path="weekly_prices.csv",
    price_start="2023-01-01",
    price_end="2024-01-01",
    settings: OptimizationSettings | None = None,
):
    try:
        if settings is None:
            settings = OptimizationSettings()
        # Load user portfolio (normalized CSV)
        df = pd.read_csv(normalized_csv_path)
        if not {'ticker', 'quantity', 'price'}.issubset(df.columns):
            return {"status": "error", "message": "Missing required columns in CSV."}

        # Step 1: Compute current weights
        df['value'] = df['quantity'] * df['price']
        total_value = df['value'].sum()
        df['weight'] = df['value'] / total_value

        tickers = df['ticker'].tolist()

        # Step 2: Load historical price data from CSV
        if not os.path.exists(price_csv_path):
            return {"status": "error", "message": f"Price CSV not found at: {price_csv_path}"}

        price_data = pd.read_csv(price_csv_path, index_col="Date", parse_dates=True)

        # Validate that all tickers exist in the data
        missing = [t for t in tickers if t not in price_data.columns]
        if missing:
            return {"status": "error", "message": f"Missing tickers in historical data: {missing}"}

        # Filter to user's tickers and date range
        price_data = price_data[tickers]
        price_data = price_data.loc[price_start:price_end]

        # Step 3: Compute expected returns and sample covariance
        mu = expected_returns.mean_historical_return(price_data)
        S = risk_models.sample_cov(price_data)
        returns = price_data.pct_change().dropna()

        if settings.method == "black_litterman" and settings.views is None:
            settings.views = mu
            if settings.market_weights is None:
                settings.market_weights = pd.Series(
                    1 / len(mu), index=mu.index
                )

        # Step 4: Optimize weights using selected strategy
        opt_result = optimize_portfolio(mu, S, settings)

        # ``optimize_portfolio`` normally returns ``(weights, perf)`` but the
        # efficient frontier strategy returns a list of portfolios.  Select the
        # first portfolio in that case and expose the full frontier in the
        # result for callers that need it.
        frontier = None
        if isinstance(opt_result, list):
            frontier = opt_result
            first = frontier[0] if frontier else {"weights": {}}
            weights = first.get("weights", {})
            perf = first
        else:
            weights, perf = opt_result

        frontier_mu = mu
        if (
            settings.method == "black_litterman"
            and isinstance(perf, dict)
            and "bl_returns" in perf
        ):
            frontier_mu = pd.Series(perf["bl_returns"])

        if frontier is None:
            frontier = generate_efficient_frontier(
                frontier_mu,
                S,
                n_points=settings.n_points,
                min_weight=settings.min_weight,
                max_weight=settings.max_weight,
                allow_shorting=settings.allow_shorting,
            )

        if isinstance(weights, dict):
            cleaned_weights = weights
        elif isinstance(weights, pd.Series):
            cleaned_weights = weights.to_dict()
        elif isinstance(weights, (list, np.ndarray)):
            cleaned_weights = dict(zip(tickers, list(weights)))
        else:
            cleaned_weights = dict(weights)

        # Step 5: Compare to current weights
        current_weights = dict(zip(df['ticker'], df['weight']))
        rebalance = {
            ticker: round(cleaned_weights.get(ticker, 0) - current_weights.get(ticker, 0), 4)
            for ticker in tickers
        }

        # Compute performance of current portfolio for plotting
        curr_w = df['weight'].values
        current_return = float(mu.values @ curr_w)
        current_risk = float((curr_w.T @ S.values @ curr_w) ** 0.5)

        # Prepare optimized weight vector aligned to tickers
        opt_w_series = pd.Series(cleaned_weights).reindex(tickers).fillna(0.0)
        opt_w = opt_w_series.values

        # Risk contributions before and after optimization
        port_var_before = float(curr_w.T @ S.values @ curr_w)
        if port_var_before != 0:
            rc_before = curr_w * (S.values @ curr_w) / port_var_before
        else:
            rc_before = np.zeros_like(curr_w)
        port_var_after = float(opt_w.T @ S.values @ opt_w)
        if port_var_after != 0:
            rc_after = opt_w * (S.values @ opt_w) / port_var_after
        else:
            rc_after = np.zeros_like(opt_w)
        risk_contrib_before = dict(zip(tickers, rc_before))
        risk_contrib_after = dict(zip(tickers, rc_after))

        # Cumulative returns for current and optimized portfolios
        port_ret_before = (1 + returns.dot(curr_w)).cumprod()
        port_ret_after = (1 + returns.dot(opt_w)).cumprod()
        cumulative = {
            "before": [
                {"date": d.strftime("%Y-%m-%d"), "value": float(v)}
                for d, v in port_ret_before.items()
            ],
            "after": [
                {"date": d.strftime("%Y-%m-%d"), "value": float(v)}
                for d, v in port_ret_after.items()
            ],
        }

        # Correlation matrix of asset returns
        corr = returns.corr()
        correlation = {
            "tickers": corr.columns.tolist(),
            "matrix": corr.values.tolist(),
        }

        result = {
            "status": "success",
            "tickers": tickers,
            "current_weights": current_weights,
            "optimized_weights": cleaned_weights,
            "rebalance_suggestions": rebalance,
            "current_return": current_return,
            "current_risk": current_risk,
            "risk_contrib_before": risk_contrib_before,
            "risk_contrib_after": risk_contrib_after,
            "cumulative": cumulative,
            "correlation": correlation,
        }
        if frontier is not None:
            result["frontier"] = frontier
        if isinstance(perf, dict):
            result.update({k: v for k, v in perf.items() if k != "weights"})
        return result

    except Exception as e:
        return {"status": "error", "message": str(e)}
