"""Lab 5: CSV in, JSON report card out. Run lesson first to create students.csv."""
import csv, json
try:
    rows = list(csv.DictReader(open("students.csv")))
except FileNotFoundError:
    print("Run lesson_05_files.py first."); raise SystemExit
for r in rows:
    r["grade"] = "A" if int(r["score"]) >= 90 else "B"
json.dump(rows, open("report_card.json", "w"), indent=2)
print("Wrote report_card.json")
