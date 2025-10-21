# Cat Image Generator

Generate realistic cat images using AI via the Replicate API.

## Description

This script uses Replicate's Flux Schnell model to generate high-quality, photorealistic cat images based on text prompts.

## Requirements

- Python 3.6 or higher
- Replicate Python package (installed via `pip install replicate`)
- Replicate API token

## Setup

1. **Install dependencies**:
   ```bash
   pip install replicate
   ```

2. **Get your Replicate API token**:
   - Sign up at [https://replicate.com](https://replicate.com)
   - Get your API token from [https://replicate.com/account/api-tokens](https://replicate.com/account/api-tokens)

3. **Set your API token**:
   ```bash
   export REPLICATE_API_TOKEN='your-token-here'
   ```

## Usage

### Interactive Mode

Run the script without arguments to use the interactive menu:

```bash
python3 generate_cat_image.py
```

You'll be presented with several preset cat image options:
1. A cute fluffy cat with big eyes
2. A majestic cat sitting like royalty
3. A playful kitten with a ball of yarn
4. A sleepy cat curled up in a cozy bed
5. Custom prompt (enter your own description)

### Command Line Mode

You can also provide a custom prompt directly as a command-line argument:

```bash
python3 generate_cat_image.py "a ginger tabby cat playing with a butterfly"
```

## Output

The generated image will be saved as `cat_image.png` in the current directory. Each generation will overwrite the previous image.

## Examples

```bash
# Generate a specific type of cat
python3 generate_cat_image.py "a persian cat with blue eyes lounging on a velvet cushion"

# Generate a cat in a specific setting
python3 generate_cat_image.py "a black cat sitting in a window on a rainy day"

# Generate a stylized cat
python3 generate_cat_image.py "a watercolor painting of a cat in a garden"
```

## Model Information

This script uses the **Flux Schnell** model from Black Forest Labs:
- Model: `black-forest-labs/flux-schnell`
- Fast generation (typically 10-20 seconds)
- High-quality, photorealistic outputs
- 1:1 aspect ratio (square images)
- PNG format with maximum quality

## Troubleshooting

### API Token Not Set
If you see an error about missing `REPLICATE_API_TOKEN`, make sure you've exported the environment variable in your current shell session.

### Generation Errors
If the image generation fails, check:
- Your API token is valid
- You have API credits available on Replicate
- Your internet connection is stable

## License

This is a simple educational project demonstrating the use of the Replicate API. Free to use and modify.

## Learn More

- [Replicate Documentation](https://replicate.com/docs)
- [Flux Model on Replicate](https://replicate.com/black-forest-labs/flux-schnell)
