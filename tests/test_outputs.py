"""Verifier tests for log-report. Each test maps to one success criterion in instruction.md."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

OUTPUT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")
REQUIRED_KEYS = {"total_requests", "unique_ips", "top_path"}


def parse_access_log(path: Path) -> tuple[int, int, str]:
    paths: Counter[str] = Counter()
    ips: set[str] = set()
    total = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if match:
            paths[match.group(1)] += 1
    top_path = paths.most_common(1)[0][0]
    return total, len(ips), top_path


def load_agent_json() -> dict:
    assert OUTPUT_PATH.is_file(), f"Expected output file missing: {OUTPUT_PATH}"
    return json.loads(OUTPUT_PATH.read_text(encoding="utf-8"))


def test_report_exists_and_valid_json():
    """Success criterion 1: /app/report.json exists and is valid JSON."""
    assert OUTPUT_PATH.is_file()
    load_agent_json()


def test_report_has_exact_required_keys():
    """Success criterion 2: JSON contains exactly total_requests, unique_ips, and top_path."""
    actual = load_agent_json()
    assert set(actual.keys()) == REQUIRED_KEYS


def test_total_requests_matches_log():
    """Success criterion 3: total_requests equals non-empty lines in /app/access.log."""
    actual = load_agent_json()
    expected_total, _, _ = parse_access_log(LOG_PATH)
    assert actual["total_requests"] == expected_total


def test_unique_ips_matches_log():
    """Success criterion 4: unique_ips equals distinct client IPs in /app/access.log."""
    actual = load_agent_json()
    _, expected_ips, _ = parse_access_log(LOG_PATH)
    assert actual["unique_ips"] == expected_ips


def test_top_path_matches_log():
    """Success criterion 5: top_path equals the most frequently requested path."""
    actual = load_agent_json()
    _, _, expected_top = parse_access_log(LOG_PATH)
    assert actual["top_path"] == expected_top
