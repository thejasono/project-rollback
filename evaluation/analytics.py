"""Analytics helpers for evaluation quiz results."""

from __future__ import annotations

import random
from statistics import mean, median, stdev
from typing import Dict, Iterable, List, Tuple

from .schemas import QuizResult


def group_pairs(results: Iterable[QuizResult]) -> Dict[str, List[Tuple[QuizResult, QuizResult]]]:
    """Group results into pre/post pairs keyed by tool_id."""

    by_user_tool: Dict[Tuple[str, str], Dict[str, QuizResult]] = {}
    for res in results:
        key = (res.submission.user_id, res.submission.tool_id)
        phase = res.submission.phase
        by_user_tool.setdefault(key, {})[phase] = res
    grouped: Dict[str, List[Tuple[QuizResult, QuizResult]]] = {}
    for (user, tool), phases in by_user_tool.items():
        pre = phases.get("pre")
        post = phases.get("post")
        if pre and post:
            grouped.setdefault(tool, []).append((pre, post))
    return grouped


def compute_metrics(
    pairs: List[Tuple[QuizResult, QuizResult]],
    filter_attention: bool = False,
) -> Dict[str, float]:
    """Compute aggregate statistics for a list of pre/post pairs."""

    pre_scores: List[int] = []
    post_scores: List[int] = []
    deltas: List[int] = []
    gains: List[float] = []
    conf_pre: List[int] = []
    conf_post: List[int] = []
    conf_delta: List[int] = []
    likert_ease: List[int] = []
    likert_learning: List[int] = []
    likert_comp: List[int] = []
    attention_flags: List[bool] = []
    elapsed: List[int] = []

    for pre, post in pairs:
        if filter_attention and post.passed_attention_check is False:
            continue
        pre_scores.append(pre.score_raw)
        post_scores.append(post.score_raw)
        delta = post.score_raw - pre.score_raw
        deltas.append(delta)
        if pre.score_raw != 5:
            gains.append((post.score_raw - pre.score_raw) / (5 - pre.score_raw))
        if pre.submission.q0b_confidence_pre is not None:
            conf_pre.append(pre.submission.q0b_confidence_pre)
        if post.submission.q0c_confidence_post is not None:
            conf_post.append(post.submission.q0c_confidence_post)
        if (
            pre.submission.q0b_confidence_pre is not None
            and post.submission.q0c_confidence_post is not None
        ):
            conf_delta.append(
                post.submission.q0c_confidence_post - pre.submission.q0b_confidence_pre
            )
        if post.submission.q6_ease is not None:
            likert_ease.append(post.submission.q6_ease)
        if post.submission.q7_learning is not None:
            likert_learning.append(post.submission.q7_learning)
        if post.submission.q8_comparative is not None:
            likert_comp.append(post.submission.q8_comparative)
        if post.passed_attention_check is not None:
            attention_flags.append(post.passed_attention_check)
        if post.elapsed_seconds is not None:
            elapsed.append(post.elapsed_seconds)

    metrics: Dict[str, float] = {"N": len(deltas)}
    metrics.update(
        {
            "mu_pre": mean(pre_scores) if pre_scores else None,
            "mu_post": mean(post_scores) if post_scores else None,
            "mu_delta": mean(deltas) if deltas else None,
            "mu_g": mean(gains) if gains else None,
            "mu_conf_pre": mean(conf_pre) if conf_pre else None,
            "mu_conf_post": mean(conf_post) if conf_post else None,
            "mu_conf_delta": mean(conf_delta) if conf_delta else None,
            "mu_likert_ease": mean(likert_ease) if likert_ease else None,
            "mu_likert_learning": mean(likert_learning) if likert_learning else None,
            "mu_likert_comparative": mean(likert_comp) if likert_comp else None,
            "pct_passed_attention_check": (sum(attention_flags) / len(attention_flags) * 100)
            if attention_flags
            else None,
            "median_elapsed_seconds": median(elapsed) if elapsed else None,
        }
    )

    # Paired Cohen's d
    if len(deltas) >= 2:
        metrics["cohens_d"] = mean(deltas) / stdev(deltas)
    else:
        metrics["cohens_d"] = None

    # Bootstrap CI for delta
    if deltas:
        boot = []
        for _ in range(1000):
            sample = [random.choice(deltas) for _ in deltas]
            boot.append(mean(sample))
        boot.sort()
        lo = boot[int(0.025 * len(boot))]
        hi = boot[int(0.975 * len(boot))]
        metrics["ci_delta"] = [lo, hi]
    else:
        metrics["ci_delta"] = [None, None]
    return metrics


def pairs_to_list(
    pairs_by_tool: Dict[str, List[Tuple[QuizResult, QuizResult]]],
    filter_attention: bool = False,
) -> List[Dict[str, object]]:
    """Utility for verbose output of individual pairs."""

    rows: List[Dict[str, object]] = []
    for tool, pairs in pairs_by_tool.items():
        for pre, post in pairs:
            if filter_attention and post.passed_attention_check is False:
                continue
            rows.append(
                {
                    "user_id": pre.submission.user_id,
                    "tool_id": tool,
                    "pre": pre.score_raw,
                    "post": post.score_raw,
                    "delta": post.score_raw - pre.score_raw,
                }
            )
    return rows
