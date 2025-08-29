"""Utilities for scoring the System Usability Scale (SUS)."""

from __future__ import annotations

from typing import List


def calculate_sus_score(responses: List[int]) -> float:
    """Compute SUS score from a list of 10 responses.

    Each response must be an integer between 1 and 5. The score is scaled to
    0-100 as per standard SUS methodology.
    """
    if len(responses) != 10:
        raise ValueError("SUS requires exactly 10 responses")
    adjusted = []
    for i, r in enumerate(responses):
        if not 1 <= r <= 5:
            raise ValueError("SUS responses must be between 1 and 5")
        adjusted.append(r - 1 if i % 2 == 0 else 5 - r)
    return sum(adjusted) * 2.5
