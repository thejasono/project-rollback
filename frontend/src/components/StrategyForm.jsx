import { useState } from "react";

const STRATEGY_FIELDS = {
  mean_variance: [
    { name: "target_return", label: "Target Return", type: "number" },
    { name: "allow_shorting", label: "Allow Shorting", type: "checkbox" }
  ],
  max_sharpe: [
    { name: "risk_free_rate", label: "Risk Free Rate", type: "number" },
    { name: "allow_shorting", label: "Allow Shorting", type: "checkbox" }
  ],
  min_variance: [
    { name: "allow_shorting", label: "Allow Shorting", type: "checkbox" }
  ],
  risk_parity: [
    { name: "min_weight", label: "Min Weight", type: "number" },
    { name: "max_weight", label: "Max Weight", type: "number" }
  ],
  sortino: [
    { name: "downside_threshold", label: "Downside Threshold", type: "number" },
    { name: "weight_bounds", label: "Weight Bounds", type: "json" },
    { name: "allow_shorting", label: "Allow Shorting", type: "checkbox" }
  ],
  black_litterman: [
    { name: "market_weights", label: "Market Weights", type: "json" },
    { name: "views", label: "Views", type: "json" },
    {
      name: "confidences",
      label: "Ticker Confidences",
      type: "json"
    }
  ]
};

const HELP_TEXTS = {
  risk_parity: {
    min_weight:
      "Weight is the fraction of total capital allocated to an asset. Setting min and max bounds controls concentration. Example: 0.10 means 10% of your portfolio goes into the asset.",
    max_weight:
      "Weight is the fraction of total capital allocated to an asset. Setting min and max bounds controls concentration. Example: 0.10 means 10% of your portfolio goes into the asset."
  },
  mean_variance: {
    target_return:
      "Sets the desired annualized portfolio return the optimizer should aim for. Example: 0.08 for an 8% target."
  },
  max_sharpe: {
    risk_free_rate:
      "Typical return of a safe asset such as a Treasury bill. The Sharpe ratio uses this as a baseline. Example: 0.02 represents a 2% Treasury yield."
  },
  sortino: {
    downside_threshold:
      "Return floor for penalizing downside moves. Example: 0.0 uses the risk-free rate.",
    weight_bounds:
      "JSON array [min, max] or per-asset object to constrain weights. Example: [0.0, 1.0]."
  },
  black_litterman: {
    market_weights:
      "Baseline market-cap weights. Example: { \"SPY\": 0.6, \"EFA\": 0.3, \"IEF\": 0.1 }",
    views:
      "Investor views as JSON. Example: [{ \"tickers\": [\"SPY\", \"EFA\"], \"weights\": [1, -1], \"view\": 0.01 }]",
    confidences:
      "Confidence levels for each ticker. Example: { \"SPY\": 0.5, \"EFA\": 0.5 }"
  }
};

export default function StrategyForm({
  strategy,
  onRun,
  initialParams = {},
  showAdvanced = false,
  onToggleAdvanced
}) {
  const [values, setValues] = useState(() => ({
    target_return: initialParams.target_return ?? "",
    allow_shorting: initialParams.allow_shorting ?? false,
    risk_free_rate: initialParams.risk_free_rate ?? "",
    min_weight: initialParams.min_weight ?? "",
    max_weight: initialParams.max_weight ?? "",
    downside_threshold: initialParams.downside_threshold ?? 0,
    weight_bounds: initialParams.weight_bounds
      ? JSON.stringify(initialParams.weight_bounds)
      : "[0.0, 1.0]",
    market_weights: initialParams.market_weights
      ? JSON.stringify(initialParams.market_weights)
      : '{ "SPY": 0.6, "EFA": 0.3, "IEF": 0.1 }',
    views: initialParams.views
      ? JSON.stringify(initialParams.views)
      : '[{ "tickers": ["SPY", "EFA"], "weights": [1, -1], "view": 0.01 }]',
    confidences: initialParams.confidences
      ? JSON.stringify(initialParams.confidences)
      : '{ "SPY": 0.5, "EFA": 0.5 }'
  }));

  const [errors, setErrors] = useState({});

  const isAdvanced = strategy === "sortino" || strategy === "black_litterman";
  const fields = isAdvanced && !showAdvanced ? [] : STRATEGY_FIELDS[strategy] || [];

  function handleChange(e) {
    const { name, value, type, checked } = e.target;
    setValues((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value
    }));
  }

  function validate() {
    const newErrors = {};
    for (const field of fields) {
      const val = values[field.name];
      if (field.type === "number") {
        if (val === "" || isNaN(Number(val))) {
          newErrors[field.name] = "Must be a valid number";
        }
      } else if (field.type === "json" && val !== "") {
        try {
          JSON.parse(val);
        } catch {
          newErrors[field.name] = "Invalid JSON";
        }
      }
    }
    return newErrors;
  }

  function handleSubmit(e) {
    e.preventDefault();
    const errs = validate();
    setErrors(errs);
    if (Object.keys(errs).length) return;

    const params = {};
    for (const field of fields) {
      const val = values[field.name];
      if (field.name === "weight_bounds" && val !== "") {
        try {
          const parsed = JSON.parse(val);
          if (Array.isArray(parsed) && parsed.length === 2) {
            params.min_weight = parsed[0];
            params.max_weight = parsed[1];
          } else {
            params.weight_bounds = parsed;
          }
        } catch {
          /* already validated */
        }
      } else if (field.type === "number") {
        params[field.name] = parseFloat(val);
      } else if (field.type === "json") {
        params[field.name] = val === "" ? undefined : JSON.parse(val);
      } else if (field.type === "checkbox") {
        params[field.name] = !!val;
      }
    }
    onRun && onRun({ strategy, params });
  }

  return (
    <>
      <div className="form-check form-switch mb-3">
        <input
          className="form-check-input"
          type="checkbox"
          id="advancedToggle"
          checked={showAdvanced}
          onChange={(e) => onToggleAdvanced && onToggleAdvanced(e.target.checked)}
        />
        <label className="form-check-label" htmlFor="advancedToggle">
          Advanced
        </label>
      </div>
      <form onSubmit={handleSubmit} className="mb-3">
        {fields.map((f) => {
          const helpText = HELP_TEXTS[strategy]?.[f.name];
          return (
            <div className="mb-3" key={f.name}>
              {f.type === "checkbox" ? (
                <div className="form-check">
                <input
                  className="form-check-input"
                  type="checkbox"
                  id={f.name}
                  name={f.name}
                  checked={!!values[f.name]}
                  onChange={handleChange}
                />
                <label className="form-check-label" htmlFor={f.name}>
                  {f.label}
                </label>
              </div>
            ) : f.type === "json" ? (
              <>
                <label className="form-label" htmlFor={f.name}>
                  {f.label}
                </label>
                <textarea
                  id={f.name}
                  name={f.name}
                  className="form-control"
                  value={values[f.name]}
                  onChange={handleChange}
                />
              </>
            ) : (
              <>
                <label className="form-label" htmlFor={f.name}>
                  {f.label}
                </label>
                <input
                  id={f.name}
                  name={f.name}
                  type="number"
                  className="form-control"
                  value={values[f.name]}
                  onChange={handleChange}
                />
              </>
            )}
            {helpText && <div className="form-text">{helpText}</div>}
            {errors[f.name] && (
              <div className="text-danger small">{errors[f.name]}</div>
            )}
          </div>
        );
      })}
        <button type="submit" className="btn btn-success">
          Run
        </button>
      </form>
    </>
  );
}

