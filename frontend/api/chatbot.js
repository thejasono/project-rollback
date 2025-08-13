import axios from "axios";
const CHATBOT_BASE = import.meta.env.VITE_CHATBOT_URL; // e.g. http://localhost:8000

export async function sendMessage(text) {
  return axios.post(`${CHATBOT_BASE}/chat`, { message: text });
}
