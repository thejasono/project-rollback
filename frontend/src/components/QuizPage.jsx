import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { submitQuiz, fetchQuizQuestions } from "../services/api.js";
import { useUser } from "../utils/user.js";
import { useExplorationProgress } from "./ExplorationProgress.jsx";

export default function QuizPage() {
  const navigate = useNavigate();
  const { userId } = useUser();
  const { meetsThresholds } = useExplorationProgress();
  const [questions, setQuestions] = useState([]);
  const [answers, setAnswers] = useState([]);
  const [saved, setSaved] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!meetsThresholds) return;
    fetchQuizQuestions()
      .then((qs) => {
        setQuestions(qs);
        setAnswers(Array(qs.length).fill(null));
      })
      .catch(() => setError("Failed to load questions"));
  }, [meetsThresholds]);

  const handleChange = (qIdx, optionIdx) => {
    const next = [...answers];
    next[qIdx] = optionIdx;
    setAnswers(next);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    if (answers.some((a) => a === null)) {
      setError("Please answer all questions");
      return;
    }
    const payloadAnswers = questions.map((q, idx) => ({
      question_id: q.id,
      selected_option: q.options[answers[idx]],
    }));
    try {
      const res = await submitQuiz({ user_id: userId, answers: payloadAnswers });
      setSaved(true);
      if (res.data?.score !== undefined) {
        setTimeout(() => navigate("/"), 1500);
      }
    } catch (err) {
      setError("Quiz submission failed");
    }
  };

  if (!meetsThresholds) {
    return (
      <div className="container my-4">
        <h2>Quiz</h2>
        <p>Please explore more before taking the quiz.</p>
      </div>
    );
  }

  return (
    <div className="container my-4">
      <h2>Quiz</h2>
      {error && <p className="text-danger">{error}</p>}
      {saved ? (
        <p className="text-success">Results saved</p>
      ) : (
        <form onSubmit={handleSubmit}>
          {questions.map((q, qIdx) => (
            <div key={q.id} className="mb-3">
              <p>{q.question}</p>
              {q.options.map((opt, oIdx) => (
                <div className="form-check" key={oIdx}>
                  <input
                    className="form-check-input"
                    type="radio"
                    name={`q-${qIdx}`}
                    value={opt}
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
