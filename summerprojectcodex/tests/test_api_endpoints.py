from pathlib import Path
import sys
import pytest

sys.path.append(str(Path(__file__).resolve().parents[1]))
from app import app
from normalization_api_handler import UPLOAD_FOLDER


def test_normalize_and_optimize_endpoints():
    client = app.test_client()

    # Upload mock portfolio for normalization
    data_dir = Path(__file__).resolve().parents[1] / "data"
    with open(data_dir / "mock_portfolio.csv", "rb") as f:
        data = {"file": (f, "mock_portfolio.csv")}
        resp = client.post("/normalize", data=data, content_type="multipart/form-data")
    assert resp.status_code == 200
    norm_resp = resp.get_json()
    assert norm_resp["status"] == "success"
    output_path =  norm_resp["normalized_csv_path"]
    assert Path(output_path).exists()

    # Optimize using the normalized path
    resp = client.post(
        "/optimize",
        json={"normalized_csv_path": output_path, "method": "max_sharpe"},
    )
    assert resp.status_code == 200
    opt_resp = resp.get_json()
    assert opt_resp["status"] == "success"
    assert opt_resp["weights"] == opt_resp["optimized_weights"]
    weights = opt_resp["weights"]
    assert pytest.approx(1.0, rel=1e-3) == sum(weights.values())

    # Request the efficient frontier with custom settings
    resp = client.post(
        "/optimize",
        json={
            "normalized_csv_path": output_path,
            "method": "efficient_frontier",
            "n_points": 3,
            "weight_constraints": {"min_weight": 0.0, "max_weight": 1.0},
            "shorting": False,
        },
    )
    assert resp.status_code == 200
    ef_resp = resp.get_json()
    assert ef_resp["status"] == "success"
    assert len(ef_resp.get("frontier", [])) == 3

    # Accept top-level weight bounds without wrapper
    resp = client.post(
        "/optimize",
        json={
            "normalized_csv_path": output_path,
            "method": "mvp",
            "min_weight": 0.0,
            "max_weight": 1.0,
            "shorting": False,
        },
    )
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "success"

    # Cleanup files created during test
    Path(output_path).unlink(missing_ok=True)
    Path("uploads/mock_portfolio.csv").unlink(missing_ok=True)


def test_optimize_rejects_path_traversal():
    client = app.test_client()
    resp = client.post(
        "/optimize",
        json={"normalized_csv_path": "../data/mock_portfolio.csv", "method": "max_sharpe"},
    )
    assert resp.status_code == 400


def test_normalize_removes_upload(tmp_path):
    client = app.test_client()
    data_dir = Path(__file__).resolve().parents[1] / "data"
    upload_name = "temp_upload.csv"
    with open(data_dir / "mock_portfolio.csv", "rb") as f:
        resp = client.post(
            "/normalize",
            data={"file": (f, upload_name)},
            content_type="multipart/form-data",
        )
    assert resp.status_code == 200
    assert not (Path(UPLOAD_FOLDER) / upload_name).exists()
