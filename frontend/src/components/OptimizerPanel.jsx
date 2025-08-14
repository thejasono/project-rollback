import { useState } from "react";
import { normalize, optimize } from "../../api/engine.js";
import { Scatter } from "react-chartjs-2";
import "chart.js/auto";
import MethodSelect from "./MethodSelect.jsx";
import StrategyParamsForm from "./StrategyParamsForm.jsx";
import AllocationComparison from "./AllocationComparison.jsx";
import TimeSeriesComparison from "./TimeSeriesComparison.jsx";
import RiskContributionComparison from "./RiskContributionComparison.jsx";
import CorrelationHeatmap from "./CorrelationHeatmap.jsx";

export default function OptimizerPanel() {
  const [file, setFile] = useState(null);
  const [normalizedPath, setNormalizedPath] = useState(null);
  const [beforeWeights, setBeforeWeights] = useState(null);
  const [afterWeights, setAfterWeights] = useState(null);
  const [frontier, setFrontier] = useState(null);
  const [metrics, setMetrics] = useState(null);
  const [status, setStatus] = useState("");
  const [method, setMethod] = useState("mean_variance");
  const [timeSeries, setTimeSeries] = useState(null);
  const [beforeRc, setBeforeRc] = useState(null);
  const [afterRc, setAfterRc] = useState(null);
  const [correlation, setCorrelation] = useState(null);

  async function handleNormalize() {
    if (!file) return;
    setStatus("Normalizing…");
    try {
      const res = await normalize(file);
      setNormalizedPath(res.data.output_path);        // backend key
      setStatus("Normalization complete.");
    } catch {
      setStatus("Normalization failed.");
    }
  }

  async function handleRun({ strategy, params }) {
    if (!normalizedPath) return;
    setStatus("Optimizing…");
    try {
      const res = await optimize(normalizedPath, strategy, params);
      setBeforeWeights(res.data.current_weights);
      setAfterWeights(res.data.optimized_weights);
      setFrontier(res.data.frontier || null);
      setTimeSeries(res.data.timeseries || null);
      setBeforeRc(res.data.current_risk_contributions || null);
      setAfterRc(res.data.risk_contributions || null);
      setCorrelation(res.data.correlation || null);
      setMetrics({
        current: {
          return: res.data.current_return,
          risk: res.data.current_risk,
        },
        optimized: {
          return: res.data.return,
          risk: res.data.risk,
        },
      });
      setStatus("Optimization complete.");
    } catch {
      setStatus("Optimization failed.");
    }
  }

  return (
    <div className="my-4">
      <h2>Portfolio Optimizer</h2>

      <div className="mb-3">
        <input
          type="file"
          className="form-control"
          onChange={(e) => setFile(e.target.files[0] ?? null)}
        />
      </div>

      <div className="mb-3" style={{ maxWidth: "300px" }}>
        <label className="form-label">Method</label>
        <MethodSelect value={method} onChange={setMethod} />
      </div>

      <button className="btn btn-primary me-2" onClick={handleNormalize}>
        Upload &amp; Normalize
      </button>

      <StrategyParamsForm strategy={method} onRun={handleRun} />

      <p className="mt-2">{status}</p>

      {beforeWeights && afterWeights && (
        <>
          <h5>Weights</h5>
          <table className="table table-sm">
            <thead>
              <tr>
                <th>Ticker</th>
                <th>Before</th>
                <th>After</th>
              </tr>
            </thead>
            <tbody>
              {Array.from(new Set([...Object.keys(beforeWeights), ...Object.keys(afterWeights)])).map(
                (ticker) => (
                  <tr key={ticker}>
                    <td>{ticker}</td>
                    <td>{((beforeWeights[ticker] ?? 0) * 100).toFixed(2)}%</td>
                    <td>{((afterWeights[ticker] ?? 0) * 100).toFixed(2)}%</td>
                  </tr>
                )
              )}
            </tbody>
          </table>

          <AllocationComparison before={beforeWeights} after={afterWeights} />

          {beforeRc && afterRc && (
            <>
              <h5 className="mt-4">Risk Contributions</h5>
              <RiskContributionComparison before={beforeRc} after={afterRc} />
            </>
          )}

          {correlation && (
            <>
              <h5 className="mt-4">Correlation Matrix</h5>
              <CorrelationHeatmap
                tickers={correlation.tickers}
                matrix={correlation.matrix}
              />
            </>
          )}

          {frontier && metrics && (
            <>
              <h5 className="mt-4">Efficient Frontier</h5>
              <Scatter
                data={{
                  datasets: [
                    {
                      label: "Frontier",
                      data: frontier.map((p) => ({ x: p.risk, y: p.return })),
                      showLine: false,
                      backgroundColor: "#007bff",
                    },
                    {
                      label: "Before",
                      data: [
                        { x: metrics.current.risk, y: metrics.current.return },
                      ],
                      pointStyle: "triangle",
                      pointBackgroundColor: "#dc3545",
                      pointRadius: 8,
                    },
                    {
                      label: "After",
                      data: [
                        { x: metrics.optimized.risk, y: metrics.optimized.return },
                      ],
                      pointStyle: "star",
                      pointBackgroundColor: "#28a745",
                      pointRadius: 8,
                    },
                  ],
                }}
                options={{
                  scales: {
                    x: { title: { display: true, text: "Risk" } },
                    y: { title: { display: true, text: "Return" } },
                  },
                }}
              />
            </>
          )}

          {timeSeries && (
            <>
              <h5 className="mt-4">Performance Over Time</h5>
              <TimeSeriesComparison
                before={timeSeries.before}
                after={timeSeries.after}
              />
            </>
          )}
        </>
      )}
    </div>
  );
}
