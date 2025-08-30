import { Link } from "react-router-dom";

export default function IntroBanner() {
  return (
    <div className="alert alert-info mb-4">
      <h5>Problem Statement</h5>
      <p>
        This portfolio tool is an educational sandbox. Upload the sample CSV,
        adjust parameters, and see how risk and return respond. The dashboard,
        forms, and chatbot support experimentation and do not provide financial
        advice or automated trading.
      </p>
      <p>
        How do mean-variance, max Sharpe, and risk parity strategies change
        expected return, volatility, and Sharpe ratio versus an equal-weight
        portfolio?
      </p>
      <h5>Learning Objectives</h5>
      <ul className="mb-0">
        <li>
          By session end, understand these strategies and describe how each
          alters the mock portfolio's risk/return.
        </li>
        <li>
          Complete the short survey to rate your understanding (1–5) and
          provide feedback.
        </li>
      </ul>
      <div className="mt-3">
        <Link to="/quiz" className="btn btn-success">
          Take the Quiz
        </Link>
      </div>
    </div>
  );
}