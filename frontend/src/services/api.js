import axios from "axios";

// Default to local engine when VITE_ENGINE_URL is not provided so
// sample uploads work during development without extra config.
const engineApi = axios.create({
  baseURL: import.meta.env.VITE_ENGINE_URL || "http://localhost:5000"
});

export async function uploadCSV(file) {
  const formData = new FormData();
  formData.append("file", file);
    // Allow axios to automatically set multipart boundaries.
  // Manually setting the Content-Type omits the boundary and
  // leads the server to reject the file upload.
  return engineApi.post("/normalize", formData);
}

export async function runOptimization(payload) {
  return engineApi.post("/optimize", payload);
}

export async function chatSend(message, sessionId) {
  const base = import.meta.env.VITE_CHATBOT_URL || "";
  return axios.post(`${base}/chat`, { message, session_id: sessionId });
}

// Interact with canonical quiz route
export async function submitQuiz(payload) {
  return engineApi.post("/quiz", payload);
}

export async function fetchQuizQuestions() {
  const res = await engineApi.get("/quiz");
  return res.data?.questions || [];
}
