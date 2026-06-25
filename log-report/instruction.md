# Access Log Report

An Apache-style access log is available at `/app/access.log` in your working
directory. Parse it and write a small JSON summary report to `/app/report.json`.

## What to do

Read `/app/access.log` and write `/app/report.json`. The file must be a single
JSON object containing exactly these three fields:

- `total_requests` (integer): the number of non-empty lines in the log. A line
  is non-empty if it contains any non-whitespace character; blank lines are not
  counted.
- `unique_ips` (integer): the number of distinct client IP addresses. The client
  IP of a line is its first whitespace-separated field.
- `top_path` (string): the request path that appears most often across all
  non-empty lines. The path is the second whitespace-separated token inside the
  double-quoted request line — for `"GET /index.html HTTP/1.1"` the path is
  `/index.html`. (In this log one path is strictly more frequent than any
  other, so the most frequent path is unambiguous.)

Example shape (values are illustrative, not the answer):

```json
{"total_requests": 42, "unique_ips": 7, "top_path": "/index.html"}
```

## Success criteria

1. A non-empty file exists at `/app/report.json`.
2. Its contents parse as valid JSON and are a single JSON object.
3. `total_requests` equals the number of non-empty lines in the log.
4. `unique_ips` equals the number of distinct client IP addresses (the first
   whitespace-separated field of each non-empty line).
5. `top_path` equals the request path that appears most often across all
   non-empty lines.
