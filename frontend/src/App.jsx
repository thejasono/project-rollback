import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import UploadForm from "./components/UploadForm.jsx";
import StrategySelector from "./components/StrategySelector.jsx";
import StrategyForm from "./components/StrategyForm.jsx";
import AllocationPie from "./components/AllocationPie.jsx";
import CumulativeReturns from "./components/CumulativeReturns.jsx";
import RollingMetricsChart from "./components/RollingMetricsChart.jsx";
import RiskContributionBar from "./components/RiskContributionBar.jsx";
import CorrelationHeatmap from "./components/CorrelationHeatmap.jsx";
import DrawdownChart from "./components/DrawdownChart.jsx";
import LearningAssistantPanel from "./components/LearningAssistantPanel.jsx";
import OptimizationSummary from "./components/OptimizationSummary.jsx";
import KPIGrid from "./components/KPIGrid.jsx";
import IntroBanner from "./components/IntroBanner.jsx";
import LearningObjectives from "./components/LearningObjectives.jsx";
import PostSessionSurvey from "./components/PostSessionSurvey.jsx";
import { toDrawdown } from "./utils/metrics.js";
import { runOptimization } from "./services/api.js";
import { useExplorationProgress } from "./components/ExplorationProgress.jsx";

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
  const [metrics, setMetrics] = useState(null);
  const [beforeWeights, setBeforeWeights] = useState(null);
  const [afterWeights, setAfterWeights] = useState(null);
  const [riskContribBefore, setRiskContribBefore] = useState(null);
  const [riskContribAfter, setRiskContribAfter] = useState(null);
  const [cumulative, setCumulative] = useState(null);
  const [correlation, setCorrelation] = useState(null);
  const [showAdvanced, setShowAdvanced] = useState(false);
  const [rollingWindow, setRollingWindow] = useState(63);
  const navigate = useNavigate();
  const { recordRun, meetsThresholds } = useExplorationProgress();

  useEffect(() => {
    if (
      !showAdvanced &&
      (selectedStrategy === "sortino" || selectedStrategy === "black_litterman")
    ) {
      setSelectedStrategy("mean_variance");
    }
  }, [showAdvanced, selectedStrategy]);

  const STRATEGY_DESCRIPTIONS = {
    mean_variance: [
      "Explore how the mean‑variance approach balances potential gains with market ups and downs.",
      "Mean‑Variance Optimization adjusts weights to balance expected return against overall volatility. After running it, the summary table compares before/after risk and return, the cumulative returns chart tracks performance, the allocation pie highlights weight shifts, and the correlation tracker reveals relationships among assets. Historical data doesn't guarantee future results, and rebalancing to these weights can trigger trading fees and taxes, so match any changes to your own risk tolerance. For learning purposes only.",
    ],
    max_sharpe: [
      "See how the max Sharpe idea looks for the best reward for the risk taken.",
      "Max Sharpe searches for the portfolio with the highest excess return per unit of risk. The summary table updates the Sharpe ratio along with risk and return, the cumulative returns chart shows the new path, the allocation pie tilts toward higher risk‑adjusted assets, and the correlation tracker illustrates how assets interact. Historical performance may not persist, and rebalancing toward higher Sharpe targets can incur fees and taxes, so ensure the mix fits your personal risk tolerance. For learning purposes only.",
    ],
    min_variance: [
      "Learn how a minimum‑variance mix keeps swings small, even if returns are modest.",
      "Minimum Variance focuses on reducing total portfolio volatility. The summary table displays the drop in risk, the cumulative returns chart reflects a steadier ride, the allocation pie reallocates toward diversifiers, and the correlation tracker helps you see which assets offset one another. Calm past data doesn't promise future stability, and shifting weights may trigger trading costs and taxes, so check that the lower-risk mix still aligns with your tolerance. For learning purposes only.",
    ],
    risk_parity: [
      "Find out how risk parity spreads risk so no single asset dominates.",
      "Risk Parity aims for similar risk contributions from each asset. After optimization, the summary table reports overall risk and return, the cumulative returns chart traces the balanced portfolio, the allocation pie shows weight adjustments, and the correlation tracker highlights how assets share risk. Asset relationships can change over time and rebalancing to equalize risk may incur fees and taxes, so consider whether the balance suits your own risk comfort. For learning purposes only.",
    ],
  };

  const DEFAULT_DESCRIPTION =
    "Configure your strategy parameters and run the optimization to see results.";

  function getStrategyDescription(strategy) {
    try {
      const desc = STRATEGY_DESCRIPTIONS[strategy] || DEFAULT_DESCRIPTION;
      return Array.isArray(desc) ? desc.join(" ") : desc;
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
      const beforeWeights = normalizeObject(data.current_weights);
      const afterWeights = normalizeObject(data.optimized_weights);
      const cumulative = data.cumulative || null;
      const beforeDD = cumulative?.before ? toDrawdown(cumulative.before) : [];
      const afterDD = cumulative?.after ? toDrawdown(cumulative.after) : [];
      const beforeMetrics = {
        returnAnn: normalizePercent(data.current_return),
        volAnn: normalizePercent(data.current_risk),
        assetCount: beforeWeights ? Object.keys(beforeWeights).length : undefined,
        maxDrawdown: beforeDD.length
          ? Math.min(...beforeDD.map((p) => p.value))
          : undefined,
      };
      const afterMetrics = {
        returnAnn: normalizePercent(data.return),
        volAnn: normalizePercent(data.risk),
        sharpe: data.sharpe,
        assetCount: afterWeights ? Object.keys(afterWeights).length : undefined,
        maxDrawdown: afterDD.length
          ? Math.min(...afterDD.map((p) => p.value))
          : normalizePercent(data.max_drawdown),
      };
      setMetrics({ before: beforeMetrics, after: afterMetrics });
      setBeforeWeights(beforeWeights);
      setAfterWeights(afterWeights);
      setRiskContribBefore(normalizeObject(data.risk_contrib_before));
      setRiskContribAfter(normalizeObject(data.risk_contrib_after));
      setCumulative(cumulative);
      setCorrelation(data.correlation || null);
      recordRun(strategy);
    } catch (err) {
      console.error("Optimization failed", err);
    }
  };

  return (
    <div className="container my-4">
      <IntroBanner />
      <LearningObjectives />
      <PostSessionSurvey />
      <UploadForm onUploaded={setNormalizedPath} />
      <div className="mb-3" style={{ maxWidth: "300px" }}>
        <StrategySelector
          value={selectedStrategy}
          onChange={setSelectedStrategy}
          showAdvanced={showAdvanced}
        />
      </div>
      <div className="row mb-3">
        <div className="col-md-6">
          <StrategyForm
            strategy={selectedStrategy}
            onRun={handleRun}
            showAdvanced={showAdvanced}
            onToggleAdvanced={setShowAdvanced}
          />
        </div>
        <div className="col-md-6 d-flex align-items-center">
          <p className="mb-0">{getStrategyDescription(selectedStrategy)}</p>
        </div>
      </div>
      {metrics && <KPIGrid data={metrics} />}
      <OptimizationSummary before={metrics?.before || {}} after={metrics?.after || {}} />
      {(beforeWeights || afterWeights) && (
        <div className="my-4 d-flex justify-content-center">
          <AllocationPie before={beforeWeights || {}} after={afterWeights || {}} />
        </div>
      )}
      {cumulative && (
        <div className="my-4">
          <CumulativeReturns before={cumulative.before || []} after={cumulative.after || []} />
        </div>
      )}
      {cumulative && (
        <div className="my-4">
          <RollingMetricsChart
            beforeAfter={cumulative}
            window={rollingWindow}
            onWindowChange={setRollingWindow}
          />
        </div>
      )}
      {(riskContribBefore || riskContribAfter) && (
        <div className="my-4">
          <RiskContributionBar
            before={riskContribBefore || {}}
            after={riskContribAfter || {}}
          />
        </div>
      )}
      {correlation && (
        <div className="my-4">
          <CorrelationHeatmap
            tickers={correlation.tickers}
            matrix={correlation.matrix}
          />
        </div>
      )}
      {cumulative && (
        <div className="my-4">
          <DrawdownChart beforeAfter={cumulative} />
        </div>
      )}
      <LearningAssistantPanel />
      <div className="my-4 text-center">
        <button
          className="btn btn-secondary"
          onClick={() => navigate("/quiz")}
          disabled={!meetsThresholds}
        >
          Take Quiz
        </button>
      </div>
    </div>
  );
}
