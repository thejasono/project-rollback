"""Baseline comparison utilities.

This script compares recorded quiz scores against a baseline obtained from a
simple static tutorial.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from statistics import mean
from typing import Any, Dict, List

STATIC_TUTORIAL_SCORE = 0.6


def load_scores(path: Path) -> List[float]:
    if not path.exists():
        return []
    try:
        with path.open(encoding="utf-8") as fh:
            data: Dict[str, Any] = json.load(fh)
    except (OSError, json.JSONDecodeError, TypeError):
        return []
    return [entry.get("score", 0.0) for entry in data.get("quiz_results", [])]


def compare_to_baseline(results_path: Path, baseline: float = STATIC_TUTORIAL_SCORE) -> Dict[str, float]:
    scores = load_scores(results_path)
    average = mean(scores) if scores else 0.0
    return {
        "average_score": average,
        "baseline_score": baseline,
        "improvement": average - baseline,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare quiz results with a baseline tutorial.")
    parser.add_argument("results", type=Path, help="Path to evaluation results JSON file")
    parser.add_argument("--baseline", type=float, default=STATIC_TUTORIAL_SCORE,
                        help="Baseline comprehension score from static tutorial")
    args = parser.parse_args()
    summary = compare_to_baseline(args.results, args.baseline)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
