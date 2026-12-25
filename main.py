"""Dinner Was Lovely, Thank You.

A golden retriever sits at the head of the Christmas table with his napkin
already tucked in, an empty platter in front of him, gravy paw prints
leading straight to his chair, and one last drumstick hidden under his
Santa hat. He has no idea what happened to dinner. None whatsoever.

Running this file writes the entry picture to /output/entry.png as a real
PNG (converted from the bundled JPEG when Pillow is available).
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "dog.jpg")
OUTPUT = "/output/entry.png"
TITLE = "Dinner Was Lovely, Thank You"


def write_png(source, output):
    """Write `source` to `output` as PNG; return (width, height) if known."""
    try:
        from PIL import Image
    except ImportError:
        shutil.copyfile(source, output)
        return None
    with Image.open(source) as image:
        image = image.convert("RGB")
        image.save(output, format="PNG")
        return image.size


def main():
    if not os.path.isfile(SOURCE):
        raise SystemExit(f"missing entry picture: {SOURCE}")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    size = write_png(SOURCE, OUTPUT)
    detail = f"{size[0]}x{size[1]}, " if size else ""
    print(f"{TITLE}: wrote {OUTPUT} ({detail}{os.path.getsize(OUTPUT)} bytes)")


if __name__ == "__main__":
    main()
