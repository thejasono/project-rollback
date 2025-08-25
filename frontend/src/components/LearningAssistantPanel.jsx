import { useState, useEffect, useRef } from "react";
import { chatSend } from "../services/api.js";

export default function LearningAssistantPanel() {
  const [input, setInput] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const endRef = useRef(null);
  const sessionIdRef = useRef(crypto.randomUUID());

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  async function handleSend(e) {
    e.preventDefault();
    if (!input.trim()) return;

    const userMsg = { role: "user", content: input };
    setMessages((prev) => [...prev, userMsg]);
    setInput("");
    setError(null);
    setLoading(true);

    try {
      const res = await chatSend(input, sessionIdRef.current);
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: res.data.reply },
      ]);
    } catch (err) {
      setError("Network error: " + (err.message || "Unable to reach server"));
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="my-4">
      <h2>Learning Assistant</h2>

      <div
        className="border p-2 mb-2"
        style={{ height: "200px", overflowY: "auto", background: "#fafafa" }}
      >
        {messages.map((m, i) => (
          <div key={i} className={m.role === "user" ? "text-end" : ""}>
            <span
              className={
                "d-inline-block px-2 py-1 rounded " +
                (m.role === "user" ? "bg-primary text-white" : "bg-light")
              }
              style={{ maxWidth: "80%" }}
            >
              {m.content}
            </span>
          </div>
        ))}
        <div ref={endRef} />
      </div>

      {error && (
        <div className="alert alert-danger" role="alert">
          {error}
        </div>
      )}

      <form onSubmit={handleSend} className="d-flex">
        <input
          className="form-control me-2"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask a question…"
        />
        <button className="btn btn-secondary" disabled={loading}>
          Send
        </button>
      </form>

      <p className="mt-2 small text-muted">
        Responses are for learning purposes only and are not financial advice.
      </p>
    </div>
  );
}
