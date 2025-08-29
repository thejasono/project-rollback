import sys
from pathlib import Path
import importlib

sys.path.append(str(Path(__file__).resolve().parents[1]))


def test_chat_failure(monkeypatch):
    server = importlib.import_module("server")

    def boom(message, session_id=None):
        raise RuntimeError("boom")

    monkeypatch.setattr(server, "answer_question", boom)
    client = server.app.test_client()
    resp = client.post("/chat", json={"message": "hi"})

    assert resp.status_code == 500
    assert resp.get_json() == {"error": "failed to generate response"}

