export default function KPIGrid({ before = {}, after = {} }) {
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

  function delta(beforeVal, afterVal, row) {
    if (beforeVal == null || afterVal == null) return "—";
    const diff = afterVal - beforeVal;
    const sign = diff > 0 ? "+" : "";
    return `${sign}${format(diff, row)}`;
  }

  return (
    <div className="table-responsive">
      <table className="table table-striped">
        <thead>
          <tr>
            <th>Metric</th>
            <th>Before</th>
            <th>After</th>
            <th>Δ</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((row) => {
            const diff =
              after[row.key] !== undefined && before[row.key] !== undefined
                ? after[row.key] - before[row.key]
                : null;
            return (
              <tr key={row.key}>
                <td>{row.label}</td>
                <td>{format(before[row.key], row)}</td>
                <td>{format(after[row.key], row)}</td>
                <td className={diff > 0 ? "text-success" : diff < 0 ? "text-danger" : ""}>
                  {delta(before[row.key], after[row.key], row)}
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}
