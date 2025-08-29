# Portfolio Optimizer
*Interactive dashboard, forms, and chatbot for learning portfolio optimization.*

A multi-service application for exploring portfolio-optimization concepts with an educational helper that answers questions for learning purposes. The project is composed of three main components that can be run together using Docker or individually during development.

## Problem Statement

`portfolio-optimizer` is an educational sandbox that helps new investors explore how different portfolio strategies alter risk and return. The interface automatically loads a normalized sample dataset (`normalized_mock_portfolio.csv`) so learners can begin experimenting immediately. Try the core strategies—mean-variance, max Sharpe, and risk parity—to see how each reshapes the portfolio. Users can still upload custom data, run optimization algorithms, and interpret the results with help from an integrated AI chatbot. The dashboard, forms, and chatbot support experimentation and do not provide financial advice or automated trading. The core goal is to enable retail investors to self‑educate on portfolio construction techniques so they can confidently design and assess a simple diversified portfolio.

How do mean-variance, max Sharpe, and risk parity strategies change expected return, volatility, and Sharpe ratio compared with an equal-weight portfolio?

## Project Objectives

1. Provide an interactive dashboard for uploading data and visualizing portfolio metrics.
2. Offer configurable strategies (mean‑variance, max Sharpe, risk parity, Sortino, Black–Litterman).
3. Include an AI chatbot that answers questions about algorithms, metrics, and financial terms.
4. Support containerized or manual deployment so learners can run services together or separately.

## Learning Objectives (Measurable Outcomes)

By the end of a session, you'll have a clear understanding of what
mean-variance, max Sharpe, and risk parity strategies are and how they change
your portfolio's expected return, volatility, and Sharpe ratio compared with an
equal-weight portfolio.

1. Run at least two of the strategies—mean-variance, max Sharpe, or risk parity—on the sample dataset.
2. Record each strategy's expected return, volatility, and Sharpe ratio relative to an equal-weight baseline.
3. Describe in one sentence how each strategy changes your portfolio's risk and return.
4. Complete a three-question survey (results stored in the [evaluation](evaluation) module) rating your understanding on a 1–5 scale.


## Architecture

