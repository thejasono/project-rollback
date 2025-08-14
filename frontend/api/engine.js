import axios from "axios";
const ENGINE_BASE = import.meta.env.VITE_ENGINE_URL; // e.g. http://localhost:5000

export async function normalize(file) {
  const form = new FormData();
  form.append("file", file);
  return axios.post(`${ENGINE_BASE}/normalize`, form, {
    headers: {"Content-Type": "multipart/form-data"}
  });
}

export async function optimize(normalizedPath, method, params = {}) {
  return axios.post(`${ENGINE_BASE}/optimize`, {
    normalized_csv_path: normalizedPath,
    method,
    params
  });
}
