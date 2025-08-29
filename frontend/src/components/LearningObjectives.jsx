export default function LearningObjectives() {
  return (
    <div className="card mb-4">
      <div className="card-body">
        <h5 className="card-title">Problem Statement</h5>
        <p>
          This portfolio tool is an educational sandbox. Upload sample data,
          adjust parameters, and see how risk and return respond. The dashboard,
          forms, and chatbot support experimentation and do not provide financial
          advice or automated trading.
        </p>
        <p className="card-text mb-3">
          How do mean-variance, max Sharpe, and risk parity strategies change
          expected return, volatility, and Sharpe ratio compared with an
          equal-weight portfolio?
        </p>
        <h5 className="card-title mt-3">Learning Objectives</h5>
        <p>
          By the end of this session, you'll understand what these classical
          strategies are and how they affect your portfolio's risk and return.
        </p>
        <ul className="mb-0">
          <li>Run at least two of the listed strategies on the sample dataset.</li>
          <li>
            Record each strategy's expected return and volatility and note the
            highest Sharpe ratio.
          </li>
          <li>
            Describe in one sentence how each strategy changes your portfolio's
            risk and return.
          </li>
          <li>
            Complete a three-question survey rating your understanding on a 1–5
            scale.
          </li>
        </ul>
      </div>
    </div>
  );
}
