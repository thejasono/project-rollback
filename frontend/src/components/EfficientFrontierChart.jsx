import { Scatter } from "react-chartjs-2";
import "chart.js/auto";
import ChartCard from "./ChartCard.jsx";

export default function EfficientFrontierChart({ frontier = [], before = {}, after = {} }) {
  if (!frontier.length) return null;
  const datasets = [
    {
      label: "Frontier",
      data: frontier.map((p) => ({ x: p.risk, y: p.return })),
      showLine: false,
      backgroundColor: "#007bff",
    },
  ];
  if (before.risk !== undefined && before.return !== undefined) {
    datasets.push({
      label: "Before",
      data: [{ x: before.risk, y: before.return }],
      pointStyle: "triangle",
      pointBackgroundColor: "#dc3545",
      pointRadius: 8,
    });
  }
  if (after.risk !== undefined && after.return !== undefined) {
    datasets.push({
      label: "After",
      data: [{ x: after.risk, y: after.return }],
      pointStyle: "star",
      pointBackgroundColor: "#28a745",
      pointRadius: 8,
    });
  }
  const options = {
    scales: {
      x: { title: { display: true, text: "Risk" } },
      y: { title: { display: true, text: "Return" } },
    },
  };
  return (
    <ChartCard
      title="Efficient Frontier"
      description="Risk-return trade-off for optimal portfolios."
      info="Points on the curve show expected return for a given risk."
    >
      <Scatter data={{ datasets }} options={options} />
    </ChartCard>
  );
}
