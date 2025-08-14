import axios from "axios";
// Base URL for the optional chatbot service
// Falls back to a relative path if VITE_CHATBOT_URL is unset
const CHATBOT_BASE = `${import.meta.env.VITE_CHATBOT_URL || ''}/AI_chabot`;

export async function sendMessage(text) {
  return axios.post(`${CHATBOT_BASE}/chat`, { message: text });
}
