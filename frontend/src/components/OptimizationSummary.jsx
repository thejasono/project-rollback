export default function OptimizationSummary({ before = {}, after = {} }) {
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

  const sentences = rows
    .map((row) => {
      if (before[row.key] == null || after[row.key] == null) return null;
      const diff = after[row.key] - before[row.key];
      const direction = diff > 0 ? "increased" : diff < 0 ? "decreased" : "remained the same";
      const diffStr = diff !== 0 ? ` (${diff > 0 ? "+" : "-"}${format(Math.abs(diff), row)})` : "";
      return `${row.label} ${direction} from ${format(before[row.key], row)} to ${format(after[row.key], row)}${diffStr}.`;
    })
    .filter(Boolean);

  if (!sentences.length) return null;

  return (
    <div className="alert alert-info" role="alert">
      {sentences.map((s, i) => (
        <p key={i} className="mb-1">
          {s}
        </p>
      ))}
    </div>
  );
}
