import { Bar } from "react-chartjs-2";
import "chart.js/auto";

export default function RiskContributionComparison({ before = {}, after = {} }) {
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
    plugins: { legend: { position: "bottom" } },
    scales: {
      x: { title: { display: true, text: "Asset" } },
      y: { beginAtZero: true, title: { display: true, text: "Contribution" } },
    },
  };

  return <Bar data={{ labels, datasets }} options={options} />;
}
