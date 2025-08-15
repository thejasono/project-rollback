import sys
from pathlib import Path
import importlib
import pytest

sys.path.append(str(Path(__file__).resolve().parents[1]))


def fresh_module(monkeypatch, ttl="3600"):
    monkeypatch.setenv("CHATBOT_MEMORY_TTL", ttl)
    import answer_question
    importlib.reload(answer_question)
    return answer_question


def test_memory_isolation(monkeypatch):
    aq = fresh_module(monkeypatch)
    monkeypatch.setattr(aq, "retrieve", lambda q: [])
    monkeypatch.setattr(aq, "call_ollama", lambda prompt: "ok")

    aq.answer_question("hi", session_id="a")
    aq.answer_question("hello", session_id="b")

    assert "a" in aq._memory_store
    assert "b" in aq._memory_store
    assert len(aq._memory_store["a"]["memory"].messages) == 2
    assert len(aq._memory_store["b"]["memory"].messages) == 2

    aq.answer_question("again", session_id="a")
    assert len(aq._memory_store["a"]["memory"].messages) == 4
    assert len(aq._memory_store["b"]["memory"].messages) == 2


def test_memory_cleanup(monkeypatch):
    aq = fresh_module(monkeypatch, ttl="1")
    monkeypatch.setattr(aq, "retrieve", lambda q: [])
    monkeypatch.setattr(aq, "call_ollama", lambda prompt: "ok")

    monkeypatch.setattr(aq, "_get_now", lambda: 0)
    aq.answer_question("hi", session_id="old")
    assert "old" in aq._memory_store

    monkeypatch.setattr(aq, "_get_now", lambda: 2)
    aq.answer_question("hi", session_id="new")

    assert "old" not in aq._memory_store
    assert "new" in aq._memory_store
