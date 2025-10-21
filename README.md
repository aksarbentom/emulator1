# Number Guessing Game

A fun and interactive command-line number guessing game written in Python.

## Description

Try to guess the secret number within a limited number of attempts! The game will give you hints after each guess to help you find the correct number.

## Features

- **Multiple Difficulty Levels**: Choose from Easy, Medium, Hard, or Expert
- **Smart Hints**: Get feedback on whether your guess is too high or low
- **Proximity Alerts**: Know when you're getting close to the answer
- **Guess History**: See all your previous guesses
- **Replay Option**: Play multiple rounds without restarting

## Requirements

- Python 3.6 or higher

## How to Play

1. **Run the game**:
   ```bash
   python3 number_game.py
   ```

2. **Choose your difficulty level**:
   - **Easy**: Guess a number between 1-50 (15 attempts)
   - **Medium**: Guess a number between 1-100 (10 attempts)
   - **Hard**: Guess a number between 1-200 (8 attempts)
   - **Expert**: Guess a number between 1-500 (10 attempts)

3. **Start guessing**:
   - Enter your guess when prompted
   - The game will tell you if your guess is too high or too low
   - Use the hints to narrow down the correct number

4. **Win or lose**:
   - Win by guessing the correct number within the attempt limit
   - If you run out of attempts, the secret number will be revealed

5. **Play again**:
   - After each game, choose whether to play again

## Game Tips

- Start with a middle value to quickly narrow down the range
- Pay attention to the proximity hints ("very close" or "getting warmer")
- Keep track of your previous guesses to avoid repeating them
- Use a binary search strategy for optimal guessing

## Example Gameplay

```
==================================================
  NUMBER GUESSING GAME
==================================================

🎯 Choose Difficulty Level:
1. Easy   (1-50, 15 attempts)
2. Medium (1-100, 10 attempts)
3. Hard   (1-200, 8 attempts)
4. Expert (1-500, 10 attempts)

Enter your choice (1-4): 2

==================================================
🎮 Welcome to the Number Guessing Game! 🎮
==================================================

I'm thinking of a number between 1 and 100.
You have 10 attempts to guess it!

==================================================

Attempt 1/10 - Enter your guess: 50
📈 Too low!

Attempt 2/10 - Enter your guess: 75
📉 Too high!
Your previous guesses: [50]

Attempt 3/10 - Enter your guess: 63
📈 Too low, getting warmer!
Your previous guesses: [50, 75]

Attempt 4/10 - Enter your guess: 69
📈 Too low, but you're very close!
Your previous guesses: [50, 63, 75]

Attempt 5/10 - Enter your guess: 72

==================================================
🎉 Congratulations! You won! 🎉
==================================================
You guessed the number 72 in 5 attempts!
Your guesses: [50, 75, 63, 69, 72]
==================================================
```

## License

This is a simple educational project and is free to use and modify.

## Contributing

Feel free to fork this project and add your own features, such as:
- Score tracking
- Leaderboards
- Time-based challenges
- Multiplayer mode
- Custom difficulty settings

Enjoy the game!
