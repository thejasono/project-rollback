import { useState } from "react";
import CSVUpload from "./components/CsvUpload.jsx";
import StrategySelector from "./components/StrategySelector.jsx";
import StrategyForm from "./components/StrategyForm.jsx";
import AllocationPie from "./components/AllocationPie.jsx";
import CumulativeReturns from "./components/CumulativeReturns.jsx";
import RiskContributionBar from "./components/RiskContributionBar.jsx";
import CorrelationHeatmap from "./components/CorrelationHeatmap.jsx";
import LearningAssistantPanel from "./components/LearningAssistantPanel.jsx";
import OptimizationSummary from "./components/OptimizationSummary.jsx";
import KPIGrid from "./components/KPIGrid.jsx";
import { runOptimization } from "./services/api.js";

function normalizePercent(value) {
  const num = Number(value);
  if (Number.isNaN(num)) return null;
  return Math.abs(num) > 1 ? num / 100 : num;
}

function normalizeObject(obj) {
  if (!obj) return null;
  return Object.fromEntries(
    Object.entries(obj).map(([k, v]) => [k, normalizePercent(v)])
  );
}

export default function App() {
  const [selectedStrategy, setSelectedStrategy] = useState("mean_variance");
  const [normalizedPath, setNormalizedPath] = useState(null);
  const [beforeMetrics, setBeforeMetrics] = useState(null);
  const [afterMetrics, setAfterMetrics] = useState(null);
  const [beforeWeights, setBeforeWeights] = useState(null);
  const [afterWeights, setAfterWeights] = useState(null);
  const [riskContribBefore, setRiskContribBefore] = useState(null);
  const [riskContribAfter, setRiskContribAfter] = useState(null);
  const [cumulative, setCumulative] = useState(null);
  const [correlation, setCorrelation] = useState(null);

  const STRATEGY_DESCRIPTIONS = {
    mean_variance:
      "Mean‑Variance Optimization adjusts weights to balance expected return against overall volatility. After running it, the KPIGrid shows before/after risk and return, the allocation pie highlights weight shifts, and the risk bars reveal how each asset's contribution changes.",
    max_sharpe:
      "Max Sharpe searches for the portfolio with the highest excess return per unit of risk. You'll see the Sharpe ratio and risk/return metrics update in the KPIGrid alongside new weight allocations and risk contribution bars.",
    min_variance:
      "Minimum Variance concentrates on reducing total portfolio swings. The app displays lower risk in the KPIGrid and illustrates allocation and risk contribution adjustments that achieve this steadier profile.",
    risk_parity:
      "Risk Parity aims for equal risk contributions across assets. After optimization, the risk contribution bars level out and the allocation chart shows the weight adjustments and any shifts in overall risk or return.",
  };

  const DEFAULT_DESCRIPTION =
    "Configure your strategy parameters and run the optimization to see results.";

  function getStrategyDescription(strategy) {
    try {
      return STRATEGY_DESCRIPTIONS[strategy] || DEFAULT_DESCRIPTION;
    } catch (e) {
      return DEFAULT_DESCRIPTION;
    }
  }

  const handleRun = async ({ strategy, params }) => {
    if (!normalizedPath) {
      console.error("No portfolio uploaded");
      return;
    }
    try {
      const methodMap = { mean_variance: "mvo", min_variance: "mvp" };
      const backendMethod = methodMap[strategy] || strategy;
      const res = await runOptimization({
        normalized_csv_path: normalizedPath,
        method: backendMethod,
        ...params,
      });
      const data = res.data || {};
      console.log("optimize response", data);
      setBeforeMetrics({
        return: normalizePercent(data.current_return),
        risk: normalizePercent(data.current_risk),
      });
      setAfterMetrics({
        return: normalizePercent(data.return),
        risk: normalizePercent(data.risk),
        sharpe: data.sharpe,
        max_drawdown: normalizePercent(data.max_drawdown),
        assets_held: data.optimized_weights
          ? Object.keys(data.optimized_weights).length
          : undefined,
      });
      setBeforeWeights(normalizeObject(data.current_weights));
      setAfterWeights(normalizeObject(data.optimized_weights));
      setRiskContribBefore(normalizeObject(data.risk_contrib_before));
      setRiskContribAfter(normalizeObject(data.risk_contrib_after));
      setCumulative(data.cumulative || null);
      setCorrelation(data.correlation || null);
    } catch (err) {
      console.error("Optimization failed", err);
    }
  };

  return (
    <div className="container my-4">
      <CSVUpload onUploaded={setNormalizedPath} />
      <div className="mb-3" style={{ maxWidth: "300px" }}>
        <StrategySelector value={selectedStrategy} onChange={setSelectedStrategy} />
      </div>
      <div className="row mb-3">
        <div className="col-md-6">
          <StrategyForm strategy={selectedStrategy} onRun={handleRun} />
        </div>
        <div className="col-md-6 d-flex align-items-center">
          <p className="mb-0">{getStrategyDescription(selectedStrategy)}</p>
        </div>
      </div>
      {(beforeMetrics || afterMetrics) && (
        <KPIGrid before={beforeMetrics || {}} after={afterMetrics || {}} />
      )}
      <OptimizationSummary before={beforeMetrics || {}} after={afterMetrics || {}} />
      {(beforeWeights || afterWeights) && (
        <div className="my-4 d-flex justify-content-center">
          <AllocationPie before={beforeWeights || {}} after={afterWeights || {}} />
        </div>
      )}
      <div className="row my-4">
        <div className="col-md-6 mb-4 mb-md-0">
          {cumulative && (
            <CumulativeReturns
              before={cumulative.before || []}
              after={cumulative.after || []}
            />
          )}
        </div>
        <div className="col-md-6">
          {(riskContribBefore || riskContribAfter) && (
            <RiskContributionBar
              before={riskContribBefore || {}}
              after={riskContribAfter || {}}
            />
          )}
        </div>
      </div>
      {correlation && (
        <div className="my-4">
          <CorrelationHeatmap
            tickers={correlation.tickers}
            matrix={correlation.matrix}
          />
        </div>
      )}
      <LearningAssistantPanel />
    </div>
  );
}
