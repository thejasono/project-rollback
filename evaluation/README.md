# Evaluation

This package collects user interactions and quiz results to measure how well
users understand portfolio risk metrics.

## Recording Data

Use `record_interaction` and `record_quiz_result` to append events and quiz
scores to `evaluation_results.json`:

```python
from evaluation import record_interaction, record_quiz_result

record_interaction("user1", "viewed_tutorial")
record_quiz_result("user1", "Alice", 0.8, {"question": "risk metric"})

{
  "user_id": "user1",
  "user_name": "Alice",
  "score": 0.8,
  "answers": [
    { "question_id": "q1", "selected_option": "a" }
  ],
  "timestamp": "2023-01-01T00:00:00",
  "metadata": {}
}
```

## Survey Gaps and Recommendations

The frontend only links to a two-question knowledge quiz, giving limited
quantitative insight into user experience or learning gains.

### Adopt a standardized usability metric

A short, validated instrument like the System Usability Scale (SUS)
produces a single 0-100 score that can be benchmarked against competing
tools.

**Suggested task:** Integrate the System Usability Scale.

### Measure learning via pre/post comparison

No baseline is captured, so improvements attributable to the tool cannot
be quantified.

**Suggested task:** Add a pre-session baseline quiz.

### Capture problem-statement alignment and satisfaction

Self-reported understanding, confidence, and satisfaction help validate
the learning objectives but are absent.

**Suggested task:** Collect Likert ratings on learning objectives.

These additions will yield objective scores (knowledge gain),
standardized usability metrics (SUS), and subjective ratings tied to the
problem statement—providing a robust quantitative basis for comparing
this optimizer against alternative tools.
