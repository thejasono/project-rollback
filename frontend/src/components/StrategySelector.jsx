import React from "react";

export default function StrategySelector({ value, onChange }) {
  const methods = [
    "mean_variance",
    "max_sharpe",
    "min_variance",
    "risk_parity",
    "black_litterman"
  ];

  return (
    <select
      className="form-select"
      value={value}
      onChange={(e) => onChange && onChange(e.target.value)}
    >
      {methods.map((m) => (
        <option key={m} value={m}>
          {m}
        </option>
      ))}
    </select>
  );
}
