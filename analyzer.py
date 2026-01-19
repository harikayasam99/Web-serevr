import re

LOG_PATTERN = re.compile(
    r'(?P<ip>\S+) .*? "(?P<method>\S+) (?P<path>\S+) .*?" (?P<status>\d{3}) (?P<size>\d+|-)' 
)

def analyze_log_file(filepath):
    status_counts = {}
    total_requests = 0
    invalid_lines = 0
    server_errors = 0

    with open(filepath, "r", encoding="utf-8", errors="ignore") as file:
        for line in file:
            match = LOG_PATTERN.search(line)

            if not match:
                invalid_lines += 1
                continue

            status = int(match.group("status"))
            total_requests += 1

            status_counts[status] = status_counts.get(status, 0) + 1

            if status >= 500:
                server_errors += 1

    return {
        "total_requests": total_requests,
        "status_counts": status_counts,
        "server_errors": server_errors,
        "invalid_lines": invalid_lines
    }
