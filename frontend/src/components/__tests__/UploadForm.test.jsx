import { render, screen, fireEvent, waitFor } from "@testing-library/react";
import UploadForm from "../UploadForm.jsx";
import { vi } from "vitest";
import { readFileSync } from "fs";

vi.mock("../../services/api.js", () => ({
  uploadCSV: vi.fn(() => Promise.resolve({ data: { normalized_csv_path: "path/to/normalized_mock_portfolio.csv" } }))
}));

const { uploadCSV } = await import("../../services/api.js");

describe("UploadForm", () => {
  beforeEach(() => {
    global.fetch = vi.fn();
  });

  afterEach(() => {
    vi.resetAllMocks();
  });

  it("uploads the normalized mock portfolio", async () => {
    const csv = readFileSync(
      "public/data/normalized_mock_portfolio.csv",
      "utf-8"
    );
    global.fetch.mockResolvedValueOnce({ ok: true, text: () => Promise.resolve(csv) });
    const onUploaded = vi.fn();
    render(<UploadForm onUploaded={onUploaded} />);
    fireEvent.click(screen.getByText(/Upload Sample CSV/i));
    await waitFor(() => expect(uploadCSV).toHaveBeenCalled());
    const fileArg = uploadCSV.mock.calls[0][0];
    expect(fileArg).toBeInstanceOf(File);
    expect(fileArg.name).toBe("normalized_mock_portfolio.csv");
    const expectedSize = new Blob([csv]).size;
    expect(fileArg.size).toBe(expectedSize);
    expect(global.fetch).toHaveBeenCalledWith(
      expect.stringContaining("normalized_mock_portfolio.csv")
    );
    expect(onUploaded).toHaveBeenCalledWith("path/to/normalized_mock_portfolio.csv");
    expect(
      screen.getByText(/Sample CSV uploaded successfully/i)
    ).toBeInTheDocument();
  });

  it("displays the full normalized sample data", async () => {
    const lines = ["col1,col2"].concat(Array.from({ length: 10 }, (_, i) => `${i + 1},${i + 2}`));
    const csv = lines.join("\n");
    global.fetch.mockResolvedValueOnce({ ok: true, text: () => Promise.resolve(csv) });
    render(<UploadForm />);
    fireEvent.click(screen.getByText(/View Sample Data/i));
    await screen.findByText(/Sample Data Preview/i);
    expect(screen.getAllByRole("row")).toHaveLength(lines.length);
    expect(screen.getByText("11")).toBeInTheDocument();
  });
});
