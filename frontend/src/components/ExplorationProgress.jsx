import { createContext, useContext, useEffect, useState } from "react";

export const ProgressContext = createContext({
  sessionSeconds: 0,
  runs: 0,
  strategies: new Set(),
  charts: new Set(),
  recordRun: () => {},
  recordChart: () => {},
  meetsThresholds: false,
});

export const PROGRESS_REQUIREMENTS = {
  timeSec: 300,
  runs: 3,
  strategies: 2,
  charts: 3,
};

export function useExplorationProgress() {
  return useContext(ProgressContext);
}

export default function ExplorationProgress({ children }) {
  const [sessionStart] = useState(() => Date.now());
  const [now, setNow] = useState(() => Date.now());
  const [runs, setRuns] = useState(0);
  const [strategies, setStrategies] = useState(new Set());
  const [charts, setCharts] = useState(new Set());

  useEffect(() => {
    const id = setInterval(() => setNow(Date.now()), 1000);
    return () => clearInterval(id);
  }, []);

  const recordRun = (strategy) => {
    setRuns((r) => r + 1);
    setStrategies((prev) => new Set(prev).add(strategy));
  };

  const recordChart = (name) => {
    setCharts((prev) => {
      if (prev.has(name)) return prev;
      const next = new Set(prev);
      next.add(name);
      return next;
    });
  };

  const sessionSeconds = Math.floor((now - sessionStart) / 1000);
  const meetsThresholds =
    sessionSeconds >= PROGRESS_REQUIREMENTS.timeSec &&
    runs >= PROGRESS_REQUIREMENTS.runs &&
    strategies.size >= PROGRESS_REQUIREMENTS.strategies &&
    charts.size >= PROGRESS_REQUIREMENTS.charts;

  const value = {
    sessionSeconds,
    runs,
    strategies,
    charts,
    recordRun,
    recordChart,
    meetsThresholds,
  };

  return (
    <ProgressContext.Provider value={value}>
      <div className="alert alert-light small" role="status">
        Time: {sessionSeconds}s | Runs: {runs} | Strategies: {strategies.size} | Charts: {charts.size}
      </div>
      {children}
    </ProgressContext.Provider>
  );
}

