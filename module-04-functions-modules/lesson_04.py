"""Lesson 4.1-4.4: functions, defaults, imports."""
import math, datetime
def greet(name, role="builder"):
    return f"Hello {name}, {role}."
def area(radius):
    return math.pi * radius ** 2
print(greet("Emmanuel"))
print(greet("Belka", "wrestler"))
print(round(area(3), 2), datetime.date.today())
