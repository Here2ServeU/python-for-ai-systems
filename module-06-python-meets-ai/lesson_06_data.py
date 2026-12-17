"""Lesson 6.5: numbers, averages, why NumPy exists."""
scores = [95, 88, 72, 91, 84]
print("mean:", sum(scores) / len(scores))
print("max/min:", max(scores), min(scores))
# With NumPy later: import numpy as np; np.mean(scores) — same idea, much faster at scale.
