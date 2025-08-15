import Plot from "react-plotly.js";
import ChartCard from "./ChartCard.jsx";

export default function CorrelationHeatmap({ tickers = [], matrix = [] }) {
  if (!tickers.length || !matrix.length) return null;
  const rootStyle = getComputedStyle(document.documentElement);
  const primary = rootStyle.getPropertyValue("--color-primary").trim() || "#1f77b4";
  const secondary = rootStyle.getPropertyValue("--color-secondary").trim() || "#f2c811";
  const data = [
    {
      z: matrix,
      x: tickers,
      y: tickers,
      type: "heatmap",
      colorscale: [
        [0, secondary],
        [0.5, "#ffffff"],
        [1, primary],
      ],
      zmin: -1,
      zmax: 1,
      zmid: 0,
      colorbar: { title: "Correlation" },
    },
  ];
  const layout = {
    margin: { t: 30, l: 30, r: 30, b: 30 },
    xaxis: { automargin: true, showgrid: true, gridcolor: "rgba(0,0,0,0.1)" },
    yaxis: { automargin: true, showgrid: true, gridcolor: "rgba(0,0,0,0.1)" },
    height: 400,
    paper_bgcolor: "rgba(0,0,0,0)",
    plot_bgcolor: "rgba(0,0,0,0)",
  };
  return (
    <ChartCard
      title="Correlation Heatmap"
      description="Relationship between asset returns."
      info="Yellow/blue colors indicate negative/positive correlations."
    >
      <div className="heatmap-wrapper">
        <Plot
          data={data}
          layout={layout}
          useResizeHandler={true}
          style={{ width: "100%", height: "100%" }}
        />
      </div>
    </ChartCard>
  );
}