- **frontend/** – React + Vite interface for uploading data, configuring strategies and viewing optimization results.
- **summerprojectcodex/** – Flask API that normalizes uploaded CSV data and runs optimization algorithms via [PyPortfolioOpt](https://github.com/robertmartin8/PyPortfolioOpt).
- **AI_chatbot/** – Educational Q&A service powered by a pre-trained Mistral model and served through a Flask endpoint.
- **docker-compose.yml** – Orchestrates the frontend, engine and learning assistant services for a full stack deployment.

## Setup

### Run with Docker

```bash
docker-compose up --build
```

The command builds all images and launches the frontend on port **8080**, the optimization engine on **5000**, and the learning assistant on **8000**.

### Run components manually

#### Frontend

```bash
cd frontend
npm install
npm run dev
```

The development server defaults to http://localhost:5173.

#### Portfolio Engine

```bash
cd summerprojectcodex
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install -r requirements.txt
python app.py
```

This starts the Flask API for normalization and optimization on port **5000**.

#### Learning Assistant

```bash
cd AI_chatbot
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python server.py
```

The learning assistant service exposes `/health` and question answering endpoints on port **8000**.
On first run the `mistralai/Mistral-7B-Instruct-v0.2` weights (~13 GB) are
downloaded to the Hugging Face cache. A GPU with at least 16 GB of memory is
recommended. To pre-fetch the model, run:

```bash
python -c "from transformers import AutoModelForCausalLM, AutoTokenizer; AutoTokenizer.from_pretrained('mistralai/Mistral-7B-Instruct-v0.2'); AutoModelForCausalLM.from_pretrained('mistralai/Mistral-7B-Instruct-v0.2')"
```

## Repository Structure

```
portfolio-optimizer/
├── AI_chatbot/           # Mistral-based documentation learning assistant
├── frontend/             # Vite/React UI
├── summerprojectcodex/   # Portfolio optimization engine
├── docker-compose.yml    # Container orchestration
└── README.md
```

Each component contains its own tests and environment configuration.

## Strategy Examples

The examples below illustrate what the app might display after running each optimization. Numbers are hypothetical and for learning purposes only – they are not financial advice.

### Mean‑Variance Optimization

|              | Return | Risk | Allocation |
|--------------|-------:|----:|-----------|
| Starting     | 8%     | 12% | Stock A 50%, Stock B 50% |
| Optimized    | 7.5%   | 9%  | Stock A 40%, Stock B 60% |

The KPIGrid compares before/after risk and return, the allocation pie shows the weight shift toward Stock B, and the risk contribution bars reveal how each asset's influence changed.

#### Retail Interpretation
The optimized mix lowers risk but shaves some return. Rebalancing to these weights may lead to trading fees and taxable events, and with only two stocks diversification is limited. Historical performance does not guarantee future results; use this output for learning purposes only.

### Max Sharpe

|              | Return | Risk | Sharpe | Allocation |
|--------------|-------:|----:|-------:|-----------|
| Starting     | 8%     | 12% | 0.60   | Stock A 50%, Stock B 50% |
| Optimized    | 9%     | 11% | 0.73   | Stock A 35%, Stock B 65% |

Running this strategy moves the portfolio along the efficient frontier and the KPIGrid highlights the improved Sharpe ratio alongside new weights and risk contributions.

#### Retail Interpretation
A higher Sharpe ratio means more return per unit of risk, but chasing it through rebalancing can incur trading costs and taxes. The example uses just two assets, so diversification remains narrow, and past Sharpe values may not persist. This scenario is for learning purposes only and not a forecast.

### Minimum Variance

|              | Return | Risk | Allocation |
|--------------|-------:|----:|-----------|
| Starting     | 8%     | 12% | Stock A 50%, Stock B 50% |
| Optimized    | 6%     | 8%  | Stock A 30%, Stock B 70% |

The efficient frontier shifts toward lower volatility, while the KPIGrid and charts confirm reduced risk at the cost of return.

#### Retail Interpretation
Lower volatility can ease portfolio swings, yet rebalancing toward this mix might trigger fees and tax implications. With limited assets the diversification benefit is small, and there is no assurance that calm past data will continue. Use these numbers for learning, not as future guarantees.

### Risk Parity

|              | Risk Contribution | Allocation |
|--------------|-----------------:|-----------|
| Starting     | Stock A 60%, Stock B 40% | Stock A 50%, Stock B 50% |
| Optimized    | Stock A 50%, Stock B 50% | Stock A 45%, Stock B 55% |

The risk contribution bars balance out and the KPIGrid notes any overall risk/return change, demonstrating how weights adjust to equalize risk.

#### Retail Interpretation
Equal risk contributions can help avoid concentration, yet maintaining this balance may involve trading costs and tax considerations. With only two holdings diversification is still limited, and shifting correlations could change outcomes. Past results are not predictive; this example is for learning purposes only.

These scenarios are provided solely to help understand the system's outputs.

## Advanced Strategies

Sortino and Black–Litterman are exposed behind an **Advanced** toggle for learners who want to experiment with additional assumptions. Defaults are supplied so they run immediately, and inputs accept JSON for flexibility.

### Sortino

Required fields and defaults:

```json
{
  "downside_threshold": 0.0,
  "weight_bounds": [0.0, 1.0],
  "allow_shorting": false
}
```

### Black–Litterman

Required fields and defaults:

```json
{
  "market_weights": { "SPY": 0.6, "EFA": 0.3, "IEF": 0.1 },
  "views": [
    { "tickers": ["SPY", "EFA"], "weights": [1, -1], "view": 0.01 }
  ],
  "confidences": [0.5]
}
```

Inline help text and the chatbot provide further guidance on how to interpret these parameters.
