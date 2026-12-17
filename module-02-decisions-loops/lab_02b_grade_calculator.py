"""Lab 2b: Grade calculator over a class list."""
students = {"Ada": 95, "Grace": 88, "Linus": 72, "Emly": 91}
for name, score in students.items():
    grade = "A" if score >= 90 else "B" if score >= 80 else "C"
    print(name, score, grade)
print("Class average:", sum(students.values()) / len(students))
