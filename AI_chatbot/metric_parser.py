import re

def parse_metrics(text: str) -> dict:
    patterns = {
        'sharpe_ratio': r'sharpe ratio\s*(?:is|:)?\s*(-?\d+\.?\d*)',
        'sortino_ratio': r'sortino ratio\s*(?:is|:)?\s*(-?\d+\.?\d*)',
        'volatility': r'volatility\s*(?:is|:)?\s*(\d+\.?\d*)\s*%',
        'expected_return': r'expected return\s*(?:is|:)?\s*(-?\d+\.?\d*)\s*%',
        'alpha': r'alpha\s*(?:is|:)?\s*(-?\d+\.?\d*)',
        'beta': r'beta\s*(?:is|:)?\s*(-?\d+\.?\d*)',
        'efficient_frontier_position': r'(?:position on|along)?\s*efficient frontier\s*(?:is|:)?\s*(\d+\.?\d*)'
    }

    results = {}
    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            results[key] = float(match.group(1))
    return results
