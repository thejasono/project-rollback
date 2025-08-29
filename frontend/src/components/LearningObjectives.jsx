export default function LearningObjectives() {
  return (
    <div className="card mb-4">
      <div className="card-body">
        <h5 className="card-title">Problem Statement</h5>
        <p className="card-text">
          This portfolio tool is an educational sandbox. Upload the sample CSV,
          adjust parameters, and see how risk and return respond. The dashboard,
          forms, and chatbot support experimentation and do not provide financial
          advice or automated trading.
        </p>
        <p className="card-text">
          How do mean-variance, max Sharpe, and risk parity strategies change
          expected return, volatility, and Sharpe ratio versus an equal-weight
          portfolio?
        </p>
        <h5 className="card-title mt-3">Learning Objectives</h5>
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
      </div>
    </div>
  );
}
