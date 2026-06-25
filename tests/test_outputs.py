import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report() -> dict:
    assert REPORT_PATH.exists(), "report.json not found at /app/report.json"
    return json.loads(REPORT_PATH.read_text())


def test_success_criterion_1_report_path_and_keys():
    """Verifies instruction.md success criterion 1: /app/report.json exists with exactly total_requests, unique_ips, and top_path."""
    report = load_report()
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_success_criterion_2_total_requests():
    """Verifies instruction.md success criterion 2: total_requests equals the number of non-empty log lines."""
    report = load_report()
    assert report["total_requests"] == 6


def test_success_criterion_3_unique_ips():
    """Verifies instruction.md success criterion 3: unique_ips equals the number of distinct client IP addresses."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_success_criterion_4_top_path():
    """Verifies instruction.md success criterion 4: top_path is the most frequent request path."""
    report = load_report()
    assert report["top_path"] == "/index.html"
