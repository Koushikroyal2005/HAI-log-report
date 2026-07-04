import json
from pathlib import Path


def load_report():
    report_path = Path("/app/report.json")
    assert report_path.exists(), "no report.json found"
    assert report_path.stat().st_size > 0, "report.json is empty"
    return json.loads(report_path.read_text())


def test_report_file_written():
    """Write a valid JSON report to /app/report.json."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_schema():
    """Report contains total_requests, unique_ips, and top_path with expected types."""
    report = load_report()
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}
    assert isinstance(report["total_requests"], int), "total_requests must be an integer"
    assert isinstance(report["unique_ips"], int), "unique_ips must be an integer"
    assert isinstance(report["top_path"], str), "top_path must be a string"


def test_report_values():
    """Report values must match /app/access.log."""
    report = load_report()
    assert report["total_requests"] == 6, "incorrect total_requests"
    assert report["unique_ips"] == 3, "incorrect unique_ips"
    assert report["top_path"] == "/index.html", "incorrect top_path"
