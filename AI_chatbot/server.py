from flask import Flask, request, jsonify
from flask_cors import CORS
from answer_question import answer_question

app = Flask(__name__)
CORS(app)  # allow browser requests

@app.get("/health")
def health():
    return jsonify({"status": "ok"}), 200

@app.post("/chat")
def chat():
    payload = request.get_json() or {}
    user_msg = payload.get("message", "")
    session_id = payload.get("session_id") or request.headers.get("X-Session-ID") or request.remote_addr
    try:
        reply = answer_question(user_msg, session_id=session_id)
    except Exception:
        app.logger.exception("failed to generate response")
        return jsonify({"error": "failed to generate response"}), 500
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
