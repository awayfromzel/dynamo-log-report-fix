import json
from pathlib import Path


def load_report():
    path = Path("/app/report.json")
    assert path.exists(), "report.json not found"

    with path.open() as f:
        return json.load(f)


def test_output_file_exists():
    """Success criterion 1: report.json exists and contains valid JSON."""
    load_report()


def test_report_fields():
    """Success criterion 2: report contains the required fields."""
    report = load_report()

    assert "total_requests" in report
    assert "unique_ips" in report
    assert "top_path" in report


def test_report_values():
    """Success criterion 3: report values are correct."""
    report = load_report()

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"