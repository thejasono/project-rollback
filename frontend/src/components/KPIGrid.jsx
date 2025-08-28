import { useEffect, useRef } from "react";
import { Tooltip } from "bootstrap";

// Displays a grid of before/after metrics with aligned rows and deltas.
export default function KPIGrid({ data = { before: {}, after: {} } }) {
  const containerRef = useRef(null);
  const rows = [
    {
      label: "Return",
      key: "returnAnn",
      percent: true,
      info: "Expected annualised mean return based on your lookback.",
    },
    {
      label: "Risk",
      key: "volAnn",
      percent: true,
      info: "Annualised standard deviation of returns.",
    },
    {
      label: "Sharpe",
      key: "sharpe",
      digits: 2,
      info: "Excess return per unit of risk (risk‑free assumed 0 unless set).",
    },
    {
      label: "Max drawdown",
      key: "maxDrawdown",
      percent: true,
      info: "Worst peak‑to‑trough decline over the period.",
    },
    { label: "Asset count", key: "assetCount", digits: 0 },
  ];

  useEffect(() => {
    if (containerRef.current) {
      const nodes = containerRef.current.querySelectorAll('[data-bs-toggle="tooltip"]');
      const tooltips = Array.from(nodes).map((el) => new Tooltip(el));
      return () => tooltips.forEach((t) => t.dispose());
    }
  }, []);

  function format(value, { percent = false, digits = 2 } = {}) {
    if (value === null || value === undefined || Number.isNaN(Number(value))) return "—";
    const num = Number(value);
    if (percent) return `${(num * 100).toFixed(1)}%`;
    return digits === 0 ? `${Math.round(num)}` : num.toFixed(digits);
  }

  function delta(beforeVal, afterVal, row) {
    if (beforeVal == null || afterVal == null) return "—";
    const diff = afterVal - beforeVal;
    const sign = diff > 0 ? "+" : "";
    return `${sign}${format(diff, row)}`;
  }

  const { before = {}, after = {} } = data;

  return (
    <div className="table-responsive" ref={containerRef}>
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
                <td>
                  <span
                    data-bs-toggle={row.info ? "tooltip" : undefined}
                    title={row.info}
                  >
                    {row.label}
                  </span>
                </td>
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
