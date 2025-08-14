import { useState } from "react";
import { normalize, optimize } from "../../api/engine.js";
import { Pie } from "react-chartjs-2";
import "chart.js/auto";
import MethodSelect from "./MethodSelect.jsx";

export default function OptimizerPanel() {
  const [file, setFile] = useState(null);
  const [normalizedPath, setNormalizedPath] = useState(null);
  const [weights, setWeights] = useState(null);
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

  async function handleOptimize() {
    if (!normalizedPath) return;
    setStatus("Optimizing…");
    try {
      const res = await optimize(normalizedPath, method);
      setWeights(res.data.optimized_weights);         // backend key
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

      <button
        className="btn btn-success"
        onClick={handleOptimize}
        disabled={!normalizedPath}
      >
        Run Optimization
      </button>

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
        </>
      )}
    </div>
  );
}
