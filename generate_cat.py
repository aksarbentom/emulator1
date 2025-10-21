#!/usr/bin/env python3
"""
Cat Image Generator using Replicate
Generates a cat image using AI models from Replicate.
"""

import os
import sys
import replicate


def generate_cat_image(prompt="a cute cat", output_file="cat_image.png"):
    """
    Generate a cat image using Replicate's Stable Diffusion model.

    Args:
        prompt: Description of the cat image to generate
        output_file: Output filename for the generated image

    Returns:
        str: URL of the generated image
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
    print("This may take a minute...\n")

    try:
        # Run Stable Diffusion XL model
        output = replicate.run(
            "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
            input={
                "prompt": prompt,
                "width": 1024,
                "height": 1024,
                "num_inference_steps": 25,
                "guidance_scale": 7.5,
            }
        )

        # Output is a list of URLs
        if output and len(output) > 0:
            image_url = output[0]
            print(f"Success! Image generated: {image_url}")

            # Download the image
            import urllib.request
            print(f"Downloading image to {output_file}...")
            urllib.request.urlretrieve(image_url, output_file)
            print(f"Image saved to {output_file}")

            return image_url
        else:
            print("Error: No output received from Replicate")
            return None

    except Exception as e:
        print(f"Error generating image: {str(e)}")
        sys.exit(1)


def main():
    """Main entry point for the script."""
    print("\n" + "="*60)
    print("  CAT IMAGE GENERATOR (Powered by Replicate)")
    print("="*60 + "\n")

    # Get custom prompt from user or use default
    if len(sys.argv) > 1:
        prompt = " ".join(sys.argv[1:])
    else:
        print("You can customize the cat image by providing a description.")
        print("Examples:")
        print("  - 'a fluffy orange tabby cat sitting on a windowsill'")
        print("  - 'a majestic black cat with green eyes'")
        print("  - 'a playful kitten chasing a ball of yarn'")
        print("\nPress Enter to use the default prompt or type your own:")

        custom_prompt = input("> ").strip()
        if custom_prompt:
            prompt = custom_prompt
        else:
            prompt = "a cute fluffy cat, high quality, detailed, 4k"

    # Generate the image
    output_file = "cat_image.png"
    generate_cat_image(prompt, output_file)

    print("\n" + "="*60)
    print("Done! Enjoy your cat image!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
