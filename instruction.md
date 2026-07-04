Read the access log at /app/access.log and produce a JSON report at /app/report.json.
The report must summarize the log traffic with these fields:
- total_requests: total number of requests in the log
- unique_ips: number of distinct client IP addresses
- top_path: the most frequently requested URL path

Success criteria:
1. Write a valid JSON file to /app/report.json.
2. The JSON must contain integer values for total_requests and unique_ips, and a string value for top_path.
3. total_requests, unique_ips, and top_path must match the contents of /app/access.log.
