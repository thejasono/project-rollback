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
  }
};

export default function StrategyForm({ strategy, onRun, initialParams = {} }) {
  const [values, setValues] = useState(() => ({
    target_return: initialParams.target_return ?? "",
    allow_shorting: initialParams.allow_shorting ?? false,
    risk_free_rate: initialParams.risk_free_rate ?? "",
    min_weight: initialParams.min_weight ?? "",
    max_weight: initialParams.max_weight ?? ""
  }));

  const [errors, setErrors] = useState({});

  function handleChange(e) {
    const { name, value, type, checked } = e.target;
    setValues((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value
    }));
  }

  function validate() {
    const newErrors = {};
    for (const field of STRATEGY_FIELDS[strategy] || []) {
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
    for (const field of STRATEGY_FIELDS[strategy] || []) {
      const val = values[field.name];
      if (field.type === "number") {
        params[field.name] = parseFloat(val);
      } else if (field.type === "json") {
        params[field.name] = val === "" ? undefined : JSON.parse(val);
      } else if (field.type === "checkbox") {
        params[field.name] = !!val;
      }
    }
    onRun && onRun({ strategy, params });
  }

  const fields = STRATEGY_FIELDS[strategy] || [];

  return (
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
  );
}

