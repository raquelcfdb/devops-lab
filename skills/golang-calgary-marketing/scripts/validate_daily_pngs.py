#!/usr/bin/env python3
"""Validate the four required daily PNG exports. Requires Pillow."""

import argparse
from hashlib import sha256
from pathlib import Path

from PIL import Image

SLOTS = {
    "meme_story": (1080, 1920),
    "meme_feed": (1080, 1350),
    "education_story": (1080, 1920),
    "education_feed": (1080, 1350),
}


def validate(files):
    errors = []
    seen = {}
    for slot, dimensions in SLOTS.items():
        path = files.get(slot)
        if path is None:
            errors.append(f"{slot}: missing required PNG")
            continue

        try:
            with Image.open(path) as image:
                if path.suffix.lower() != ".png" or image.format != "PNG":
                    errors.append(f"{slot}: {path.name} must be a PNG file")
                    continue
                if image.size != dimensions:
                    errors.append(
                        f"{slot}: {path.name} is {image.width} × {image.height}, "
                        f"expected {dimensions[0]} × {dimensions[1]}"
                    )
                image.verify()
            with Image.open(path) as image:
                image.load()
                # Normalize mode so metadata or compression differences cannot
                # turn the same rendered image into an independent export.
                digest = sha256(image.convert("RGBA").tobytes()).digest()
            if digest in seen:
                errors.append(f"{slot}: rendered pixels duplicate {seen[digest]}")
            else:
                seen[digest] = slot
        except (OSError, SyntaxError) as error:
            errors.append(f"{slot}: cannot verify {path.name}: {error}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for slot in SLOTS:
        parser.add_argument(f"--{slot.replace('_', '-')}", type=Path, required=True)
    errors = validate(vars(parser.parse_args()))
    if errors:
        parser.exit(1, "\n".join(errors) + "\n")
    print("Four independent PNG exports passed the file and dimension checks.")


if __name__ == "__main__":
    main()
