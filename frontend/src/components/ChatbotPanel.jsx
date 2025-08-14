import { useState } from "react";
import { sendMessage } from "../../api/chatbot.js";

export default function ChatbotPanel() {
  const [input, setInput] = useState("");
  const [messages, setMessages] = useState([]);

  async function handleSend(e) {
    e.preventDefault();
    if (!input.trim()) return;

    const userMsg = { from: "user", text: input };
    setMessages((prev) => [...prev, userMsg]);

    try {
      const res = await sendMessage(input);
      setMessages((prev) => [...prev, { from: "bot", text: res.data.reply }]);
    } catch {
      setMessages((prev) => [
        ...prev,
        { from: "bot", text: "Error contacting chatbot." }
      ]);
    }
    setInput("");
  }

  return (
    <div className="my-4">
      <h2>Chatbot</h2>

      <div
        className="border p-2 mb-2"
        style={{ height: "200px", overflowY: "auto", background: "#fafafa" }}
      >
        {messages.map((m, i) => (
          <div key={i} className={m.from === "user" ? "text-end" : ""}>
            <span
              className={
                "d-inline-block px-2 py-1 rounded " +
                (m.from === "user" ? "bg-primary text-white" : "bg-light")
              }
              style={{ maxWidth: "80%" }}
            >
              {m.text}
            </span>
          </div>
        ))}
      </div>

      <form onSubmit={handleSend} className="d-flex">
        <input
          className="form-control me-2"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Type a message…"
        />
        <button className="btn btn-secondary">Send</button>
      </form>
    </div>
  );
}
