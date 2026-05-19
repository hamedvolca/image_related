# -*- coding: utf-8 -*-
"""

@author: HamedKeramati
"""

from PIL import Image
from pathlib import Path

# --- Configuration ---
FILE_DICT = {
            "file_path" : 'C:\\Users\\',
            "file_name" : 'input_image.png',
            "save_path" : 'C:\\Users\\',
            "save_name" : 'output_image.png',
            "threshold"  : 240  # A threshold to define älmost white
            }

# --- Functions ---

def load_image(file_path: str, file_name: str) -> Image.Image:
    """Load an image from the given path."""
    full_path = Path(file_path) / file_name
    if not full_path.exists():
        raise FileNotFoundError(f"Image not found: {full_path}")
    return Image.open(full_path).convert('RGB')


def apply_threshold(img: Image.Image, threshold: int = 240) -> Image.Image:
    """Convert image to black & white based on a threshold value.
    Pixels above the threshold become white, others become black.
    """
    img = img.copy()  # Avoid modifying the original
    pixels = img.load()
    for y in range(img.height):
        for x in range(img.width):
            r, g, b = pixels[x, y]
            pixels[x, y] = (255, 255, 255) if (r > threshold and g > threshold and b > threshold) else (0, 0, 0)
    return img


def save_image(img: Image.Image, save_path: str, save_name: str) -> None:
    """Save the image to the given path."""
    full_path = Path(save_path) / save_name
    full_path.parent.mkdir(parents=True, exist_ok=True)  # Create dirs if needed
    img.save(full_path)
    print(f"Image saved to: {full_path}")


def process_image(config: dict) -> None:
    """Main pipeline: load, process, save, and display an image."""
    img     = load_image(config["file_path"], config["file_name"])
    bw_img  = apply_threshold(img, config["threshold"])
    save_image(bw_img, config["save_path"], config["save_name"])
    bw_img.show()


# --- Run ---
if __name__ == "__main__":
    process_image(FILE_DICT)