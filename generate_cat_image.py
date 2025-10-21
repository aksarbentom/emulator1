#!/usr/bin/env python3
"""
Cat Image Generator using Replicate API
Generates realistic cat images using Flux AI model.
"""

import os
import sys
import replicate


def generate_cat_image(prompt="a cute cat", output_filename="cat_image.png"):
    """
    Generate a cat image using Replicate's Flux model.

    Args:
        prompt: Text prompt describing the cat image to generate
        output_filename: Filename to save the generated image

    Returns:
        str: Path to the saved image file
    """
    # Check if API token is set
    api_token = os.environ.get("REPLICATE_API_TOKEN")
    if not api_token:
        print("Error: REPLICATE_API_TOKEN environment variable is not set!")
        print("\nTo use this script, you need to:")
        print("1. Sign up at https://replicate.com")
        print("2. Get your API token from https://replicate.com/account/api-tokens")
        print("3. Set the environment variable:")
        print("   export REPLICATE_API_TOKEN='your-token-here'")
        sys.exit(1)

    print(f"Generating cat image with prompt: '{prompt}'")
    print("This may take a few moments...")

    try:
        # Use Flux Schnell model for fast high-quality image generation
        output = replicate.run(
            "black-forest-labs/flux-schnell",
            input={
                "prompt": prompt,
                "num_outputs": 1,
                "aspect_ratio": "1:1",
                "output_format": "png",
                "output_quality": 100
            }
        )

        # The output is a list of FileOutput objects
        if output and len(output) > 0:
            image_url = output[0]
            print(f"\nSuccess! Image generated.")
            print(f"Image URL: {image_url}")

            # Download and save the image
            import urllib.request
            print(f"Downloading image to {output_filename}...")
            urllib.request.urlretrieve(str(image_url), output_filename)
            print(f"Image saved as: {output_filename}")

            return output_filename
        else:
            print("Error: No output received from the model")
            sys.exit(1)

    except Exception as e:
        print(f"Error generating image: {e}")
        sys.exit(1)


def main():
    """Main entry point for the cat image generator."""
    print("=" * 60)
    print("  CAT IMAGE GENERATOR - Using Replicate AI")
    print("=" * 60)
    print()

    # Allow user to customize the prompt
    if len(sys.argv) > 1:
        # Use command line argument as prompt
        prompt = " ".join(sys.argv[1:])
    else:
        # Use default prompts or ask user
        print("Choose a cat image type or enter your own prompt:")
        print("1. A cute fluffy cat with big eyes")
        print("2. A majestic cat sitting like royalty")
        print("3. A playful kitten with a ball of yarn")
        print("4. A sleepy cat curled up in a cozy bed")
        print("5. Custom prompt")
        print()

        try:
            choice = input("Enter your choice (1-5): ").strip()

            if choice == "1":
                prompt = "a cute fluffy cat with big eyes, photorealistic, high quality"
            elif choice == "2":
                prompt = "a majestic cat sitting like royalty, elegant pose, photorealistic"
            elif choice == "3":
                prompt = "a playful kitten with a ball of yarn, adorable, photorealistic"
            elif choice == "4":
                prompt = "a sleepy cat curled up in a cozy bed, peaceful, photorealistic"
            elif choice == "5":
                prompt = input("Enter your custom prompt: ").strip()
                if not prompt:
                    prompt = "a cute cat"
            else:
                print("Invalid choice, using default prompt")
                prompt = "a cute cat, photorealistic, high quality"

        except (EOFError, KeyboardInterrupt):
            print("\n\nOperation cancelled. Goodbye!")
            sys.exit(0)

    # Generate the image
    output_file = generate_cat_image(prompt)

    print()
    print("=" * 60)
    print("  Generation Complete!")
    print("=" * 60)
    print(f"\nYour cat image has been saved to: {output_file}")
    print("\nEnjoy your AI-generated cat!")
    print()


if __name__ == "__main__":
    main()
