"""Lesson 1.3-1.5: first program, variables, types, input/output."""
name = "Builder"          # str
lessons_done = 1          # int
hours = 0.5               # float
is_learning = True        # bool
print(f"Hello, {name}!")
print(type(name), type(lessons_done), type(hours), type(is_learning))
city = input("What city are you building from? ")
print(f"{name} is building from {city}. Lesson 1 complete.")
