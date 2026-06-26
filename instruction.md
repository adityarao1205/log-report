An Apache-style access log is at `/app/access.log`. Parse it and write a JSON summary to `/app/report.json`.

The report must be a JSON object with exactly these keys: `total_requests` (integer), `unique_ips` (integer), and `top_path` (string). `total_requests` is the number of non-empty log lines. `unique_ips` is the count of distinct client IP addresses (the first field on each line). `top_path` is the request path that appears most often (extract the path from the quoted request, e.g. `GET /index.html` → `/index.html`); if there is a tie, any of the tied paths is acceptable.

Success criteria:
1. `/app/report.json` exists and is valid JSON.
2. The JSON object contains exactly the keys `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` equals the number of non-empty lines in `/app/access.log`.
4. `unique_ips` equals the number of distinct client IPs in `/app/access.log`.
5. `top_path` equals the most frequently requested path in `/app/access.log`.
