from flask import Flask, request, jsonify, render_template, Response
from flask_cors import CORS
from normalization_api_handler import handle_normalization
from optimizer import optimize_from_file, OptimizationSettings
import os
import json
import pandas as pd
import sys


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)
NORMALIZED_DIR = os.path.join(ROOT_DIR, "normalized")
DATA_DIR = os.path.join(ROOT_DIR, "data")
os.makedirs(NORMALIZED_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)

sys.path.append(ROOT_DIR)
from evaluation.recorder import record_quiz_result, DEFAULT_PATH as EVAL_RESULTS_PATH


def is_safe_path(path: str, base: str) -> bool:
    """Return True if ``path`` is within ``base`` directory."""
    if not path:
        return False
    real_base = os.path.realpath(base)
    real_path = os.path.realpath(path)
    return real_path.startswith(real_base)

DEFAULT_PRICE_CSV = os.path.join(DATA_DIR, "weekly_prices.csv")

app = Flask(__name__)
CORS(app)

QUIZ_QUESTIONS = [
    {
        "id": "volatility_metric",
        "question": "Which metric measures portfolio volatility?",
        "options": ["Sharpe ratio", "Standard deviation", "Alpha"],
        "correct": 1,
        "explanation": "Standard deviation quantifies how much returns vary, making it a common measure of volatility.",
    },
    {
        "id": "sharpe_meaning",
        "question": "What does a higher Sharpe ratio indicate?",
        "options": ["Better risk-adjusted return", "More diversification", "Lower returns"],
        "correct": 0,
        "explanation": "A higher Sharpe ratio means an investment earns more return per unit of risk.",
    },
]

@app.route('/')
def home():
    return "Portfolio Optimizer API is running."

@app.route('/normalize', methods=['POST'])
def normalize():
    if 'file' not in request.files:
        return jsonify({"status": "error", "message": "No file uploaded"}), 400

    file = request.files['file']
    response, status_code = handle_normalization(file)
    if status_code == 200:
        response["normalized_csv_path"] = response.pop("output_path")
    return jsonify(response), status_code

@app.route('/optimize', methods=['POST'])
def optimize_portfolio():
    data = request.get_json()
    normalized_csv_path = data.get("normalized_csv_path")
    method = data.get("method", "max_sharpe")
    price_csv_path = data.get("price_csv_path", DEFAULT_PRICE_CSV)
    risk_free_rate = data.get("risk_free_rate")
    n_points = data.get("n_points", 25)

    weight_constraints = data.get("weight_constraints", {})
    min_weight = data.get(
        "min_weight",
        weight_constraints.get("min_weight", weight_constraints.get("min", 0.0)),
    )
    max_weight = data.get(
        "max_weight",
        weight_constraints.get("max_weight", weight_constraints.get("max", 1.0)),
    )
    allow_shorting = data.get("shorting", data.get("allow_shorting", False))

    downside_threshold = 0.0
    if method == "sortino":
        downside_threshold = data.get("downside_threshold", 0.0)

    if not (
        normalized_csv_path
        and is_safe_path(normalized_csv_path, NORMALIZED_DIR)
        and os.path.exists(normalized_csv_path)
    ):
        return (
            jsonify(
                {
                    "status": "error",
                    "message": "Invalid or missing normalized_csv_path",
                }
            ),
            400,
        )

    if not is_safe_path(price_csv_path, DATA_DIR):
        return (
            jsonify(
                {
                    "status": "error",
                    "message": "Invalid price_csv_path",
                }
            ),
            400,
        )

    settings_kwargs = dict(
        method=method,
        target_return=data.get("target_return"),
        min_weight=min_weight,
        max_weight=max_weight,
        allow_shorting=allow_shorting,
        n_points=n_points,
        downside_threshold=downside_threshold,
    )
    if risk_free_rate is not None:
        settings_kwargs["risk_free_rate"] = risk_free_rate
    settings = OptimizationSettings(**settings_kwargs)

    if method == "black_litterman":
        mw = data.get("market_weights")
        if mw:
            settings.market_weights = pd.Series(mw)
        views = data.get("views")
        if views:
            if isinstance(views, list):
                rows = []
                for item in views:
                    tickers = item.get("tickers", [])
                    weights = item.get("weights", [])
                    view_val = item.get("view")
                    row = {t: w for t, w in zip(tickers, weights)}
                    row["view"] = view_val
                    rows.append(row)
                settings.views = pd.DataFrame(rows)
            else:
                settings.views = pd.Series(views)
        conf = data.get("confidences")
        if conf:
            settings.confidences = pd.Series(conf)

    results = optimize_from_file(
        os.path.realpath(normalized_csv_path),
        price_csv_path=os.path.realpath(price_csv_path),
        settings=settings,
    )
    if results.get("status") == "success" and "optimized_weights" in results:
        results["weights"] = results["optimized_weights"]
    return jsonify(results), 200


