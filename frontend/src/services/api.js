import axios from "axios";

// Determine a sensible default API base URL.  When developing locally the
// frontend typically runs on a different port than the backend, so we retain
// the original `http://localhost:5000` default.  In all other environments we
// fall back to the current origin so deployments work without additional
// configuration.
const isLocalhost =
  typeof window !== "undefined" &&
  /^(localhost|127\.0\.0\.1)$/i.test(window.location.hostname);

const defaultBase = isLocalhost ? "http://localhost:5000" : window.location.origin;

const engineApi = axios.create({
  baseURL: import.meta.env.VITE_ENGINE_URL || defaultBase,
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
