# strategy_prompts.py

# strategy_prompts.py

strategy_templates = {
    "mean_variance": """You are an educational guide.
Explain:
- How Mean‑Variance Optimization (MVO) balances expected return against portfolio variance with a simple example.
- In the app, running this strategy shifts the point on the efficient frontier, updates the KPIGrid, and displays before/after allocation and risk contribution charts.
- The trade-off curve (efficient frontier) and choosing a point based on risk tolerance.
- The need for accurate estimates of returns and the covariance matrix, and how estimation error can hurt results.
- Practical limitations such as sensitivity to inputs and diversification issues.
- Historical data may not predict future results, and rebalancing can incur trading fees and tax consequences; align choices with personal risk tolerance.
- This guidance is for learning purposes only.
""",

    "max_sharpe": """You are an educational guide.
Explain:
- That Max Sharpe means maximizing excess return per unit of risk (Sharpe ratio) with an intuitive example.
- In the interface you can see the efficient frontier move, KPIGrid comparisons, and updated allocation and risk contribution visuals when this strategy runs.
- Why this is a popular strategy: focus on risk‑adjusted performance.
- Assumptions: stable risk‑free rate and roughly normal return distribution.
- How to interpret high vs low Sharpe: what counts as "good" or "bad".
- Historical data can't guarantee future performance, and rebalancing toward higher Sharpe weights may trigger fees and taxes; consider your risk tolerance.
- This guidance is for learning purposes only.
""",

    "min_variance": """You are an educational guide.
Explain:
- That the Minimum Variance Portfolio looks for the lowest possible risk, irrespective of return.
- Running it in the app nudges the efficient frontier toward lower risk and the KPIGrid, allocation, and risk contribution charts show the shift.
- When it's useful: ultra‑conservative or risk‑averse investors.
- Trade‑offs: often low expected return; may lead to concentrated or extreme weights.
- Past volatility patterns may change; rebalancing to lower-risk weights can still incur fees and taxes, so ensure it suits your risk tolerance.
- This guidance is for learning purposes only.
""",

    "efficient_frontier": """You are an educational guide.
Explain:
- What the efficient frontier is: all optimal portfolios offering best return for a given risk.
- What it means to be left or right along the tangent/portfolio curve.
- Why some portfolios are “dominated” and should be avoided.
- This guidance is for learning purposes only.
""",

    "black_litterman": """You are an educational guide.
Explain:
- The intuition: blending market equilibrium (implied returns) with investor views.
- How views and confidence levels affect the posterior expected returns.
- How output can feed into a mean‑variance optimizer with constraints.
- Why it helps mitigate estimation error compared to raw MVO.
- This guidance is for learning purposes only.
""",

    "risk_parity": """You are an educational guide.
Explain:
- The idea of equalizing risk contribution across assets rather than equal weights.
- How asset volatility and correlations determine contributions.
- Advantages: better diversification and systematic risk allocation.
- In the app, KPIGrid metrics, allocation charts, and risk contribution bars demonstrate how the portfolio balances risk after optimization.
- Limitations: may overweight low‑return assets if not adjusted.
- Historical correlations may shift over time, and rebalancing to equalize risk can create trading costs and tax events; adjust to your own risk tolerance.
- This guidance is for learning purposes only.
""",

    "sortino": """You are an educational guide.
Explain:
- The difference between Sortino (downside risk) and Sharpe (total risk).
- When Sortino is preferred: for downside-sensitive investors.
- Interpreting high vs low Sortino values and typical benchmarks.
- This guidance is for learning purposes only.
""",

    "cvar": """You are an educational guide.
Explain:
- What Conditional Value at Risk (CVaR) is: average loss beyond a percentile (tail risk).
- How CVaR minimization focuses on extreme loss scenarios, not just volatility.
- When it's used: regulatory or highly risk‑averse contexts.
- Practical considerations: scenario generation and optimization complexity.
- This guidance is for learning purposes only.
""",

    "diversification_ratio": """You are an educational guide.
Explain:
- What the diversification ratio is: ratio of weighted average individual volatilities to overall portfolio volatility.
- How maximizing it tends to increase diversification.
- Benefits: spreads risk across assets effectively.
- Caveats: may reduce expected return if volatilities vary widely.
- This guidance is for learning purposes only.
"""
}

def get_prompt_for_strategy(strategy_name: str) -> str:
    return strategy_templates.get(strategy_name.lower(), "")
