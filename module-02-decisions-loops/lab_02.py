"""Lab 2a: Number guessing game."""
import random
secret = random.randint(1, 20)
tries = 0
while True:
    guess = int(input("Guess 1-20: "))
    tries += 1
    if guess == secret:
        print(f"Correct in {tries} tries!")
        break
    print("Too low" if guess < secret else "Too high")
