import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Golden values for the access.log baked into the environment image:
#   total_requests: 6 non-empty request lines
#   unique_ips:     192.168.0.1, 192.168.0.2, 10.0.0.5  -> 3 distinct clients
#   top_path:       /index.html (3 hits) > /about.html (2) > /api/login (1)
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def load_report():
    with REPORT.open() as f:
        return json.load(f)


def test_report_file_exists():
    """Success criterion 1: a file exists at /app/report.json."""
    assert REPORT.exists(), "no /app/report.json found"
    assert REPORT.stat().st_size > 0, "report.json is empty"


def test_report_is_valid_json_object():
    """Success criterion 2: contents are valid JSON describing a single object."""
    data = load_report()
    assert isinstance(data, dict), "report.json is not a JSON object"


def test_total_requests():
    """Success criterion 3: total_requests equals the number of non-empty request lines."""
    data = load_report()
    assert data.get("total_requests") == EXPECTED_TOTAL_REQUESTS, (
        f"total_requests: expected {EXPECTED_TOTAL_REQUESTS}, got {data.get('total_requests')!r}"
    )


def test_unique_ips():
    """Success criterion 4: unique_ips equals the number of distinct client IP addresses."""
    data = load_report()
    assert data.get("unique_ips") == EXPECTED_UNIQUE_IPS, (
        f"unique_ips: expected {EXPECTED_UNIQUE_IPS}, got {data.get('unique_ips')!r}"
    )


def test_top_path():
    """Success criterion 5: top_path equals the most frequently requested path."""
    data = load_report()
    assert data.get("top_path") == EXPECTED_TOP_PATH, (
        f"top_path: expected {EXPECTED_TOP_PATH!r}, got {data.get('top_path')!r}"
    )
