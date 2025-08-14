import axios from "axios";

const engineApi = axios.create({
  baseURL: import.meta.env.VITE_ENGINE_URL
});

export async function uploadCSV(file) {
  const formData = new FormData();
  formData.append("action", "upload_csv");
  formData.append("file", file);
  return engineApi.post("/", formData, {
    headers: { "Content-Type": "multipart/form-data" }
  });
}

export async function runOptimization({ strategy, params }) {
  return engineApi.post("/", {
    action: "run_optimization",
    payload: { strategy, params }
  });
}

export async function getGraphData() {
  return engineApi.post("/", {
    action: "get_graph_data",
    payload: {}
  });
}

export async function chatSend(message) {
  const base = import.meta.env.VITE_CHATBOT_URL || "";
  return axios.post(`${base}/AI_chabot`, { message });
}
