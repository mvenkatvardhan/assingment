
import re
from collections import Counter

log_file = "logs/wisecow.log"

with open(log_file, "r") as file:
    logs = file.readlines()

total_logs = len(logs)

requests = []
errors = []
warnings = []

for line in logs:

    if re.search(r"GET|POST|PUT|DELETE", line):
        requests.append(line.strip())

    if re.search(r"ERROR|Exception|Failed", line, re.IGNORECASE):
        errors.append(line.strip())

    if re.search(r"WARN|WARNING", line, re.IGNORECASE):
        warnings.append(line.strip())

endpoints = []

for request in requests:
    match = re.search(r"(GET|POST|PUT|DELETE)\s+(\S+)", request)

    if match:
        endpoints.append(match.group(2))

endpoint_counts = Counter(endpoints)

print("====== WISECOW LOG ANALYZER ======")

print("Total log entries:", total_logs)
print("Total HTTP requests:", len(requests))
print("Total errors:", len(errors))
print("Total warnings:", len(warnings))

print("\nEndpoint statistics:")

for endpoint, count in endpoint_counts.items():
    print(endpoint, ":", count)

print("\nError details:")

for error in errors:
    print(error)

