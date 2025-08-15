import { useState } from "react";
import { uploadCSV } from "../services/api.js";

export default function CsvUpload({ onUploaded }) {
  const [file, setFile] = useState(null);
  const [message, setMessage] = useState("");

  async function handleSubmit(e) {
    e.preventDefault();
    if (!file) return;
    try {
      const res = await uploadCSV(file);
      setMessage("Upload successful.");
      if (onUploaded) onUploaded(res.data.normalized_csv_path);
    } catch {
      setMessage("Upload failed.");
    }
  }

  return (
    <form onSubmit={handleSubmit} className="my-3">
      <div className="mb-3">
        <input
          type="file"
          className="form-control"
          onChange={(e) => setFile(e.target.files[0] ?? null)}
        />
        {file && <div className="form-text">Selected: {file.name}</div>}
      </div>
      <button type="submit" className="btn btn-primary" disabled={!file}>
        Upload
      </button>
      {message && <div className="mt-2">{message}</div>}
    </form>
  );
}
