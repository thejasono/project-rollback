import sys
from pathlib import Path
import pytest

sys.path.append(str(Path(__file__).resolve().parents[1]))
import answer_question


def test_memory_isolation(monkeypatch):
    monkeypatch.setattr(answer_question, "retrieve", lambda q: [])
    monkeypatch.setattr(answer_question, "call_ollama", lambda prompt: "ok")

    reply1 = answer_question.answer_question("hi", session_id="a")
    reply2 = answer_question.answer_question("hello", session_id="b")

    assert "a" in answer_question._memory_store
    assert "b" in answer_question._memory_store
    assert len(answer_question._memory_store["a"].messages) == 2
    assert len(answer_question._memory_store["b"].messages) == 2

    answer_question.answer_question("again", session_id="a")
    assert len(answer_question._memory_store["a"].messages) == 4
    assert len(answer_question._memory_store["b"].messages) == 2
