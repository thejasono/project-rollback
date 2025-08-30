"""/evaluation/export route implementation."""

from __future__ import annotations

from flask import Blueprint, Response, jsonify, request

from . import storage
from .analytics import compute_metrics, group_pairs, pairs_to_list

bp = Blueprint("evaluation_export", __name__)


@bp.route("/evaluation/export", methods=["GET"])
def evaluation_export() -> Response:
    fmt = (request.args.get("format", "json") or "json").lower()
    filter_attention = request.args.get("filter_attention", "all") == "passed"
    by = request.args.get("by", "overall")
    verbose = request.args.get("verbose", "false").lower() == "true"

    results = storage.load_results()
    pairs_by_tool = group_pairs(results)

    if fmt == "csv":
        if storage.DEFAULT_CSV_PATH.exists():
            data = storage.DEFAULT_CSV_PATH.read_text(encoding="utf-8")
        else:
            data = ""
        return Response(data, mimetype="text/csv")

    response: dict = {}
    if by in ("overall", "both"):
        overall_pairs = [p for pairs in pairs_by_tool.values() for p in pairs]
        response["overall"] = compute_metrics(overall_pairs, filter_attention)
    if by in ("tool", "both"):
        response["by_tool"] = {
            tool: compute_metrics(pairs, filter_attention)
            for tool, pairs in pairs_by_tool.items()
        }
    if verbose:
        response["pairs"] = pairs_to_list(pairs_by_tool, filter_attention)
    return jsonify(response)
