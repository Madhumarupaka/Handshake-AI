
import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")


def expected():
    paths = Counter()
    ips = set()
    total = 0

    with LOG.open() as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            total += 1
            ips.add(line.split()[0])

            m = re.search(
                r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ',
                line,
            )

            if m:
                paths[m.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def load():
    assert REPORT.exists(), "report.json not found"
    with REPORT.open() as f:
        return json.load(f)


def test_total_requests():
    """Success criterion: report.json contains the correct total_requests."""
    assert load()["total_requests"] == expected()["total_requests"]


def test_unique_ips():
    """Success criterion: report.json contains the correct unique_ips."""
    assert load()["unique_ips"] == expected()["unique_ips"]


def test_top_path():
    """Success criterion: report.json contains the correct top_path."""
    assert load()["top_path"] == expected()["top_path"]