import json
import sys
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parents[2]))
from evaluation.baseline import load_scores, compare_to_baseline


def test_load_scores_missing_and_invalid(tmp_path: Path) -> None:
    missing = tmp_path / "missing.json"
    assert load_scores(missing) == []

    invalid = tmp_path / "invalid.json"
    invalid.write_text("not json", encoding="utf-8")
    assert load_scores(invalid) == []


def test_compare_to_baseline(tmp_path: Path) -> None:
    results_file = tmp_path / "results.json"
    data = {"quiz_results": [{"score": 0.7}, {"score": 0.9}]}
    results_file.write_text(json.dumps(data), encoding="utf-8")

    summary = compare_to_baseline(results_file, baseline=0.5)
    assert summary["average_score"] == pytest.approx(0.8)
    assert summary["baseline_score"] == 0.5
    assert summary["improvement"] == pytest.approx(0.3)
