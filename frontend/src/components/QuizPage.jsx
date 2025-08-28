import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { submitQuiz } from "../services/api.js";

const QUESTIONS = [
  {
    question: "Which metric measures portfolio volatility?",
    options: ["Sharpe ratio", "Standard deviation", "Alpha"],
    correct: 1,
  },
  {
    question: "What does a higher Sharpe ratio indicate?",
    options: ["Better risk-adjusted return", "More diversification", "Lower returns"],
    correct: 0,
  },
];

export default function QuizPage() {
  const navigate = useNavigate();
  const [answers, setAnswers] = useState(Array(QUESTIONS.length).fill(null));
  const [saved, setSaved] = useState(false);

  const handleChange = (qIdx, optionIdx) => {
    const next = [...answers];
    next[qIdx] = optionIdx;
    setAnswers(next);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const score = answers.reduce(
      (acc, ans, idx) => acc + (ans === QUESTIONS[idx].correct ? 1 : 0),
      0
    );
    try {
      await submitQuiz({ user_id: "demo-user", answers, score });
      setSaved(true);
      setTimeout(() => navigate("/"), 1500);
    } catch (err) {
      console.error("quiz submit failed", err);
    }
  };

  return (
    <div className="container my-4">
      <h2>Quiz</h2>
      {saved ? (
        <p className="text-success">Results saved</p>
      ) : (
        <form onSubmit={handleSubmit}>
          {QUESTIONS.map((q, qIdx) => (
            <div key={qIdx} className="mb-3">
              <p>{q.question}</p>
              {q.options.map((opt, oIdx) => (
                <div className="form-check" key={oIdx}>
                  <input
                    className="form-check-input"
                    type="radio"
                    name={`q-${qIdx}`}
                    value={oIdx}
                    checked={answers[qIdx] === oIdx}
                    onChange={() => handleChange(qIdx, oIdx)}
                  />
                  <label className="form-check-label">{opt}</label>
                </div>
              ))}
            </div>
          ))}
          <button type="submit" className="btn btn-primary">
            Submit
          </button>
        </form>
      )}
    </div>
  );
}
