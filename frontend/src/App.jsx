import { useState, useCallback } from "react";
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
import { runOptimization, getGraphData } from "./services/api.js";

export default function App() {
  const [selectedStrategy, setSelectedStrategy] = useState("mean_variance");
  const [beforeMetrics, setBeforeMetrics] = useState(null);
  const [afterMetrics, setAfterMetrics] = useState(null);
  const [beforeWeights, setBeforeWeights] = useState(null);
  const [afterWeights, setAfterWeights] = useState(null);
  const [riskContribBefore, setRiskContribBefore] = useState(null);
  const [riskContribAfter, setRiskContribAfter] = useState(null);
  const [frontier, setFrontier] = useState(null);
  const [cumulative, setCumulative] = useState(null);
  const [correlation, setCorrelation] = useState(null);

  const refetch = useCallback(async () => {
    try {
      const res = await getGraphData();
      const data = res.data || {};
      setBeforeMetrics(data.before_metrics || data.metrics_before || null);
      setAfterMetrics(data.after_metrics || data.metrics_after || null);
      setBeforeWeights(data.before_weights || data.weights_before || null);
      setAfterWeights(data.after_weights || data.weights_after || null);
      setRiskContribBefore(
        data.risk_contrib_before || data.before_risk_contrib || null
      );
      setRiskContribAfter(
        data.risk_contrib_after || data.after_risk_contrib || null
      );
      setFrontier(data.frontier || null);
      setCumulative(data.cumulative || null);
      setCorrelation(data.correlation || null);
    } catch (err) {
      console.error("Failed to fetch graph data", err);
    }
  }, []);

  const handleRun = async ({ strategy, params }) => {
    try {
      await runOptimization({ strategy, params });
      await refetch();
    } catch (err) {
      console.error("Optimization failed", err);
    }
  };

  return (
    <div className="container my-4">
      <CSVUpload onUploaded={refetch} />
      <div className="mb-3" style={{ maxWidth: "300px" }}>
        <StrategySelector value={selectedStrategy} onChange={setSelectedStrategy} />
      </div>
      <StrategyForm strategy={selectedStrategy} onRun={handleRun} />
      {beforeMetrics && afterMetrics && (
        <KPIGrid before={beforeMetrics} after={afterMetrics} />
      )}
      <div className="row my-4">
        <div className="col-md-6 mb-4 mb-md-0">
          {frontier && beforeMetrics && afterMetrics && (
            <EfficientFrontierChart
              frontier={frontier}
              before={beforeMetrics}
              after={afterMetrics}
            />
          )}
        </div>
        <div className="col-md-6">
          {beforeWeights && afterWeights && (
            <AllocationPie before={beforeWeights} after={afterWeights} />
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
          {riskContribBefore && riskContribAfter && (
            <RiskContributionBar
              before={riskContribBefore}
              after={riskContribAfter}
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
