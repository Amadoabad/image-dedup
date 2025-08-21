import os
from typing import List
from PIL import Image

def load_images(image_dir: str) -> List[str]:
    """Return list of image file paths in a directory."""
    return [
        os.path.join(image_dir, f)
        for f in os.listdir(image_dir)
        if f.lower().endswith((".jpg", ".jpeg", ".png"))
    ]

def get_resolution(img_path: str) -> int:
    """Return pixel count (width*height)."""
    with Image.open(img_path) as im:
        return im.width * im.height

