import { useMemo } from "react";
import { Line } from "react-chartjs-2";
import "chart.js/auto";
import ChartCard from "./ChartCard.jsx";
import { toReturns, toRolling } from "../utils/metrics.js";

export default function RollingMetricsChart({
  beforeAfter = { before: [], after: [] },
  window = 63,
  method = "simple",
  onWindowChange,
}) {
  const beforeReturns = useMemo(
    () => toReturns(beforeAfter.before || [], method),
    [beforeAfter.before, method]
  );
  const afterReturns = useMemo(
    () => toReturns(beforeAfter.after || [], method),
    [beforeAfter.after, method]
  );

  const beforeRolling = useMemo(
    () => toRolling(beforeReturns, window),
    [beforeReturns, window]
  );
  const afterRolling = useMemo(
    () => toRolling(afterReturns, window),
    [afterReturns, window]
  );

  const beforeMap = new Map(beforeRolling.map((p) => [p.date, p]));
  const afterMap = new Map(afterRolling.map((p) => [p.date, p]));
  const labels = Array.from(new Set([...beforeMap.keys(), ...afterMap.keys()]))
    .sort((a, b) => new Date(a) - new Date(b));

  if (labels.length === 0) {
    const header = (
      <select
        className="form-select form-select-sm w-auto"
        value={window}
        onChange={(e) => onWindowChange?.(Number(e.target.value))}
      >
        {[21, 63, 126].map((w) => (
          <option key={w} value={w}>
            {w}d
          </option>
        ))}
      </select>
    );
    return (
      <ChartCard
        title="Rolling Return & Volatility (Annualised)"
        header={header}
        description="Not enough data for selected window."
      />
    );
  }

  const beforeRetData = labels.map((d) => beforeMap.get(d)?.returnAnn ?? null);
  const afterRetData = labels.map((d) => afterMap.get(d)?.returnAnn ?? null);
  const beforeVolData = labels.map((d) => beforeMap.get(d)?.volAnn ?? null);
  const afterVolData = labels.map((d) => afterMap.get(d)?.volAnn ?? null);

  const datasets = [
    {
      label: "Return (Before)",
      data: beforeRetData,
      borderColor: "#0d6efd",
      tension: 0.1,
      spanGaps: true,
      yAxisID: "y1",
    },
    {
      label: "Return (After)",
      data: afterRetData,
      borderColor: "#0d6efd",
      borderDash: [5, 5],
      tension: 0.1,
      spanGaps: true,
      yAxisID: "y1",
    },
    {
      label: "Volatility (Before)",
      data: beforeVolData,
      borderColor: "#6c757d",
      tension: 0.1,
      spanGaps: true,
      yAxisID: "y2",
    },
    {
      label: "Volatility (After)",
      data: afterVolData,
      borderColor: "#6c757d",
      borderDash: [5, 5],
      tension: 0.1,
      spanGaps: true,
      yAxisID: "y2",
    },
  ];

  const options = {
    interaction: { mode: "index", intersect: false },
    scales: {
      x: { title: { display: true, text: "Date" } },
      y1: {
        type: "linear",
        position: "left",
        title: { display: true, text: "Return (ann.)" },
        ticks: { callback: (val) => `${(val * 100).toFixed(1)}%` },
      },
      y2: {
        type: "linear",
        position: "right",
        title: { display: true, text: "Volatility (ann.)" },
        grid: { drawOnChartArea: false },
        ticks: { callback: (val) => `${(val * 100).toFixed(1)}%` },
      },
    },
    plugins: { legend: { position: "bottom" } },
  };

  const header = (
    <select
      className="form-select form-select-sm w-auto"
      value={window}
      onChange={(e) => onWindowChange?.(Number(e.target.value))}
    >
      {[21, 63, 126].map((w) => (
        <option key={w} value={w}>
          {w}d
        </option>
      ))}
    </select>
  );

  return (
    <ChartCard
      title="Rolling Return & Volatility (Annualised)"
      header={header}
    >
      <Line data={{ labels, datasets }} options={options} />
    </ChartCard>
  );
}
