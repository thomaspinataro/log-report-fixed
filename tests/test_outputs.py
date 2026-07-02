import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")
REQUEST_PATTERN = re.compile(r'"[A-Z]+\s+(\S+)\s+HTTP/[^"]+"')


def expected_summary() -> dict[str, object]:
    total_requests = 0
    ips: set[str] = set()
    path_counts: Counter[str] = Counter()

    for raw_line in LOG_PATH.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            continue

        total_requests += 1
        parts = line.split()
        if parts:
            ips.add(parts[0])

        match = REQUEST_PATTERN.search(line)
        if match:
            path_counts[match.group(1)] += 1

    if path_counts:
        max_count = max(path_counts.values())
        top_path = min(path for path, count in path_counts.items() if count == max_count)
    else:
        top_path = ""

    return {
        "total_requests": total_requests,
        "unique_ips": len(ips),
        "top_path": top_path,
    }


def load_report() -> dict[str, object]:
    assert REPORT_PATH.exists(), "Success criterion 1 failed: /app/report.json was not created"
    try:
        data = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError(f"Success criterion 1 failed: /app/report.json is not valid JSON: {exc}") from exc
    assert isinstance(data, dict), "Success criterion 1 failed: /app/report.json must contain a JSON object"
    return data


def test_success_criterion_1_report_is_valid_json_object():
    """Verifies success criterion 1: /app/report.json exists and contains a valid JSON object."""
    load_report()


def test_success_criterion_2_total_requests_matches_access_log():
    """Verifies success criterion 2: total_requests counts all non-empty log records."""
    report = load_report()
    expected = expected_summary()
    assert report.get("total_requests") == expected["total_requests"]
    assert isinstance(report.get("total_requests"), int), "total_requests must be an integer"


def test_success_criterion_3_unique_ips_matches_access_log():
    """Verifies success criterion 3: unique_ips counts distinct first-field client IP addresses."""
    report = load_report()
    expected = expected_summary()
    assert report.get("unique_ips") == expected["unique_ips"]
    assert isinstance(report.get("unique_ips"), int), "unique_ips must be an integer"


def test_success_criterion_4_top_path_matches_access_log():
    """Verifies success criterion 4: top_path is the most-requested path with lexicographic tie-break."""
    report = load_report()
    expected = expected_summary()
    assert report.get("top_path") == expected["top_path"]
    assert isinstance(report.get("top_path"), str), "top_path must be a string"
