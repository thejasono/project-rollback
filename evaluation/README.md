# Evaluation

This package collects user interactions and quiz results to measure how well
users understand portfolio risk metrics.

## Recording Data

Use `record_interaction` and `record_quiz_result` to append events and quiz
scores to `evaluation_results.json`:

```python
from evaluation import record_interaction, record_quiz_result

record_interaction("user1", "viewed_tutorial")
record_quiz_result("user1", 0.8, {"question": "risk metric"})
```

## Baseline Comparison

A simple static tutorial yields a baseline risk-metric comprehension score of
`0.6`. To compare collected results against this baseline, run:

```bash
python evaluation/baseline.py evaluation_results.json
```

The script prints average quiz scores and the improvement over the baseline.

## Metrics

- **Risk-metric comprehension score** – average quiz score assessing knowledge
  of risk measures such as variance and Value at Risk.
- **Interaction count** – number of user interaction events recorded.
- **Improvement over baseline** – difference between the average quiz score and
  the baseline static tutorial score.
