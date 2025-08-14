export default function MetricsCardGrid({ before = {}, after = {} }) {
  const rows = [
    { label: "Return", key: "return", percent: true },
    { label: "Risk", key: "risk", percent: true },
    { label: "Sharpe", key: "sharpe" },
    { label: "Sortino", key: "sortino" },
    { label: "Max Drawdown", key: "max_drawdown", percent: true },
    { label: "Assets Held", key: "assets_held", digits: 0 }
  ];

  function format(value, { percent = false, digits = 2 } = {}) {
    if (value === null || value === undefined) return "—";
    const num = Number(value);
    if (Number.isNaN(num)) return "—";
    if (percent) return `${(num * 100).toFixed(2)}%`;
    return digits === 0 ? `${Math.round(num)}` : num.toFixed(digits);
  }

  const cards = [
    { title: "Before", data: before },
    { title: "After", data: after }
  ];

  return (
    <div className="row row-cols-1 row-cols-md-2 g-4">
      {cards.map(({ title, data }) => (
        <div className="col" key={title}>
          <div className="card h-100">
            <div className="card-body">
              <h5 className="card-title">{title}</h5>
              <ul className="list-unstyled mb-0">
                {rows.map((row) => (
                  <li
                    key={row.key}
                    className="d-flex justify-content-between"
                  >
                    <span>{row.label}</span>
                    <span>{format(data[row.key], row)}</span>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </div>
      ))}
    </div>
  );
}
