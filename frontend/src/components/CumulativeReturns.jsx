import { Line } from "react-chartjs-2";
import "chart.js/auto";
import ChartCard from "./ChartCard.jsx";

export default function CumulativeReturns({ before = [], after = [] }) {
  const beforeMap = new Map(before.map(p => [p.date, p.value]));
  const afterMap = new Map(after.map(p => [p.date, p.value]));
  const labels = Array.from(new Set([...beforeMap.keys(), ...afterMap.keys()]))
    .sort((a, b) => new Date(a) - new Date(b));
  const beforeData = labels.map(d => beforeMap.get(d));
  const afterData = labels.map(d => afterMap.get(d));

  const datasets = [
    {
      label: "Before",
      data: beforeData,
      borderColor: "#dc3545",
      backgroundColor: "rgba(220,53,69,0.1)",
      tension: 0.1,
      spanGaps: true
    },
    {
      label: "After",
      data: afterData,
      borderColor: "#28a745",
      backgroundColor: "rgba(40,167,69,0.1)",
      tension: 0.1,
      spanGaps: true
    }
  ];

  const options = {
    interaction: { mode: "index", intersect: false },
    scales: {
      x: { title: { display: true, text: "Date" } },
      y: { title: { display: true, text: "Value" } }
    },
    plugins: { legend: { position: "bottom" } }
  };

  return (
    <ChartCard
      title="Cumulative Returns"
      description="Growth of $1 before and after optimization."
      info="Tracks portfolio value over time."
    >
      <Line data={{ labels, datasets }} options={options} />
    </ChartCard>
  );
}

