import json
from pathlib import Path

# Computed offline from environment/access.log.
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"

REPORT_PATH = Path("/app/report.json")


def test_report_exists():
    """Criterion 1: a JSON report is written to /app/report.json."""
    assert REPORT_PATH.exists(), "no report.json found"


def test_total_requests():
    """Criterion 2: total_requests matches the true request count."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("total_requests") == EXPECTED_TOTAL_REQUESTS, (
        f"expected {EXPECTED_TOTAL_REQUESTS} total_requests, got {data.get('total_requests')}"
    )


def test_unique_ips():
    """Criterion 3: unique_ips matches the true distinct-IP count."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("unique_ips") == EXPECTED_UNIQUE_IPS, (
        f"expected {EXPECTED_UNIQUE_IPS} unique_ips, got {data.get('unique_ips')}"
    )


def test_top_path():
    """Criterion 4: top_path matches the most frequently requested path."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("top_path") == EXPECTED_TOP_PATH, (
        f"expected top_path {EXPECTED_TOP_PATH!r}, got {data.get('top_path')!r}"
    )
