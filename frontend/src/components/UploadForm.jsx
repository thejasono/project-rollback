import { useState } from "react";
import { uploadCSV } from "../services/api.js";
import SampleDataModal from "./SampleDataModal.jsx";

// Paths to bundled sample data. `SAMPLE_RAW_PATH` is the unnormalized
// portfolio used for upload, while `SAMPLE_NORMALIZED_PATH` previews the
// normalized file learners will ultimately work with.
const SAMPLE_RAW_PATH = `${import.meta.env.BASE_URL}data/mock_portfolio.csv`;
const SAMPLE_NORMALIZED_PATH = `${import.meta.env.BASE_URL}data/normalized_mock_portfolio.csv`;

export default function UploadForm({ onUploaded }) {
  const [message, setMessage] = useState("");
  const [showModal, setShowModal] = useState(false);
  const [rows, setRows] = useState([]);

  async function fetchSampleText(path) {
    const res = await fetch(path);
    if (!res.ok) throw new Error("Failed to fetch sample");
    return await res.text();
  }

  async function handleUpload() {
    try {
      const text = await fetchSampleText(SAMPLE_RAW_PATH);
      const blob = new Blob([text], { type: "text/csv" });
      const file = new File([blob], "mock_portfolio.csv", {
        type: "text/csv",
      });
      const res = await uploadCSV(file);
      const returned = res.data.normalized_csv_path;
      const first = Array.isArray(returned) ? returned[0] : returned;
      setMessage("Sample CSV uploaded successfully.");
      if (onUploaded && first) onUploaded(first);
    } catch (err) {
      console.error(err);
      setMessage("Sample CSV upload failed.");
    }
  }

  async function handleViewSample() {
    try {
      const text = await fetchSampleText(SAMPLE_NORMALIZED_PATH);
      const lines = text.trim().split(/\r?\n/).slice(0, 6);
      const parsed = lines.map((line) => line.split(","));
      setRows(parsed);
      setShowModal(true);
    } catch (err) {
      console.error(err);
    }
  }

  return (
    <div className="my-3">
      <button type="button" className="btn btn-primary me-2" onClick={handleUpload}>
        Upload Sample CSV
      </button>
      <button
        type="button"
        className="btn btn-outline-secondary"
        onClick={handleViewSample}
      >
        View Sample Data
      </button>
      {message && <div className="mt-2">{message}</div>}
      <SampleDataModal
        show={showModal}
        onClose={() => setShowModal(false)}
        rows={rows}
      />
    </div>
  );
}
