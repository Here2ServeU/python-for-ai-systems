"""Lesson 3.1-3.5: lists, dicts, sets, strings, comprehensions."""
tools = ["linux", "python", "git"]
tools.append("docker")
student = {"name": "Emly", "course": "Python", "score": 92}
print(tools, student["name"])
print({1, 2, 2, 3})                       # set removes duplicates
squares = [n * n for n in range(6)]       # list comprehension
print(squares)
msg = "secure ai lower cost"
print(msg.title(), msg.split())
