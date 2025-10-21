# Python Projects Collection

A collection of fun and interactive Python command-line tools.

---

## Projects

### 1. Number Guessing Game

A fun and interactive command-line number guessing game.

#### Description

Try to guess the secret number within a limited number of attempts! The game will give you hints after each guess to help you find the correct number.

#### Features

- **Multiple Difficulty Levels**: Choose from Easy, Medium, Hard, or Expert
- **Smart Hints**: Get feedback on whether your guess is too high or low
- **Proximity Alerts**: Know when you're getting close to the answer
- **Guess History**: See all your previous guesses
- **Replay Option**: Play multiple rounds without restarting

#### How to Play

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

#### Game Tips

- Start with a middle value to quickly narrow down the range
- Pay attention to the proximity hints ("very close" or "getting warmer")
- Keep track of your previous guesses to avoid repeating them
- Use a binary search strategy for optimal guessing

---

### 2. Cat Image Generator

Generate custom cat images using AI models from Replicate.

#### Description

Create unique, AI-generated cat images from text descriptions using Replicate's Stable Diffusion XL model.

#### Features

- **AI-Powered Generation**: Uses state-of-the-art Stable Diffusion XL model
- **Custom Prompts**: Describe the cat image you want to create
- **High Quality**: Generates 1024x1024 pixel images
- **Easy to Use**: Simple command-line interface
- **Image Download**: Automatically saves the generated image locally

#### Requirements

- Python 3.6 or higher
- Replicate API token (free account available at https://replicate.com)
- Internet connection

#### Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Get your Replicate API token**:
   - Sign up at https://replicate.com
   - Get your API token from https://replicate.com/account/api-tokens

3. **Set the environment variable**:
   ```bash
   export REPLICATE_API_TOKEN='your-token-here'
   ```

#### How to Use

1. **Run with default prompt**:
   ```bash
   python3 generate_cat.py
   ```

2. **Run with custom prompt**:
   ```bash
   python3 generate_cat.py "a majestic black cat with green eyes sitting on a throne"
   ```

3. **Interactive mode**:
   - Run without arguments and enter your custom prompt when prompted

#### Example Prompts

- "a fluffy orange tabby cat sitting on a windowsill"
- "a majestic black cat with green eyes"
- "a playful kitten chasing a ball of yarn"
- "a sophisticated cat wearing a monocle and top hat"
- "a sleeping white persian cat on a velvet cushion"

#### Output

The generated image will be saved as `cat_image.png` in the current directory.

---

## General Requirements

- Python 3.6 or higher

## Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

## License

This is a simple educational project and is free to use and modify.

## Contributing

Feel free to fork this project and add your own features!

Enjoy!
