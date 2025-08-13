import OptimizerPanel from "./components/OptimizerPanel.jsx";
import ChatbotPanel from "./components/ChatbotPanel.jsx";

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
