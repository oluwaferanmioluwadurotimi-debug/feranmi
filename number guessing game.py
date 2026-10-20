import random

number = random.randint(1, 50)
attempts = 0

print(" Welcome to the Number Guessing Game!", "\n")
print("I'm thinking of a number between 1 and 50.")

while True:
    guess = int(input("Enter your guess: "))

    if guess < 1 or guess > 50:
        print("please enter a number between 1 and 50")
        continue

    attempts += 1

    if guess < number:
        print("Too low! Try again.")

    elif guess > number:
        print("Too high! Try again.")

    else:
        print(f" correct! You got it in {attempts} attempts.")
        break