# Portfolio Optimization Pipeline

This repository provides a small Flask API and command line tools for normalizing
portfolio CSV files and generating optimized weights via
[PyPortfolioOpt](https://github.com/robertmartin8/PyPortfolioOpt).

## Pipeline

1. **Raw CSV** – a portfolio export containing at least `ticker`, `quantity` and
   `price` columns.
2. **Normalization** – `normalizer.normalize_csv_file` cleans the data by
   trimming whitespace, standardising ticker symbols and parsing numeric and
   date columns.
3. **Price Data** – historical prices are loaded from `data/weekly_prices.csv`
   (or your own file) to compute expected returns and covariance.
4. **Optimization** – `optimizer.optimize_from_file` calls one of the strategies
   listed below to generate optimal weights.
5. **Engine** – `engine.run_pipeline` glues these steps together so a single
   call with a raw CSV path returns the optimization results.

The `engine.py` script can be invoked directly. By default it will use the
bundled `data/mock_portfolio.csv` file but you can provide your own path:

```bash
python engine.py my_portfolio.csv
```

This will create a normalised copy under `./normalized/` and output the
optimised allocation.

## Optimization Strategies

The API exposes several optimization methods which can be selected via the
`method` parameter.  Strategies are grouped into tiers from basic to advanced.

All endpoints also accept an optional `risk_free_rate` (default `0.02`) used
by Sharpe-ratio based optimizers such as `max_sharpe` and `black_litterman`.

### Tier 1 – Core

* **`max_sharpe`** – maximise the portfolio Sharpe ratio using PyPortfolioOpt.
* **`mvo`** – classical mean-variance optimisation for a target return.
* **`mvp`** – minimum-variance portfolio ignoring expected returns.

### Tier 2 – Exploratory

* **`efficient_frontier`** – generate a series of portfolios along the
  efficient frontier for different target returns.

### Tier 3 – Advanced

* **`risk_parity`** – balance risk contributions so each asset contributes
  equally to portfolio variance.
* **`sortino`** – maximise the Sortino ratio using downside deviation.  Accepts a
  `downside_threshold` (minimum acceptable return) plus optional weight bounds
  and a `shorting` flag.
* **`black_litterman`** – blend market equilibrium returns with user views
  before optimising.

## API Endpoints

### `POST /normalize`

Upload a raw portfolio CSV and receive a cleaned version back:

```bash
curl -F "file=@data/mock_portfolio.csv" http://localhost:5000/normalize
```

### `POST /optimize`

Run an optimisation on a normalised portfolio.  The request body accepts
optional fields including `n_points` for the efficient frontier, `min_weight`
and `max_weight` (or a `weight_constraints` object with the same fields) to set
global bounds, and a `shorting` flag to allow negative weights:

```json
{
  "normalized_csv_path": "normalized/mock_portfolio.csv",
  "method": "mvo",
  "target_return": 0.1,
  "min_weight": 0.05,
  "max_weight": 0.4,
  "shorting": false
}
```

```bash
curl -X POST http://localhost:5000/optimize \
  -H "Content-Type: application/json" \
  -d '{"normalized_csv_path":"normalized/mock_portfolio.csv","method":"mvo","target_return":0.1,"min_weight":0.05,"max_weight":0.4,"shorting":false}'
```

To compute the minimum variance portfolio (MVP) without specifying a target
return, reuse the same weight bounds.  This example uses the `weight_constraints`
wrapper, but the top-level `min_weight`/`max_weight` fields work here as well:

```json
{
  "normalized_csv_path": "normalized/mock_portfolio.csv",
  "method": "mvp",
  "weight_constraints": {"min_weight": 0.05, "max_weight": 0.4},
  "shorting": false
}
```

```bash
curl -X POST http://localhost:5000/optimize \
  -H "Content-Type: application/json" \
  -d '{"normalized_csv_path":"normalized/mock_portfolio.csv","method":"mvp","weight_constraints":{"min_weight":0.05,"max_weight":0.4},"shorting":false}'
```

When the `method` is `efficient_frontier`, the response includes a `frontier` array containing all computed portfolios so that clients can visualise the curve:

```json
{
  "normalized_csv_path": "normalized/mock_portfolio.csv",
  "method": "efficient_frontier",
  "n_points": 3,
  "weight_constraints": {"min_weight": 0.0, "max_weight": 1.0},
  "shorting": false
}
```
The response then includes a `frontier` array of `{return, risk, weights}`
objects for each point on the curve.

For Sortino-ratio optimisation you can provide a `downside_threshold` (also
known as the minimum acceptable return).  Weight bounds and the `shorting` flag
behave the same as for other strategies:

```json
{
  "normalized_csv_path": "normalized/mock_portfolio.csv",
  "method": "sortino",
  "downside_threshold": 0.01,
  "min_weight": 0.0,
  "max_weight": 1.0,
  "shorting": false
}
```

For Black–Litterman optimisation supply market-capitalisation weights together
with your views and confidence levels. Views and confidences can be provided as
JSON objects mapping tickers to expected excess returns and confidence scores:

```json
{
  "normalized_csv_path": "normalized/mock_portfolio.csv",
  "method": "black_litterman",
  "risk_free_rate": 0.015,
  "market_weights": {"AAPL": 0.6, "MSFT": 0.4},
  "views": {"AAPL": 0.05, "MSFT": -0.02},
  "confidences": {"AAPL": 0.7, "MSFT": 0.4}
}
```

This corresponds to the following view/confidence matrix:

| Ticker | View  | Confidence |
| ------ | ----- | ---------- |
| AAPL   | 0.05  | 0.7        |
| MSFT   | -0.02 | 0.4        |


## Testing

Unit tests can be run with `pytest`.  A small helper module (`sample_data.py`)
provides an example CSV used by `tests/test_engine.py` to exercise the pipeline.

During testing we patched out the optimizer call to avoid network requests to
`yfinance` and ensure fast, deterministic results.
