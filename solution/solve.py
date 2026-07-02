import json
import re
from collections import Counter
from pathlib import Path

log_path = Path("/app/access.log")
report_path = Path("/app/report.json")

path_counts: Counter[str] = Counter()
ips: set[str] = set()
total_requests = 0
request_pattern = re.compile(r'"[A-Z]+\s+(\S+)\s+HTTP/[^"]+"')

for raw_line in log_path.read_text(encoding="utf-8").splitlines():
    line = raw_line.strip()
    if not line:
        continue

    total_requests += 1
    parts = line.split()
    if parts:
        ips.add(parts[0])

    match = request_pattern.search(line)
    if match:
        path_counts[match.group(1)] += 1

if path_counts:
    max_count = max(path_counts.values())
    top_path = min(path for path, count in path_counts.items() if count == max_count)
else:
    top_path = ""

report_path.write_text(
    json.dumps(
        {
            "total_requests": total_requests,
            "unique_ips": len(ips),
            "top_path": top_path,
        },
        sort_keys=True,
    ) + "\n",
    encoding="utf-8",
)
