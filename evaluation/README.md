# Evaluation

This package collects user interactions and quiz results to measure how well
users understand portfolio risk metrics.

## Recording Data

Use `record_interaction` and `record_quiz_result` to append events and quiz
scores to `evaluation_results.json`. The `phase` argument differentiates
baseline ("pre") from post-session ("post") quizzes:

```python
from evaluation import (
    record_interaction,
    record_quiz_result,
    record_baseline_quiz_result,
)

record_interaction("user1", "viewed_tutorial")
record_quiz_result("user1", "Alice", 0.8, {"question": "risk metric"})
record_baseline_quiz_result("user1", "Alice", 0.5, {"question": "risk metric"})

{
  "user_id": "user1",
  "user_name": "Alice",
  "score": 0.8,
  "answers": [
    { "question_id": "q1", "selected_option": "a" }
  ],
  "timestamp": "2023-01-01T00:00:00",
  "metadata": {},
  "phase": "post"
}
```

## Survey Gaps and Recommendations

The frontend only links to a two-question knowledge quiz, giving limited
quantitative insight into user experience or learning gains.

### Adopt a standardized usability metric


Use `record_sus_score` to store responses to the System Usability Scale and
compute a benchmarkable 0-100 usability score.

### Measure learning via pre/post comparison

Capture a baseline using `record_baseline_quiz_result` and compare it with a
post-session `record_quiz_result` to quantify knowledge gains.

### Capture problem-statement alignment and satisfaction

Collect subjective feedback on learning objectives by calling
`record_likert_ratings` with Likert-scale responses.

These additions yield objective scores (knowledge gain), standardized
usability metrics (SUS), and subjective ratings tied to the problem
statement—providing a robust quantitative basis for comparing this
optimizer against alternative tools.

