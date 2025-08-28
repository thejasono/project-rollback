import { Line } from "react-chartjs-2";
import "chart.js/auto";
import { useMemo } from "react";
import ChartCard from "./ChartCard.jsx";
import { toDrawdown } from "../utils/metrics.js";

export default function DrawdownChart({ beforeAfter = { before: [], after: [] } }) {
  const beforeDD = useMemo(() => toDrawdown(beforeAfter.before || []), [beforeAfter.before]);
  const afterDD = useMemo(() => toDrawdown(beforeAfter.after || []), [beforeAfter.after]);

  const beforeMap = new Map(beforeDD.map((p) => [p.date, p.value]));
  const afterMap = new Map(afterDD.map((p) => [p.date, p.value]));
  const labels = Array.from(new Set([...beforeMap.keys(), ...afterMap.keys()]))
    .sort((a, b) => new Date(a) - new Date(b));

  const beforeData = labels.map((d) => beforeMap.get(d) ?? null);
  const afterData = labels.map((d) => afterMap.get(d) ?? null);

  const datasets = [
    {
      label: "Before",
      data: beforeData,
      borderColor: "#dc3545",
      backgroundColor: "rgba(220,53,69,0.1)",
      tension: 0.1,
      spanGaps: true,
    },
    {
      label: "After",
      data: afterData,
      borderColor: "#28a745",
      backgroundColor: "rgba(40,167,69,0.1)",
      borderDash: [5, 5],
      tension: 0.1,
      spanGaps: true,
    },
  ];

  const options = {
    interaction: { mode: "index", intersect: false },
    scales: {
      x: { title: { display: true, text: "Date" } },
      y: {
        title: { display: true, text: "Drawdown" },
        ticks: { callback: (val) => `${(val * 100).toFixed(1)}%` },
      },
    },
    plugins: {
      legend: { position: "bottom" },
      tooltip: {
        callbacks: {
          label: (context) => {
            const val = context.parsed.y * 100;
            return `${context.dataset.label}: ${val.toFixed(1)}%`;
          },
        },
      },
    },
  };

  return (
    <ChartCard
      title="Drawdown (Peak‑to‑Trough)"
      description="Cumulative drawdowns from running peaks."
    >
      <Line data={{ labels, datasets }} options={options} />
    </ChartCard>
  );
}
