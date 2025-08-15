import shutil
import sys
from pathlib import Path

import pandas as pd
import pytest

# Allow imports from project root
sys.path.append(str(Path(__file__).resolve().parents[1]))
from normalizer import normalize_csv_file, normalize_zip_file, REQUIRED_COLUMNS
from optimizer import optimize_from_file


def test_normalize_csv_file(tmp_path):
    src = Path('data') / 'mock_portfolio.csv'
    dest = tmp_path / 'mock_portfolio.csv'
    shutil.copy(src, dest)

    output = tmp_path / 'normalized.csv'
    normalize_csv_file(dest, output)

    assert output.exists()
    df = pd.read_csv(output)
    assert REQUIRED_COLUMNS.issubset(df.columns)


def test_optimize_from_file(tmp_path):
    src = Path("data") / "mock_portfolio.csv"
    dest = tmp_path / "mock_portfolio.csv"
    shutil.copy(src, dest)

    normalized = tmp_path / "normalized.csv"
    normalize_csv_file(dest, normalized)

    result = optimize_from_file(normalized, price_csv_path="data/weekly_prices.csv")
    assert result.get("status") == "success"
    assert "optimized_weights" in result
    assert "rebalance_suggestions" in result


def test_normalize_zip_rejects_traversal(tmp_path):
    import zipfile
    evil_zip = tmp_path / "evil.zip"
    with zipfile.ZipFile(evil_zip, "w") as z:
        z.writestr("../evil.csv", "ticker,quantity,price\nAAPL,1,1")
    out_dir = tmp_path / "out"
    out_dir.mkdir()
    with pytest.raises(ValueError):
        normalize_zip_file(evil_zip, out_dir)
