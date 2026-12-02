# Create a game where the computer picks a random number between 1 and 100. The user has 10 attempts to guess it. After each guess, the computer tells the user if the actual number is “Higher” or “Lower.”

import random

def guessing_game():
    secret_number = random.randint(1, 100)
    attempts = 10

    print("Welcome to the Number Guessing Game!")
    print("Guess a number between 1 and 100.")
    print("You have 10 attempts.")

    for attempt in range(1, attempts + 1):
        guess = int(input(f"\nAttempt {attempt}: Enter your guess: "))

        if guess == secret_number:
            print("Congratulations! You guessed the correct number.")
            print("Attempts used:", attempt)
            return
        elif guess < secret_number:
            print("Higher! Try a bigger number.")
        else:
            print("Lower! Try a smaller number.")

    print("\nGame Over! You have used all 10 attempts.")
    print("The correct number was:", secret_number)


guessing_game()
