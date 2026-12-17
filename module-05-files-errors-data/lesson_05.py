"""Lesson 5.1-5.4: files, CSV, JSON, errors."""
import csv, json
rows = [{"name": "Ada", "score": 95}, {"name": "Grace", "score": 88}]
with open("students.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["name", "score"]); w.writeheader(); w.writerows(rows)
with open("students.csv") as f:
    data = list(csv.DictReader(f))
report = {"count": len(data), "average": sum(int(r["score"]) for r in data) / len(data)}
json.dump(report, open("report.json", "w"), indent=2)
try:
    int("not a number")
except ValueError:
    print("Handled the error, program keeps running.")
print(report)
