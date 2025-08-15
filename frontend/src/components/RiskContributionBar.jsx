import { Bar } from "react-chartjs-2";
import "chart.js/auto";
import ChartCard from "./ChartCard.jsx";

export default function RiskContributionBar({ before = {}, after = {} }) {
  const labels = Array.from(new Set([...Object.keys(before), ...Object.keys(after)]));
  const beforeData = labels.map((l) => before[l] ?? 0);
  const afterData = labels.map((l) => after[l] ?? 0);

  const datasets = [
    {
      label: "Before",
      data: beforeData,
      backgroundColor: "#dc3545",
    },
    {
      label: "After",
      data: afterData,
      backgroundColor: "#28a745",
    },
  ];

  const options = {
    plugins: {
      legend: { position: "bottom" },
      tooltip: {
        callbacks: {
          label: (context) =>
            `${context.dataset.label}: ${(context.parsed.y * 100).toFixed(2)}%`,
        },
      },
    },
    scales: {
      x: { title: { display: true, text: "Asset" } },
      y: {
        beginAtZero: true,
        title: { display: true, text: "Contribution (%)" },
        ticks: {
          callback: (val) => `${val * 100}%`,
        },
      },
    },
  };

  return (
    <ChartCard
      title="Risk Contribution"
      description="Each asset's contribution to total risk."
      info="Bars compare risk share before and after optimization."
    >
      <Bar data={{ labels, datasets }} options={options} />
    </ChartCard>
  );
}
