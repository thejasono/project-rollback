import { Pie } from "react-chartjs-2";
import "chart.js/auto";
import ChartCard from "./ChartCard.jsx";

export default function AllocationPie({ before = {}, after = {} }) {
  const labels = Array.from(new Set([...Object.keys(before), ...Object.keys(after)]));
  const colors = ["#007bff", "#dc3545", "#ffc107", "#28a745", "#17a2b8", "#6f42c1"];
  const backgroundColor = labels.map((_, i) => colors[i % colors.length]);
  const beforeData = labels.map((l) => before[l] ?? 0);
  const afterData = labels.map((l) => after[l] ?? 0);
  const options = {
    maintainAspectRatio: false,
    plugins: {
      legend: { position: "bottom" },
      tooltip: {
        callbacks: {
          label: (context) =>
            `${context.label}: ${(context.raw * 100).toFixed(2)}%`,
        },
      },
    },
  };

  return (
    <div className="allocation-wrapper">
      <ChartCard
        title="Asset Allocation"
        description="Portfolio weights before and after optimization."
        info="Compare allocation changes across assets."
      >
        <div className="pie-grid">
          <div className="pie-column">
            <h6 className="text-center">Before</h6>
            <div className="pie-chart">
              <Pie
                data={{ labels, datasets: [{ data: beforeData, backgroundColor }] }}
                options={options}
              />
            </div>
          </div>
          <div className="pie-column">
            <h6 className="text-center">After</h6>
            <div className="pie-chart">
              <Pie
                data={{ labels, datasets: [{ data: afterData, backgroundColor }] }}
                options={options}
              />
            </div>
          </div>
        </div>
      </ChartCard>
    </div>
  );
}
