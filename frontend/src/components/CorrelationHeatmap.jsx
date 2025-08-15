import Plot from "react-plotly.js";
import ChartCard from "./ChartCard.jsx";

export default function CorrelationHeatmap({ tickers = [], matrix = [] }) {
  if (!tickers.length || !matrix.length) return null;
  const data = [
    {
      z: matrix,
      x: tickers,
      y: tickers,
      type: "heatmap",
      colorscale: "RdBu",
      zmin: -1,
      zmax: 1,
    },
  ];
  const layout = {
    margin: { t: 30, l: 30, r: 10, b: 30 },
    xaxis: { automargin: true },
    yaxis: { automargin: true },
    height: 400,
  };
  return (
    <ChartCard
      title="Correlation Heatmap"
      description="Relationship between asset returns."
      info="Red/blue colors indicate positive or negative correlations."
    >
      <Plot data={data} layout={layout} />
    </ChartCard>
  );
}