@app.route('/evaluation/quiz', methods=['GET', 'POST'])
@app.route('/quiz', methods=['GET', 'POST'])
def quiz_handler():
    if request.method == 'GET':
        public_questions = [
            {k: v for k, v in q.items() if k not in ('correct', 'explanation')} for q in QUIZ_QUESTIONS
        ]
        return jsonify({'questions': public_questions}), 200

    data = request.get_json() or {}
    user_id = data.get('user_id')
    answers = data.get('answers')
    errors = []

    if not isinstance(user_id, str) or not user_id.strip():
        errors.append('user_id is required')

    if not isinstance(answers, list):
        errors.append('answers must be a list')
        answers = []

    validated = []
    if isinstance(answers, list):
        for idx, ans in enumerate(answers):
            if not isinstance(ans, dict):
                errors.append(f'answer {idx} must be an object')
                continue
            if 'question_id' not in ans or 'selected_option' not in ans:
                errors.append(f'answer {idx} missing question_id or selected_option')
                continue
            validated.append(ans)

    if errors:
        return jsonify({'status': 'error', 'errors': errors}), 400

    correct_lookup = {
        q['id']: q['options'][q['correct']] for q in QUIZ_QUESTIONS
    }
    explanation_lookup = {
        q['id']: q.get('explanation', '') for q in QUIZ_QUESTIONS
    }
    results = []
    for ans in validated:
        qid = ans['question_id']
        selected = ans['selected_option']
        correct_answer = correct_lookup.get(qid)
        is_correct = selected == correct_answer
        results.append({
            'question_id': qid,
            'selected_option': selected,
            'correct_answer': correct_answer,
            'correct': is_correct,
            'explanation': explanation_lookup.get(qid, ''),
        })
    score = sum(1 for r in results if r['correct'])

    try:
        user_name = data.get('user_name', user_id)
        record_quiz_result(user_id, user_name, score, {'answers': results})
    except Exception:
        return jsonify({'status': 'error', 'message': 'failed to record result'}), 500

    return jsonify({'status': 'success', 'score': score, 'results': results}), 200


@app.route('/evaluation/export', methods=['GET'])
def evaluation_export():
    fmt = (request.args.get('format', 'json') or 'json').lower()
    try:
        with open(EVAL_RESULTS_PATH, encoding='utf-8') as fh:
            data = json.load(fh)
    except (OSError, json.JSONDecodeError):
        data = {"interactions": [], "quiz_results": []}

    interactions = data.get('interactions', [])
    quiz_results = data.get('quiz_results', [])
    avg_score = (
        sum(q.get('score', 0) for q in quiz_results) / len(quiz_results)
        if quiz_results
        else 0.0
    )
    metrics = {
        'num_interactions': len(interactions),
        'num_quiz_results': len(quiz_results),
        'average_quiz_score': avg_score,
    }

    if fmt == 'csv':
        from io import StringIO
        import csv

        output = StringIO()
        writer = csv.writer(output)
        writer.writerow(['metric', 'value'])
        for k, v in metrics.items():
            writer.writerow([k, v])
        csv_data = output.getvalue()
        return Response(
            csv_data,
            mimetype='text/csv',
            headers={'Content-Disposition': 'attachment; filename=evaluation_metrics.csv'},
        )
    return jsonify(metrics)
    

@app.route('/upload', methods=['GET'])
def upload_form():
    error = request.args.get('error')
    return render_template('upload.html', error=error)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
