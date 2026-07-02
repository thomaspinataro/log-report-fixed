There is an Apache-style access log at `/app/access.log`. Read it and create `/app/report.json` as a valid JSON object.

Success criteria:

1. `/app/report.json` exists and contains only valid JSON.
2. The JSON object includes `total_requests`, an integer count of all non-empty log records.
3. The JSON object includes `unique_ips`, an integer count of distinct client IP addresses, using the first whitespace-delimited field on each log record as the client IP.
4. The JSON object includes `top_path`, a string containing the request path that appears most often in the quoted HTTP request portion of the log. Ignore the HTTP method and protocol version. If more than one path is tied for most requests, choose the lexicographically smallest tied path.

Do not modify `/app/access.log`.
