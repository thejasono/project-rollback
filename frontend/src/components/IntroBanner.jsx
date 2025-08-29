export default function IntroBanner() {
  return (
    <div className="alert alert-info mb-4">
      <h5>Problem Statement</h5>
      <p className="mb-3">
        How do different portfolio optimization strategies adjust risk and return?
      </p>
      <h5>Learning Objectives</h5>
      <ul className="mb-0">
        <li>
          Identify mean-variance, max Sharpe, minimum variance, and risk parity
          strategies.
        </li>
        <li>
          Describe how each strategy influences your portfolio's risk and
          return.
        </li>
      </ul>
    </div>
  );
}
