
# Task

An Apache-style access log is available at `/app/access.log`.

Analyze the log and generate a JSON report.

## Input

- `/app/access.log`

## Output

Write `/app/report.json`.

The report must be valid JSON and contain exactly these fields:

- `total_requests` – total number of non-empty log entries.
- `unique_ips` – number of distinct client IP addresses.
- `top_path` – the request path that appears most frequently in the log.

No additional output files are required.