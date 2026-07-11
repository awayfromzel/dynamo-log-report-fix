Parse the Apache-style access log located at `/app/access.log` and generate a JSON report at `/app/report.json`.

Success criteria:

1. Write a valid JSON file to `/app/report.json`.

2. The JSON object must contain the following fields:
   - `total_requests`
   - `unique_ips`
   - `top_path`

3. The values in the report must correctly summarize the provided access log:
   - `total_requests` is the total number of requests.
   - `unique_ips` is the number of distinct client IP addresses.
   - `top_path` is the most frequently requested request path.