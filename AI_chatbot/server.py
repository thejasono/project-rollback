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
    payload = request.get_json()
    user_msg = payload.get("message", "")
    reply = answer_question(user_msg)  # call into your QA pipeline
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
