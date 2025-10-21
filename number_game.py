#!/usr/bin/env python3
"""
Number Guessing Game
A simple game where the player tries to guess a randomly generated number.
"""

import random
import sys


class NumberGuessingGame:
    """Main game class for the number guessing game."""

    def __init__(self, min_number=1, max_number=100, max_attempts=10):
        """
        Initialize the game.

        Args:
            min_number: Minimum number in the range
            max_number: Maximum number in the range
            max_attempts: Maximum number of attempts allowed
        """
        self.min_number = min_number
        self.max_number = max_number
        self.max_attempts = max_attempts
        self.secret_number = None
        self.attempts = 0
        self.guesses = []

    def start_new_game(self):
        """Start a new game by generating a random number."""
        self.secret_number = random.randint(self.min_number, self.max_number)
        self.attempts = 0
        self.guesses = []
        print(f"\n{'='*50}")
        print(f"🎮 Welcome to the Number Guessing Game! 🎮")
        print(f"{'='*50}")
        print(f"\nI'm thinking of a number between {self.min_number} and {self.max_number}.")
        print(f"You have {self.max_attempts} attempts to guess it!")
        print(f"\n{'='*50}\n")

    def get_user_guess(self):
        """
        Get and validate user input.

        Returns:
            int: The user's guess, or None if invalid
        """
        try:
            guess = input(f"Attempt {self.attempts + 1}/{self.max_attempts} - Enter your guess: ")
            guess = int(guess)

            if guess < self.min_number or guess > self.max_number:
                print(f"⚠️  Please enter a number between {self.min_number} and {self.max_number}!")
                return None

            return guess
        except ValueError:
            print("⚠️  Invalid input! Please enter a valid number.")
            return None
        except (EOFError, KeyboardInterrupt):
            print("\n\n👋 Thanks for playing! Goodbye!")
            sys.exit(0)

    def process_guess(self, guess):
        """
        Process the user's guess and provide feedback.

        Args:
            guess: The user's guess

        Returns:
            bool: True if the guess is correct, False otherwise
        """
        self.attempts += 1
        self.guesses.append(guess)

        if guess == self.secret_number:
            return True
        elif guess < self.secret_number:
            difference = self.secret_number - guess
            if difference <= 5:
                print("📈 Too low, but you're very close!")
            elif difference <= 10:
                print("📈 Too low, getting warmer!")
            else:
                print("📈 Too low!")
        else:
            difference = guess - self.secret_number
            if difference <= 5:
                print("📉 Too high, but you're very close!")
            elif difference <= 10:
                print("📉 Too high, getting warmer!")
            else:
                print("📉 Too high!")

        # Show previous guesses
        if len(self.guesses) > 1:
            print(f"Your previous guesses: {sorted(self.guesses[:-1])}")

        return False

    def play(self):
        """Main game loop."""
        self.start_new_game()

        while self.attempts < self.max_attempts:
            guess = self.get_user_guess()

            if guess is None:
                continue

            if self.process_guess(guess):
                print(f"\n{'='*50}")
                print(f"🎉 Congratulations! You won! 🎉")
                print(f"{'='*50}")
                print(f"You guessed the number {self.secret_number} in {self.attempts} attempts!")
                print(f"Your guesses: {self.guesses}")
                print(f"{'='*50}\n")
                return True

        # Player ran out of attempts
        print(f"\n{'='*50}")
        print(f"💔 Game Over! 💔")
        print(f"{'='*50}")
        print(f"You've used all {self.max_attempts} attempts.")
        print(f"The secret number was: {self.secret_number}")
        print(f"Your guesses: {self.guesses}")
        print(f"{'='*50}\n")
        return False


def choose_difficulty():
    """
    Let the player choose difficulty level.

    Returns:
        tuple: (min_number, max_number, max_attempts)
    """
    print("\n🎯 Choose Difficulty Level:")
    print("1. Easy   (1-50, 15 attempts)")
    print("2. Medium (1-100, 10 attempts)")
    print("3. Hard   (1-200, 8 attempts)")
    print("4. Expert (1-500, 10 attempts)")

    while True:
        try:
            choice = input("\nEnter your choice (1-4): ")
            choice = int(choice)

            if choice == 1:
                return 1, 50, 15
            elif choice == 2:
                return 1, 100, 10
            elif choice == 3:
                return 1, 200, 8
            elif choice == 4:
                return 1, 500, 10
            else:
                print("⚠️  Please enter a number between 1 and 4!")
        except ValueError:
            print("⚠️  Invalid input! Please enter a number.")
        except (EOFError, KeyboardInterrupt):
            print("\n\n👋 Thanks for playing! Goodbye!")
            sys.exit(0)


def play_again():
    """
    Ask if the player wants to play again.

    Returns:
        bool: True if player wants to play again, False otherwise
    """
    while True:
        try:
            response = input("Would you like to play again? (y/n): ").lower().strip()
            if response in ['y', 'yes']:
                return True
            elif response in ['n', 'no']:
                return False
            else:
                print("⚠️  Please enter 'y' or 'n'!")
        except (EOFError, KeyboardInterrupt):
            print("\n\n👋 Thanks for playing! Goodbye!")
            sys.exit(0)


def main():
    """Main entry point for the game."""
    print("\n" + "="*50)
    print("  NUMBER GUESSING GAME")
    print("="*50)

    while True:
        min_num, max_num, max_attempts = choose_difficulty()
        game = NumberGuessingGame(min_num, max_num, max_attempts)
        game.play()

        if not play_again():
            print("\n👋 Thanks for playing! Goodbye!\n")
            break


if __name__ == "__main__":
    main()
