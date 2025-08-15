import { useState } from "react";
import { uploadCSV } from "../services/api.js";

export default function CsvUpload({ onUploaded }) {
  const [file, setFile] = useState(null);
  const [message, setMessage] = useState("");
  const [paths, setPaths] = useState([]);
  const [selected, setSelected] = useState("");

  async function handleSubmit(e) {
    e.preventDefault();
    if (!file) return;
    try {
      await uploadCSV(file);
      const res = await uploadCSV(file);
      setMessage("Upload successful.");
      if (onUploaded) onUploaded();
      const returned = res.data.normalized_csv_path;
      if (Array.isArray(returned)) {
        setPaths(returned);
        const first = returned[0] || "";
        setSelected(first);
        if (onUploaded && first) onUploaded(first);
      } else {
        setPaths([]);
        setSelected(returned);
        if (onUploaded) onUploaded(returned);
      }
    } catch {
      setMessage("Upload failed.");
    }
  }

  function handleSelect(e) {
    const value = e.target.value;
    setSelected(value);
    if (onUploaded) onUploaded(value);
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
      {paths.length > 1 && (
        <div className="mt-3">
          <label className="form-label">Select file to optimize:</label>
          <select
            className="form-select"
            value={selected}
            onChange={handleSelect}
          >
            {paths.map((p) => (
              <option key={p} value={p}>
                {p.split("/").pop()}
              </option>
            ))}
          </select>
        </div>
      )}
    </form>
  );
}