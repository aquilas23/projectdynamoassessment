There is an Apache-style access log at `/app/access.log`. Analyze the traffic and write a JSON summary report.

## Success criteria

1. Create `/app/report.json` containing a JSON object with exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
2. Set `total_requests` to the number of non-empty log lines in `/app/access.log`.
3. Set `unique_ips` to the number of distinct client IP addresses in the log.
4. Set `top_path` to the request path that appears most often (use the path from the HTTP request line, e.g. `/index.html`).
