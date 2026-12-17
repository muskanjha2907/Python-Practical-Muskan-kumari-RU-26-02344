# Name: MUSKAN KUMARI | Roll No: RU-26-02344 | Unit: 4 | Question: 4.1
from collections import Counter
from datetime import datetime
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
log_path = os.path.join(base_dir, "server.log")
report_path = os.path.join(base_dir, "report.txt")
audit_path = os.path.join(base_dir, "audit.txt")

# 1. Generate sample server.log (20 lines)
sample_logs = [
    "2026-12-10 10:00:01 INFO Server started successfully",
    "2026-12-10 10:01:12 INFO User login successful",
    "2026-12-10 10:02:45 WARNING Disk usage reached 80 percent",
    "2026-12-10 10:03:10 ERROR Database connection failed",
    "2026-12-10 10:04:00 INFO Retrying database connection",
] * 4

with open(log_path, "w") as f:
    f.write("\n".join(sample_logs) + "\n")

# 2. Parse server.log
with open(log_path, "r") as f:
    content = f.read()
    lines = content.splitlines()

words = content.split()
severity_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
for line in lines:
    for level in severity_counts:
        if level in line:
            severity_counts[level] += 1

top_5_words = Counter(words).most_common(5)

# 3. Write formatted report.txt
report = (
    f"--- Server Log Analysis Report ---\n"
    f"Total Lines: {len(lines)}\n"
    f"Total Words: {len(words)}\n"
    f"Total Characters: {len(content)}\n"
    f"Severity Counts: {severity_counts}\n"
    f"Top 5 Frequent Words: {top_5_words}\n"
)
with open(report_path, "w") as f:
    f.write(report)

# 4. Append execution timestamp to audit.txt
with open(audit_path, "a") as f:
    f.write(f"Report generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

print(report)
print("Files generated: server.log, report.txt, audit.txt")