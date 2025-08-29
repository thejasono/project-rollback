export default function LearningObjectives() {
  return (
    <div className="card mb-4">
      <div className="card-body">
        <h5 className="card-title">Problem Statement</h5>
        <p className="card-text">
          This portfolio tool is an educational sandbox. Upload sample data,
          adjust parameters, and see how risk and return respond. The dashboard,
          forms, and chatbot support experimentation and do not provide financial
          advice or automated trading. How do mean-variance, max Sharpe, and risk
          parity strategies change expected return, volatility, and Sharpe ratio
          compared with an equal-weight portfolio?
        </p>
        <h5 className="card-title mt-3">Learning Objectives</h5>
        <p>
          By the end of this session you will be able to name these strategies
          and describe how each shifts your portfolio's expected return,
          volatility, and Sharpe ratio.
        </p>
        <ul className="mb-0">
          <li>
            Run at least two of the strategies—mean-variance, max Sharpe, or risk
            parity—on the sample dataset.
          </li>
          <li>
            Record each strategy's expected return, volatility, and Sharpe ratio
            relative to an equal-weight baseline.
          </li>
          <li>
            Summarize in one sentence how the strategy changed your portfolio's
            risk and return.
          </li>
          <li>
            Complete a three-question survey{' '}
            <a
              href="/evaluation/README.md"
              target="_blank"
              rel="noopener noreferrer"
            >
              (results stored in the evaluation module)
            </a>
            rating your understanding on a 1–5 scale.
          </li>
        </ul>
      </div>
    </div>
  );
}
