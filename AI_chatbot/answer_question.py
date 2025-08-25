from __future__ import annotations

import os
import time
from typing import List

try:
    from langchain_community.chat_message_histories import ChatMessageHistory
    from langchain.schema import AIMessage, HumanMessage
except Exception:  # minimal fallback implementations
    class HumanMessage:
        def __init__(self, content: str):
            self.content = content
            self.type = "human"

    class AIMessage:
        def __init__(self, content: str):
            self.content = content
            self.type = "ai"

    class ChatMessageHistory:
        def __init__(self):
            self.messages: List[object] = []

        def add_user_message(self, content: str) -> None:
            self.messages.append(HumanMessage(content))

        def add_ai_message(self, content: str) -> None:
            self.messages.append(AIMessage(content))

try:  # pragma: no cover - optional dependency
    from retrieve import retrieve  # type: ignore
except Exception:
    def retrieve(query: str):  # type: ignore
        return []

try:  # pragma: no cover - optional dependency
    from ollama_chat import call_ollama  # type: ignore
except Exception:
    def call_ollama(prompt: str) -> str:  # type: ignore
        return ""

from metric_parser import parse_metrics
from strategy_prompts import get_prompt_for_strategy

MEMORY_TTL = int(os.getenv("CHATBOT_MEMORY_TTL", "3600"))

# Mapping of session_id -> {"memory": ChatMessageHistory, "last_access": float}
_memory_store: dict[str, dict[str, object]] = {}


def _get_now() -> float:
    return time.time()


def _cleanup_memory(now: float | None = None) -> None:
    current = now if now is not None else _get_now()
    expired = [
        sid
        for sid, data in _memory_store.items()
        if current - data["last_access"] > MEMORY_TTL
    ]
    for sid in expired:
        del _memory_store[sid]


def _get_memory(session_id: str) -> ChatMessageHistory:
    now = _get_now()
    _cleanup_memory(now)
    data = _memory_store.get(session_id)
    if data is None:
        history = ChatMessageHistory()
    else:
        history = data["memory"]  # type: ignore[assignment]
    _memory_store[session_id] = {"memory": history, "last_access": now}
    return history


def build_prompt(
    query: str,
    docs: List[object],
    strategy_context: str = "",
    memory: ChatMessageHistory | None = None,
) -> str:
    """Compose the full prompt for the LLM."""
    context = "\n\n".join(getattr(doc, "page_content", str(doc)) for doc in docs)

    history_lines: List[str] = []
    if memory:
        for msg in memory.messages:
            if isinstance(msg, HumanMessage):
                history_lines.append(f"User: {msg.content}")
            elif isinstance(msg, AIMessage):
                history_lines.append(f"Assistant: {msg.content}")
    history = "\n".join(history_lines)

    strategy_block = (
        f"\nStrategy Context:\n{strategy_context.strip()}\n" if strategy_context else ""
    )

    prompt = (
        "You are a friendly educational guide with knowledge of portfolio optimization. "
        "Provide clear, accessible explanations and simple examples when helpful. "
        "All responses are for learning purposes only and are not financial advice.\n"
        "Answer user questions plainly. Avoid saying \"based on the context\" — just answer naturally. "
        "Only use the context if it helps.\n\n"
        f"{history}{strategy_block}\n"
        f"Context:\n{context}\n\n"
        f"User: {query}\nAssistant:"
    )
    return prompt


def answer_question(query: str, session_id: str = "global") -> str:
    """Main QA pipeline used by the chatbot."""
    # Parse strategy hints from the query
    metrics = parse_metrics(query)
    strategy_context = ""
    if "sharpe_ratio" in metrics:
        strategy_context = get_prompt_for_strategy("max_sharpe")
    elif "sortino_ratio" in metrics:
        strategy_context = get_prompt_for_strategy("sortino")
    elif "alpha" in metrics or "beta" in metrics:
        strategy_context = get_prompt_for_strategy("black_litterman")
    elif "volatility" in metrics and not (
        "sharpe_ratio" in metrics or "sortino_ratio" in metrics
    ):
        strategy_context = get_prompt_for_strategy("risk_parity")
    elif "expected_return" in metrics and "volatility" in metrics:
        strategy_context = get_prompt_for_strategy("mean_variance")
    elif "efficient_frontier_position" in metrics:
        strategy_context = get_prompt_for_strategy("efficient_frontier")
    elif "cvar" in query.lower() or "value at risk" in query.lower():
        strategy_context = get_prompt_for_strategy("cvar")
    elif "diversification" in query.lower() or "diversification ratio" in query.lower():
        strategy_context = get_prompt_for_strategy("diversification_ratio")
    elif "minimum variance" in query.lower() or "min variance" in query.lower():
        strategy_context = get_prompt_for_strategy("min_variance")

    memory = _get_memory(session_id)
    docs = retrieve(query)
    prompt = build_prompt(query, docs, strategy_context, memory)
    response = call_ollama(prompt)
    memory.add_user_message(query)
    memory.add_ai_message(response)
    return response

