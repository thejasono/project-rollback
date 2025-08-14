import OptimizerPanel from "./components/OptimizerPanel.js";
import ChatbotPanel from "./components/ChatbotPanel.js";

export default function App() {
  return (
    <div className="container my-4">
      <h1>Portfolio Dashboard</h1>
      <OptimizerPanel />
      <hr />
      <ChatbotPanel />
    </div>
  );
}
