"""Lab 4 main: import your own module."""
from lab_04 import average, passed
scores = [95, 88, 72, 91]
print("Average:", average(scores))
print("All passed:", all(passed(s) for s in scores))
