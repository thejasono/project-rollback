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
        <p className="card-text">
          How do different portfolio optimization strategies adjust risk and
          return?
        </p>
        <h5 className="card-title mt-3">Learning Objectives</h5>
        <ul className="mb-0">
          <li>
            Gain a better understanding of classical optimization algorithms by
            experimenting with mock data.
          </li>
          <li>Describe how each strategy influences portfolio risk and return.</li>
          <li>
            After a session, complete a short survey to answer questions and give
            feedback so learning can be measured.
          </li>
        </ul>
      </div>
    </div>
  );
}
