import { useState } from "react";
import { normalize, optimize } from "../../api/engine.js";
import { Pie, Scatter } from "react-chartjs-2";
import "chart.js/auto";
import MethodSelect from "./MethodSelect.jsx";
import StrategyParamsForm from "./StrategyParamsForm.jsx";

export default function OptimizerPanel() {
  const [file, setFile] = useState(null);
  const [normalizedPath, setNormalizedPath] = useState(null);
  const [weights, setWeights] = useState(null);
  const [frontier, setFrontier] = useState(null);
  const [metrics, setMetrics] = useState(null);
  const [status, setStatus] = useState("");
  const [method, setMethod] = useState("mean_variance");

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
      setWeights(res.data.optimized_weights);         // backend key
      setFrontier(res.data.frontier || null);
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

      {weights && (
        <>
          <h5>Weights</h5>
          <table className="table table-sm">
            <thead>
              <tr>
                <th>Ticker</th>
                <th>Weight</th>
              </tr>
            </thead>
            <tbody>
              {Object.entries(weights).map(([ticker, weight]) => (
                <tr key={ticker}>
                  <td>{ticker}</td>
                  <td>{(weight * 100).toFixed(2)}%</td>
                </tr>
              ))}
            </tbody>
          </table>

          <Pie
            data={{
              labels: Object.keys(weights),
              datasets: [
                {
                  data: Object.values(weights),
                  backgroundColor: [
                    "#007bff",
                    "#dc3545",
                    "#ffc107",
                    "#28a745",
                    "#17a2b8",
                    "#6f42c1"
                  ]
                }
              ]
            }}
          />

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
        </>
      )}
    </div>
  );
}
