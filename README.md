# Portfolio Optimizer

A multi-service application for exploring portfolio-optimization concepts with an educational helper that answers questions for learning purposes. The project is composed of three main components that can be run together using Docker or individually during development. This project is not a training bot or a financial-advice tool.

## Architecture

- **frontend/** – React + Vite interface for uploading data, configuring strategies and viewing optimization results.
- **summerprojectcodex/** – Flask API that normalizes uploaded CSV data and runs optimization algorithms via [PyPortfolioOpt](https://github.com/robertmartin8/PyPortfolioOpt).
- **AI_chatbot/** – Retrieval-augmented educational Q&A service that indexes project documentation and answers questions through a Flask endpoint.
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

## Repository Structure

```
portfolio-optimizer/
├── AI_chatbot/           # RAG-based documentation learning assistant
├── frontend/             # Vite/React UI
├── summerprojectcodex/   # Portfolio optimization engine
├── docker-compose.yml    # Container orchestration
└── README.md
```

Each component contains its own tests and environment configuration.
