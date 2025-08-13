from normalizer import normalize_csv_file
from optimizer import optimize_from_file
from utils import get_output_path


DEFAULT_PORTFOLIO = "data/mock_portfolio.csv"
DEFAULT_PRICE_CSV = "data/weekly_prices.csv"


def run_pipeline(
    raw_csv_path: str = DEFAULT_PORTFOLIO,
    price_csv_path: str = DEFAULT_PRICE_CSV,
    price_start: str = "2023-01-01",
    price_end: str = "2024-01-01",
):
    """Run full normalization and optimization pipeline on a raw CSV."""
    normalized_path = get_output_path(raw_csv_path)
    normalize_csv_file(raw_csv_path, normalized_path)
    return optimize_from_file(
        normalized_path,
        price_csv_path=price_csv_path,
        price_start=price_start,
        price_end=price_end,
    )


if __name__ == "__main__":
    import sys

    if len(sys.argv) == 2:
        csv_path = sys.argv[1]
    elif len(sys.argv) == 1:
        csv_path = DEFAULT_PORTFOLIO
    else:
        print("Usage: python engine.py [raw_csv]")
        sys.exit(1)

    results = run_pipeline(csv_path)
    print(results)
