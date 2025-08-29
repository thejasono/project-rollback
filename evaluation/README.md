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
