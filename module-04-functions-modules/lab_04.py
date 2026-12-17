"""Lab 4: helpers module + main program (two files)."""
def average(numbers):
    return sum(numbers) / len(numbers) if numbers else 0
def passed(score, mark=60):
    return score >= mark
