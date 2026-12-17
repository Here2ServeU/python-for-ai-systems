"""Lab 1: Builder's Welcome Card.
Ask name, city, and goal. Print a welcome card."""
name = input("Your name: ")
city = input("Your city: ")
goal = input("Your goal in AI: ")
print("=" * 40)
print(f"  WELCOME, {name.upper()}")
print(f"  Building from: {city}")
print(f"  Goal: {goal}")
print("  Secure AI. Lower cost.")
print("=" * 40)
