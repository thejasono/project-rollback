import OptimizerPanel from "./components/OptimizerPanel.jsx";
import ChatbotPanel from "./components/ChatbotPanel.jsx";
import CsvUpload from "./components/CsvUpload.jsx";

export default function App() {
  function handleUploaded() {
    // placeholder callback for upload completion
  }

  return (
    <div className="container my-4">
      <h1>Portfolio Dashboard</h1>
      <CsvUpload onUploaded={handleUploaded} />
      <OptimizerPanel />
      <hr />
      <ChatbotPanel />
    </div>
  );
}
