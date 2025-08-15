import { useState } from "react";
import CSVUpload from "./components/CsvUpload.jsx";
import StrategySelector from "./components/StrategySelector.jsx";
import StrategyForm from "./components/StrategyForm.jsx";
import KPIGrid from "./components/KPIGrid.jsx";
import EfficientFrontierChart from "./components/EfficientFrontierChart.jsx";
import AllocationPie from "./components/AllocationPie.jsx";
import CumulativeReturns from "./components/CumulativeReturns.jsx";
import RiskContributionBar from "./components/RiskContributionBar.jsx";
import CorrelationHeatmap from "./components/CorrelationHeatmap.jsx";
import ChatbotPanel from "./components/ChatbotPanel.jsx";
import OptimizationSummary from "./components/OptimizationSummary.jsx";
import { runOptimization } from "./services/api.js";

export default function App() {
  const [selectedStrategy, setSelectedStrategy] = useState("mean_variance");
  const [normalizedPath, setNormalizedPath] = useState(null);
  const [beforeMetrics, setBeforeMetrics] = useState(null);
  const [afterMetrics, setAfterMetrics] = useState(null);
  const [beforeWeights, setBeforeWeights] = useState(null);
  const [afterWeights, setAfterWeights] = useState(null);
  const [riskContribBefore, setRiskContribBefore] = useState(null);
  const [riskContribAfter, setRiskContribAfter] = useState(null);
  const [frontier, setFrontier] = useState(null);
  const [cumulative, setCumulative] = useState(null);
  const [correlation, setCorrelation] = useState(null);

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
      setBeforeMetrics({ return: data.current_return, risk: data.current_risk });
      setAfterMetrics({
        return: data.return,
        risk: data.risk,
        sharpe: data.sharpe,
        sortino: data.sortino,
        max_drawdown: data.max_drawdown,
        assets_held: data.optimized_weights
          ? Object.keys(data.optimized_weights).length
          : undefined,
      });
      setBeforeWeights(data.current_weights || null);
      setAfterWeights(data.optimized_weights || null);
      setRiskContribBefore(data.risk_contrib_before || null);
      setRiskContribAfter(data.risk_contrib_after || null);
      setFrontier(data.frontier || null);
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
      <StrategyForm strategy={selectedStrategy} onRun={handleRun} />
      {(beforeMetrics || afterMetrics) && (
        <>
          <KPIGrid before={beforeMetrics || {}} after={afterMetrics || {}} />
          <OptimizationSummary before={beforeMetrics || {}} after={afterMetrics || {}} />
        </>
      )}
      <div className="row my-4">
        <div className="col-md-6 mb-4 mb-md-0">
          {frontier && (beforeMetrics || afterMetrics) && (
            <EfficientFrontierChart
              frontier={frontier}
              before={beforeMetrics || {}}
              after={afterMetrics || {}}
            />
          )}
        </div>
        <div className="col-md-6">
          {(beforeWeights || afterWeights) && (
            <AllocationPie before={beforeWeights || {}} after={afterWeights || {}} />
          )}
        </div>
      </div>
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
      <ChatbotPanel />
    </div>
  );
}
