"""Lesson 2.1-2.5: decisions and loops."""
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "Keep building"
print("Grade:", grade)
for day in range(1, 6):
    if day == 3:
        continue          # skip day 3
    print(f"Build day {day}")
count = 0
while count < 3:
    print("Loop", count)
    count += 1
