from retrieve import retrieve
from ollama_chat import call_ollama
from metric_parser import parse_metrics
from strategy_prompts import get_prompt_for_strategy
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain.schema import HumanMessage, AIMessage
import os
import time

# Structured conversational memory using LangChain
# This stores messages as alternating User ↔ Assistant turns
memory = ChatMessageHistory()
try:  # pragma: no cover - optional dependency
    from retrieve import retrieve  # type: ignore
except Exception:  # fallback when heavy deps missing
    retrieve = lambda query: []

def build_prompt(query, docs, strategy_context=""):
try:  # pragma: no cover - optional dependency
    from ollama_chat import call_ollama  # type: ignore
except Exception:  # fallback stub
    def call_ollama(prompt: str) -> str:
        return ""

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
        memory = ChatMessageHistory()
    else:
        memory = data["memory"]
    _memory_store[session_id] = {"memory": memory, "last_access": now}
    return memory

def build_prompt(query, docs, strategy_context="", memory=None):
    """
    Constructs a full prompt for the LLM including:
    - Prior conversation turns (from memory)
    - Strategy explanation (if one was detected)
    - Context retrieved from vectorstore (FAISS)
    - Explicit tone and role instructions
    """

    # Combine retrieved document chunks into a single block
    context = "\n\n".join([doc.page_content for doc in docs])

    # Format memory history into readable dialogue
    history = "\n".join([
        f"User: {msg.content}" if msg.type == "human" else f"Assistant: {msg.content}"
        for msg in memory.messages
    ])
    history = "\n".join(
        [
            f"User: {msg.content}" if msg.type == "human" else f"Assistant: {msg.content}"
            for msg in (memory.messages if memory else [])
        ]
    )

    # Optional: Add strategy explanation block
    strategy_block = f"\nStrategy Context:\n{strategy_context.strip()}\n" if strategy_context else ""

    # Full prompt assembly
    prompt = f"""You are a helpful and professional financial assistant with expertise in portfolio optimization.
Answer user questions clearly and directly. Avoid saying "based on the context" — just answer naturally.
Only use the context if it helps.

{history}{strategy_block}

Context:
{context}

User: {query}
Assistant:"""
    return prompt

def answer_question(query):
def answer_question(query, session_id="global"):
    """
    Main QA pipeline:
    - Parses numerical metrics from user query
    - Infers strategy type and loads relevant template
    - Retrieves semantic context from vectorstore
    - Builds full prompt with memory and context
    - Sends prompt to LLM and stores conversation in memory
    """

    # Step 0: Extract financial metrics from user query
    metrics = parse_metrics(query)

    memory = _get_memory(session_id)

    # Step 1: Select appropriate strategy explanation
    strategy_context = ""
    if "sharpe_ratio" in metrics:
        strategy_context = get_prompt_for_strategy("max_sharpe")
    elif "sortino_ratio" in metrics:
        strategy_context = get_prompt_for_strategy("sortino")
    elif "alpha" in metrics or "beta" in metrics:
        strategy_context = get_prompt_for_strategy("black_litterman")
    elif "volatility" in metrics and not ("sharpe_ratio" in metrics or "sortino_ratio" in metrics):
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

    # Step 2: Retrieve relevant knowledge chunks from vectorstore
    docs = retrieve(query)

    # Step 3: Choose between fallback or enriched prompt
    total_context_length = sum(len(doc.page_content) for doc in docs)
    if total_context_length < 200:
        # No useful context retrieved — fallback prompt
        prompt = f"""You are a helpful financial assistant. Answer the user's question clearly and naturally.

User: {query}
Assistant:"""
    else:
        # Construct full prompt with memory, strategy, and context
        prompt = build_prompt(query, docs, strategy_context)
        prompt = build_prompt(query, docs, strategy_context, memory)

    # Step 4: Get answer from local LLM (Mistral via Ollama or equivalent)
    response = call_ollama(prompt)

    # Step 5: Store this Q&A turn into structured memory
    memory.add_user_message(query)
    memory.add_ai_message(response)

    return response
'''

Optional CLI interface  for local testing
if __name__ == "__main__":
    # CLI loop — continue asking questions until user types 'exit'
    while True:
        query = input("\n❓ Ask a question (or type 'exit'): ")
        if query.lower() == "exit":
            break

        # Process the question and get a model-generated answer
        answer = answer_question(query)

        # Display result to user
        print(f"\n🧠 Answer: {answer}")
'''